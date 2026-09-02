from s3 import list_buckets
from s3 import upload_directory

from config import (

    RAW_CSV_DIR,

    RAW_JSON_DIR,

    PROCESSED_DATA_DIR,

)
list_buckets()

upload_directory(RAW_CSV_DIR, "raw/csv")
upload_directory(RAW_JSON_DIR, "raw/json")
upload_directory(PROCESSED_DATA_DIR, "processed")