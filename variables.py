# variables.py
"""
Configuration settings for Daily Reports Automation
BEGINNERS: Only change BUCKET_NAME (line 8) to something unique!
Everything else works automatically after running 'aws configure'
"""

# CHANGE THIS: Your unique S3 bucket name (must be globally unique across all AWS)
# Examples: "yourname-daily-reports-2025", "mycompany-sales-backup", "john-smith-reports"
AWS_REGION = "us-west-2"  # AWS region where your bucket will be created
BUCKET_NAME = "student-yourname-backup"  # CHANGE THIS to something unique!
BUCKET_NAME2 = "student-yourname-backup-2"  # Optional second bucket (rarely needed)

# Local file and folder settings (usually don't need to change these)
REPORTS_FOLDER = "daily_reports"     # Folder where your report files go
ZIP_BASE_NAME = "sales_reports"      # Name for your ZIP files (date gets added automatically)
ZIP_OUTPUT_DIR = "."                 # Where to save ZIP files ("." means current folder)

# Advanced S3 Settings (beginners can leave these alone)
# These control how your S3 bucket behaves - default settings work great!
S3_CONFIG = {
    "auto_set_permissions": True,      # Automatically set up bucket permissions when creating
    "permissions_open_to_all": True,   # Allow all AWS users to access (good for sharing)
    "enable_versioning": False,        # Keep multiple versions of files (uses more storage)
    "enable_logging": False,           # Log who accesses your bucket (extra cost)
    "storage_class": "STANDARD",       # Storage type - STANDARD is cheapest for frequent access
    "encryption": None,                # Encrypt files (None=no encryption, "AES256"=basic encryption)
}

# Advanced Pipeline Settings (beginners can leave these alone)
# These control how the program processes and uploads your files
OUTPUT_CONFIG = {
    "include_timestamp": True,         # Add date to ZIP file names (recommended)
    "compress_reports": True,          # Create ZIP files (saves space and upload time)
    "upload_to_s3": True,             # Upload to Amazon S3 (main purpose of this program)
    "keep_local_copy": True,          # Keep files on your computer after uploading
    "log_level": "INFO",              # How much detail to show (DEBUG=lots, ERROR=only problems)
}
