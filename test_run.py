# test_run.py
"""
Simple test script to verify your setup works.
Run this before using main.py in production.
"""
from variables import BUCKET_NAME, AWS_REGION
from create_s3 import validate_aws_setup, bucket_exists
import logging

logging.basicConfig(level=logging.INFO)

def test_setup():
    print("=== Testing Daily Reports Automation Setup ===")
    
    # Test 1: AWS credentials
    print("1. Testing AWS credentials...")
    if validate_aws_setup():
        print("   ✓ AWS credentials are working")
    else:
        print("   ✗ AWS credentials failed")
        return False
    
    # Test 2: Configuration
    print("2. Testing configuration...")
    print(f"   Region: {AWS_REGION}")
    print(f"   Bucket: {BUCKET_NAME}")
    
    if BUCKET_NAME == "student-yourname-backup":
        print("   ⚠ Warning: You should change the bucket name in variables.py")
    else:
        print("   ✓ Bucket name has been customized")
    
    # Test 3: Bucket access
    print("3. Testing bucket access...")
    if bucket_exists(BUCKET_NAME):
        print(f"   ✓ Bucket '{BUCKET_NAME}' exists and is accessible")
    else:
        print(f"   ℹ Bucket '{BUCKET_NAME}' does not exist yet (will be created)")
    
    print("=== Test Complete ===")
    print("If no errors above, you can run: python main.py")
    return True

if __name__ == "__main__":
    test_setup()
