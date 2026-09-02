import logging
from pathlib import Path
import boto3

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s-%(levelname)s-%(message)s"
)
logger = logging.getLogger(__name__)


# Create S3 client
s3_client=boto3.client("s3")

def list_buckets():
    """
    List all S3 buckets in the AWS account.
    """

    response = s3_client.list_buckets()

    logger.info("Available Buckets:")

    for bucket in response["Buckets"]:
        logger.info(bucket["Name"])

        
def upload_directory(local_directory: Path, s3_prefix: str):
    """
    Upload all files from a local directory to an S3 folder.
    """

    for file_path in local_directory.iterdir():

        if file_path.is_file():

            s3_key = f"{s3_prefix}/{file_path.name}"

            s3_client.upload_file(
                str(file_path),
                S3_BUCKET_NAME,
                s3_key
            )

            logger.info(
                f"Uploaded {file_path.name} -> {s3_key}"
            )

from config import (
    RAW_CSV_DIR,
    RAW_JSON_DIR,
    PROCESSED_DATA_DIR,
    S3_BUCKET_NAME,
)