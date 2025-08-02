# Daily Reports Automation

**Simple 5-file automation system** that creates AWS S3 buckets and uploads your daily reports.

## What This Does

- Creates an AWS S3 bucket automatically
- Sets up all permissions (open to all AWS users)
- Zips your daily reports with timestamps
- Uploads everything to Amazon S3 cloud storage
- Runs completely hands-free after setup

## Files You Need

```
Daily Reports Automation/
├── main.py              # Main program - run this!
├── create_s3.py         # S3 bucket creation & management
├── report_service.py    # File processing & uploads
├── variables.py         # Settings (change bucket name here)
└── README.md           # This guide
```

## Setup (3 Simple Steps)

### Step 1: Install Python Libraries
```bash
pip install boto3
```

### Step 2: Configure AWS Credentials
```bash
aws configure
```
Enter your AWS Access Key, Secret Key, region (`us-east-1`), and output format (`json`)

### Step 3: Set Your Bucket Name
Edit `variables.py` and change:
```python
BUCKET_NAME = "your-unique-bucket-name-2025"
```

## Run It
```bash
python main.py
```

## Usage Instructions

### Basic Usage (Most Common)

```bash
python main.py
```

This runs the complete automation pipeline:

1. Validates your AWS setup
2. Creates S3 bucket if needed
3. Sets bucket permissions automatically
4. Creates dummy report files for testing
5. Zips files with timestamp
6. Uploads to S3

### Using Example Files

The system includes helpful example files:

**Configuration Examples:**

```bash
python example_config.py
```

Shows different configuration options for AWS regions, bucket names, and S3 settings.

**Test Your Setup:**

```bash
python test_run.py
```

Validates your AWS credentials, configuration, and bucket access without running the full pipeline.

**See Usage Examples:**

```bash
python example_usage.py
```

Interactive menu showing different ways to use the system (basic, debug mode, local-only).

### Advanced Usage Options

**Debug Mode (Detailed Output):**

```bash
python main.py
```

Then edit `variables.py` and set:

```python
OUTPUT_CONFIG = {
    "log_level": "DEBUG",  # Shows detailed step-by-step information
}
```

**Local-Only Mode (No S3 Upload):**

Edit `variables.py`:

```python
OUTPUT_CONFIG = {
    "upload_to_s3": False,  # Only creates ZIP files locally
}
```

**Custom Folder Processing:**

Edit `variables.py`:

```python
REPORTS_FOLDER = "your_folder_name"  # Process different folder
ZIP_BASE_NAME = "your_file_prefix"   # Custom ZIP file names
```

### Understanding the Output

**Success Messages:**

- `✓ AWS credentials validated`
- `✓ S3 bucket created/verified`  
- `✓ Permissions set successfully`
- `✓ Files zipped and uploaded`

**What Gets Created:**

- S3 bucket with your chosen name
- Local ZIP file: `sales_reports_YYYYMMDD_HHMMSS.zip`
- Dummy report files in `daily_reports/` folder (for testing)

**File Locations:**

- **Local ZIPs:** Saved in current directory
- **S3 Location:** `https://s3.console.aws.amazon.com/s3/buckets/your-bucket-name`
- **Reports Folder:** `daily_reports/` (auto-created with sample files)

## Done
Your reports are now in Amazon S3. The system will:
- Validate AWS credentials
- Create S3 bucket if needed
- Set permissions automatically  
- Create dummy reports for testing
- ZIP and upload everything
- Show clear success messages

## Quick Troubleshooting

**"Python not found"** → Install Python from python.org  
**"boto3 not found"** → Run `pip install boto3`  
**"AWS credentials not configured"** → Run `aws configure`  
**"Bucket name already exists"** → Change bucket name in variables.py

Everything else works automatically!
