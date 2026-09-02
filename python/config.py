from pathlib import Path
#Project Root Directory
PROJECT_ROOT=Path(__file__).resolve().parent.parent

#data Directories
DATA_DIR=PROJECT_ROOT / "data"

RAW_DATA_DIR=DATA_DIR / "raw"
RAW_CSV_DIR=RAW_DATA_DIR / "csv"
RAW_JSON_DIR=RAW_DATA_DIR / "json"

PROCESSED_DATA_DIR=DATA_DIR / "processed"
OUTPUT_DATA_DIR=DATA_DIR / "output"
# AWS S3
S3_BUCKET_NAME = "abhi6265-youtube-aws-etl"