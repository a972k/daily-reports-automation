# example_usage.py
"""
Examples of different ways to use the Daily Reports Automation.
"""
import logging
from pathlib import Path
from variables import OUTPUT_CONFIG, S3_CONFIG
from main import main

logging.basicConfig(level=logging.INFO)

def example_1_basic_usage():
    """Example 1: Basic usage - just run main()"""
    print("=== Example 1: Basic Usage ===")
    main()

def example_2_debug_mode():
    """Example 2: Run with debug logging"""
    print("=== Example 2: Debug Mode ===")
    
    # Temporarily change log level
    original_level = OUTPUT_CONFIG["log_level"]
    OUTPUT_CONFIG["log_level"] = "DEBUG"
    
    try:
        main()
    finally:
        # Restore original level
        OUTPUT_CONFIG["log_level"] = original_level

def example_3_no_upload():
    """Example 3: Create ZIP but don't upload to S3"""
    print("=== Example 3: Local Only (No S3 Upload) ===")
    
    # Temporarily disable S3 upload
    original_upload = OUTPUT_CONFIG["upload_to_s3"]
    OUTPUT_CONFIG["upload_to_s3"] = False
    
    try:
        main()
        print("ZIP file created locally, not uploaded to S3")
    finally:
        # Restore original setting
        OUTPUT_CONFIG["upload_to_s3"] = original_upload

if __name__ == "__main__":
    print("Choose an example to run:")
    print("1. Basic usage")
    print("2. Debug mode")
    print("3. Local only (no S3 upload)")
    
    choice = input("Enter choice (1-3): ").strip()
    
    if choice == "1":
        example_1_basic_usage()
    elif choice == "2":
        example_2_debug_mode()
    elif choice == "3":
        example_3_no_upload()
    else:
        print("Invalid choice")
