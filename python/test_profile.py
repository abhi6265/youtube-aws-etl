from extract import extract_csv_files,extract_json_files
from transform import profile_csv_data,merge_category_data

csv_data = extract_csv_files()
json_data = extract_json_files()

profile_csv_data(csv_data)
merge_category_data(csv_data, json_data)