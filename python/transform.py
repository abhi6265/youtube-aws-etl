import logging
import pandas as pd

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s-%(levelname)s-%(message)s"
)

logger = logging.getLogger(__name__)


def validation_csv_data(csv_data):
    """
    Validate all extracted CSV datasets.
    """
    for country, dataframe in csv_data.items():

        if dataframe.empty:
            logger.error(f"{country} dataset is empty!")

        else:
            logger.info(f"{country} dataset loaded successfully.")

            rows, columns = dataframe.shape
            logger.info(f"Rows: {rows}, Columns: {columns}")

            duplicate_count = dataframe.duplicated().sum()
            logger.info(f"Duplicate Rows: {duplicate_count}")

            column_missing = dataframe.isnull().sum()

            logger.info("Column-wise Missing Values:")

            for column, count in column_missing.items():
                if count > 0:
                    logger.info(f"{column}: {count}")

            missing_values = dataframe.isnull().sum().sum()
            logger.info(f"Total Missing Values: {missing_values}")


def profile_csv_data(csv_data):
    """
    Profile all extracted CSV datasets.
    """
    for country, dataframe in csv_data.items():

        logger.info(f"\nProfiling {country} dataset")

        dataframe.info()
        logger.info("\nSummary Statistics:")

        print(dataframe.describe())
        
        logger.info("\nCategory Distribution:")
        print(dataframe["category_id"].value_counts().sort_index())
        
        
def merge_category_data(csv_data, json_data):
    """
    Merge category names from JSON into CSV datasets.
    """

    for country, dataframe in csv_data.items():

        # Get category JSON for the current country
        category_json = json_data[country]["items"]

        # Create a lookup dictionary
        category_lookup = {}

        for category in category_json:
            category_id = int(category["id"])
            category_name = category["snippet"]["title"]

            category_lookup[category_id] = category_name

        # Add category name column
        dataframe["category_name"] = dataframe["category_id"].map(category_lookup)

        logger.info(f"\n{country} Category Mapping:")
        logger.info(dataframe[["category_id", "category_name"]].head())


def remove_duplicates(csv_data):
    """
    Remove duoplicate rows from all datasets.
    """
    for country , dataframe in csv_data.items():
        before_rows=len(dataframe)
        dataframe.drop_duplicates(inplace=True)
        after_rows =len(dataframe)
        removed_rows=before_rows - after_rows
        logger.info(
            f"{country}: Rows Before = {before_rows}, "
            f"Rows After = {after_rows}, "
            f"Duplicates Removed = {removed_rows}"
        )
    return csv_data

def clean_missing_values(csv_data):

    """

    Fill missing values in datasets.

    """

    for country, dataframe in csv_data.items():

        missing_before = dataframe["description"].isnull().sum()

        dataframe["description"] = dataframe["description"].fillna("")

        missing_after = dataframe["description"].isnull().sum()

        logger.info(

            f"{country}: Description Missing Before = {missing_before}, After = {missing_after}"

        )
    return csv_data

def convert_data_types(csv_data):
    """
    Convert columns to appropriate data types.
    """
    for country, dataframe in csv_data.items():
        dataframe["publish_time"]=pd.to_datetime(
            dataframe["publish_time"],
            errors="coerce"
        )
        
        logger.info(
            f"{country}: publish_time datatype -> {dataframe['publish_time'].dtype}"
        )

    return csv_data


def extract_datetime_features(csv_data):
    """
    Extract useful features from publish_time.
    """

    for country, dataframe in csv_data.items():

        dataframe["publish_date"] = dataframe["publish_time"].dt.date
        dataframe["publish_year"] = dataframe["publish_time"].dt.year
        dataframe["publish_month"] = dataframe["publish_time"].dt.month
        dataframe["publish_day"] = dataframe["publish_time"].dt.day
        dataframe["publish_hour"] = dataframe["publish_time"].dt.hour
        dataframe["publish_weekday"] = dataframe["publish_time"].dt.day_name()
        logger.info(
            f"{country}: Datetime features extracted successfully."
        )

        logger.info(
            dataframe[
                
                [
                    
                    "publish_time",
                    "publish_date",
                    "publish_year",
                    "publish_month",
                    "publish_day",
                    "publish_hour",
                    "publish_weekday"
                ]
            ].head()
        )

    return csv_data