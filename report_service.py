# report_service.py
import logging
import zipfile
from pathlib import Path
from datetime import datetime
from botocore.exceptions import ClientError
from create_s3 import get_s3_client
from variables import REPORTS_FOLDER, ZIP_BASE_NAME, ZIP_OUTPUT_DIR, BUCKET_NAME

logger = logging.getLogger(__name__)

def ensure_reports_folder_with_dummies(folder_path, dummy_count=3):
    """
    Ensure the reports folder exists. If empty, create dummy text reports for testing.
    """
    path = Path(folder_path)
    path.mkdir(parents=True, exist_ok=True)
    # Only consider regular files
    existing_files = [f for f in path.iterdir() if f.is_file()]
    if not existing_files:
        logger.info(f"Reports folder '{folder_path}' is empty; generating {dummy_count} dummy reports.")
        for i in range(1, dummy_count + 1):
            report_file = path / f"report_{i}.txt"
            with report_file.open("w", encoding="utf-8") as f:
                f.write(f"Dummy sales report #{i}\nDate: {datetime.utcnow().isoformat()}Z\nSales: ${i * 100}\n")
        logger.info("Dummy reports created.")
    else:
        logger.info(f"Reports folder '{folder_path}' already contains {len(existing_files)} file(s).")

def create_zip_from_folder(source_folder, zip_path, overwrite=True):
    """
    Compress all regular files in source_folder into zip_path.
    If overwrite=False and zip exists, raises FileExistsError.
    """
    src = Path(source_folder)
    zip_file = Path(zip_path)

    if not src.is_dir():
        raise FileNotFoundError(f"Source folder '{source_folder}' does not exist or is not a directory.")

    if zip_file.exists():
        if not overwrite:
            raise FileExistsError(f"ZIP '{zip_path}' exists and overwrite=False.")
        logger.info(f"ZIP '{zip_path}' exists; it will be overwritten.")

    temp_zip = zip_file.with_suffix(".tmp.zip")
    with zipfile.ZipFile(temp_zip, mode="w", compression=zipfile.ZIP_DEFLATED) as zf:
        for file_path in src.iterdir():
            if file_path.is_file():
                logger.debug(f"Adding '{file_path.name}' to ZIP archive.")
                zf.write(file_path, arcname=file_path.name)
    # Atomic replace
    temp_zip.replace(zip_file)
    logger.info(f"ZIP archive created at '{zip_path}'.")

def upload_file_to_s3(bucket_name, local_path, object_key=None):
    """
    Upload a local file to S3 under object_key (defaults to basename).
    """
    s3 = get_s3_client()
    if object_key is None:
        object_key = Path(local_path).name
    try:
        logger.info(f"Uploading '{local_path}' to bucket '{bucket_name}' as '{object_key}'...")
        s3.upload_file(local_path, bucket_name, object_key)
        logger.info(f"Upload complete: {object_key}")
    except ClientError as e:
        logger.error(f"Upload failed for '{local_path}': {e}")
        raise
