# example_config.py
"""
Example of how to customize your configuration.
Copy parts of this to variables.py as needed.
"""

# Different AWS regions you can use
AWS_REGION_OPTIONS = {
    "us-east-1": "US East (N. Virginia) - Default, cheapest",
    "us-west-2": "US West (Oregon)",
    "eu-west-1": "Europe (Ireland)",
    "ap-southeast-1": "Asia Pacific (Singapore)"
}

# Example bucket names (must be globally unique)
EXAMPLE_BUCKET_NAMES = [
    "mycompany-daily-reports-2025",
    "john-smith-sales-backup",
    "accounting-dept-files",
    "project-alpha-reports"
]

# Advanced S3 configurations
EXAMPLE_S3_CONFIGS = {
    "basic": {
        "auto_set_permissions": True,
        "permissions_open_to_all": True,
        "enable_versioning": False,
        "storage_class": "STANDARD",
    },
    "secure": {
        "auto_set_permissions": True,
        "permissions_open_to_all": False,  # More restrictive
        "enable_versioning": True,
        "encryption": "AES256",
    },
    "cost_optimized": {
        "auto_set_permissions": True,
        "permissions_open_to_all": True,
        "storage_class": "STANDARD_IA",  # Cheaper for infrequent access
        "enable_versioning": False,
    }
}
