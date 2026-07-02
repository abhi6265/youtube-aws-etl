from extract import extract_csv_files

csv_data = extract_csv_files()

print("\nCountries Loaded:")
print(csv_data.keys())

from extract import extract_json_files
json_data = extract_json_files()
