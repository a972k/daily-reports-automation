# main.py
import logging
from datetime import datetime
from pathlib import Path

from variables import (
    AWS_REGION,
    BUCKET_NAME,
    REPORTS_FOLDER,
    ZIP_BASE_NAME,
    ZIP_OUTPUT_DIR,
    OUTPUT_CONFIG
)
from create_s3 import create_bucket_if_missing, validate_aws_setup
from report_service import (
    ensure_reports_folder_with_dummies,
    create_zip_from_folder,
    upload_file_to_s3,
)

# === Logging setup ===
log_level = getattr(logging, OUTPUT_CONFIG.get('log_level', 'INFO').upper())
logging.basicConfig(level=log_level, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)

def build_zip_name(base_name):
    """Compose a dated zip filename to avoid collisions."""
    if OUTPUT_CONFIG.get('include_timestamp', True):
        date_suffix = datetime.utcnow().strftime("%Y-%m-%d")
        return f"{base_name}_{date_suffix}.zip"
    else:
        return f"{base_name}.zip"

def main():
    """Main pipeline for processing and uploading daily reports."""
    logger.info("Starting Daily Reports Automation Pipeline")
    
    # 0. Validate AWS setup first
    if not validate_aws_setup():
        logger.error("AWS setup validation failed. Please run 'aws configure' and try again.")
        return
    
    # 1. Ensure the reports folder exists and has test data if empty
    ensure_reports_folder_with_dummies(REPORTS_FOLDER)

    # 2. Create S3 bucket automatically (permissions set during creation)
    create_bucket_if_missing(BUCKET_NAME)

    # 3. Build ZIP filename and path (if compression is enabled)
    if OUTPUT_CONFIG.get('compress_reports', True):
        zip_filename = build_zip_name(ZIP_BASE_NAME)
        zip_path = Path(ZIP_OUTPUT_DIR) / zip_filename

        # 4. Create ZIP from report files (overwrite if exists)
        create_zip_from_folder(REPORTS_FOLDER, str(zip_path), overwrite=True)
        
        file_to_upload = str(zip_path)
        upload_key = zip_filename
    else:
        # If not compressing, we would upload individual files
        # For now, we'll still create a zip as it's the current implementation
        logger.info("Compression disabled but current implementation requires ZIP - creating anyway")
        zip_filename = build_zip_name(ZIP_BASE_NAME)
        zip_path = Path(ZIP_OUTPUT_DIR) / zip_filename
        create_zip_from_folder(REPORTS_FOLDER, str(zip_path), overwrite=True)
        file_to_upload = str(zip_path)
        upload_key = zip_filename

    # 5. Upload to S3 if enabled
    if OUTPUT_CONFIG.get('upload_to_s3', True):
        upload_file_to_s3(BUCKET_NAME, file_to_upload, object_key=upload_key)
        logger.info(f"Successfully uploaded {upload_key} to S3 bucket {BUCKET_NAME}")
    else:
        logger.info("S3 upload disabled - file saved locally only")

    # 6. Clean up local files if not keeping them
    if not OUTPUT_CONFIG.get('keep_local_copy', True):
        try:
            Path(file_to_upload).unlink()
            logger.info(f"Local file {file_to_upload} removed")
        except Exception as e:
            logger.warning(f"Could not remove local file: {e}")
    
    logger.info("Daily Reports Automation Pipeline completed successfully")

if __name__ == "__main__":
    main()
