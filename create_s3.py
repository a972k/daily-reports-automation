# create_s3.py
"""
Automated S3 bucket creation and management.
Works automatically after running 'aws configure'.
"""
import logging
import boto3
import json
from botocore.exceptions import ClientError, NoCredentialsError
from variables import AWS_REGION, S3_CONFIG

logger = logging.getLogger(__name__)

def get_s3_client():
    """
    Return a configured boto3 S3 client.
    """
    return boto3.client("s3", region_name=AWS_REGION)

def validate_aws_setup():
    """
    Validate that AWS is properly configured.
    Returns True if everything is ready, False otherwise.
    """
    try:
        # Test S3 client creation
        s3 = get_s3_client()
        
        # Test account access
        sts = boto3.client('sts', region_name=AWS_REGION)
        identity = sts.get_caller_identity()
        if identity.get('Account'):
            logger.info(f"AWS setup validated. Account: {identity['Account']}")
            return True
        else:
            logger.warning("AWS credentials found but account info unavailable")
            return True  # Still allow operation
            
    except NoCredentialsError:
        logger.error("AWS credentials not configured. Please run 'aws configure' first.")
        return False
    except Exception as e:
        logger.error(f"AWS setup validation failed: {e}")
        return False

def bucket_exists(bucket_name):
    """
    Return True if the S3 bucket exists and is accessible.
    """
    try:
        s3 = get_s3_client()
        s3.head_bucket(Bucket=bucket_name)
        return True
    except ClientError:
        return False

def create_bucket_if_missing(bucket_name):
    """
    Create the bucket if it does not already exist.
    Automatically sets up permissions based on S3_CONFIG.
    """
    s3 = get_s3_client()
    
    # Check if bucket already exists
    if bucket_exists(bucket_name):
        logger.info(f"Bucket '{bucket_name}' already exists; skipping creation.")
        return

    # Create bucket with proper region configuration
    create_kwargs = {"Bucket": bucket_name}
    if AWS_REGION != "us-east-1":
        create_kwargs["CreateBucketConfiguration"] = {"LocationConstraint": AWS_REGION}

    try:
        logger.info(f"Creating bucket '{bucket_name}' in region '{AWS_REGION}'...")
        s3.create_bucket(**create_kwargs)
        logger.info(f"Bucket '{bucket_name}' created successfully.")
        
        # Set permissions if enabled in config
        if S3_CONFIG.get("auto_set_permissions", True):
            _set_bucket_permissions(bucket_name)
                
    except ClientError as e:
        error_code = e.response['Error']['Code']
        if error_code == 'BucketAlreadyOwnedByYou':
            logger.info(f"Bucket '{bucket_name}' already exists and is owned by you.")
        elif error_code == 'BucketAlreadyExists':
            logger.error(f"Bucket name '{bucket_name}' is already taken by another user.")
            raise
        else:
            logger.error(f"Failed to create bucket '{bucket_name}': {e}")
            raise

def _set_bucket_permissions(bucket_name):
    """
    Set bucket permissions based on configuration.
    """
    try:
        s3 = get_s3_client()
        
        # Create policy for open access (as requested)
        policy = {
            "Version": "2012-10-17",
            "Statement": [
                {
                    "Sid": "AutomaticReadWriteDeleteAccess",
                    "Effect": "Allow",
                    "Principal": {"AWS": "*"},
                    "Action": [
                        "s3:GetObject",
                        "s3:PutObject", 
                        "s3:DeleteObject",
                        "s3:ListBucket"
                    ],
                    "Resource": [
                        f"arn:aws:s3:::{bucket_name}",
                        f"arn:aws:s3:::{bucket_name}/*"
                    ]
                }
            ]
        }
        
        s3.put_bucket_policy(
            Bucket=bucket_name,
            Policy=json.dumps(policy)
        )
        logger.info(f"Bucket permissions set successfully for '{bucket_name}' (open to all AWS users)")
        
    except ClientError as e:
        logger.warning(f"Could not set bucket policy: {e}")
