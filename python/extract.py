import json
import logging
from pathlib import Path
import pandas as pd

from config import RAW_CSV_DIR, RAW_JSON_DIR

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s-%(levelname)s-%(message)s"
)
logger= logging.getLogger(__name__)

def extract_csv_files():
    """
    Read all CSV files from the raw CSV directory.
    Returns a dictionary of DataFrames.
    """
    csv_data = {}
    for file in RAW_CSV_DIR.glob("*.csv"):
        
        country = file.stem.replace("videos", "")

        try:
            logger.info(f"Reading {country} dataset...")
        
            dataframe = pd.read_csv(file, encoding="latin-1")

            csv_data[country] = dataframe
        except Exception as e:
            logger.error(f"Failed to read {country}: {e}")
    return csv_data

def extract_json_files():
    """
    Read all JSON file from the raw json directory.
    Returns a dictionary
    """
    json_data = {}
    
    for file in RAW_JSON_DIR.glob("*.json"):
        country =file.stem.replace("_category_id", "")
        try:
            logger.info(f"Reading {country} category file...")
            with open(file, "r", encoding="utf-8") as f:   
                data = json.load(f)
            json_data[country] = data
        except Exception as e:
            logger.error(f"Failed to read {country} category file: {e}")
    logger.info(f"Successfully loaded {len(json_data)} JSON files.")    
    return json_data

