from extract import extract_csv_files
from transform import validation_csv_data 
from transform import remove_duplicates
from transform import clean_missing_values
from transform import convert_data_types
from transform import extract_datetime_features
from load import save_processed_data
csv_data = extract_csv_files()

validation_csv_data(csv_data)
csv_data=remove_duplicates(csv_data)
csv_data=clean_missing_values(csv_data)
csv_data=convert_data_types(csv_data)
csv_data = extract_datetime_features(csv_data)
csv_data = save_processed_data(csv_data)