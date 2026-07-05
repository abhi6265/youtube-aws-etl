import logging
from config import PROCESSED_DATA_DIR

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s-%(levelname)s-%(message)s"
)

logger = logging.getLogger(__name__)

def save_processed_data(csv_data):
    """
    Save transformed datasets to processed folder.
    """
    PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)
    for country, dataframe in csv_data.items():
        output_file = PROCESSED_DATA_DIR / f"{country}_processed.csv"
        dataframe.to_csv(
            
            output_file,
            index=False
        )
        
        logger.info(
            f"{country}: Saved {len(dataframe)} row to {output_file}"
        )
    return csv_data