import json
import sys

def prompt_user():
    file_path = input("Enter the path to the input JSON file: ")
    output_path = input("Enter the output directory for the output file: ")
    return file_path, output_path

def extract_keys(json_data, parent_key='', sep=';'):
    keys = []
    for k, v in json_data.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            keys.extend(extract_keys(v, new_key, sep=sep))
        else:
            keys.append(new_key)
    return keys

def extract_from_file(input_file):
    data = json.load(input_file)
    jsonData = data.get('features', data)
    if type (jsonData) is list:
        jsonData = jsonData[0]
    nestedData = jsonData.get('properties', jsonData)
    keys = extract_keys(nestedData)
    return keys

def write_output(keys, output_path):
    output_file = output_path.rstrip('/') + '/extracted_keys.txt'
    with open(output_file, 'w') as f:
        for key in keys:
            f.write(f"{key};")
    print(f"Extracted keys have been written to {output_file}")

def main():
    file_path, output_path = prompt_user()
    try:
        with open(file_path, 'r') as input_file:
            keys = extract_from_file(input_file)
        write_output(keys, output_path)
    except Exception as e:
        print(f"An error occurred: {e}", file=sys.stderr)

if __name__ == "__main__":
    main()