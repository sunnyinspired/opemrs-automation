import csv

def export_to_csv(data, output_file):
    try:
        headers = data[0].keys()
        with open(output_file, "w", newline="") as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=headers)
            writer.writeheader()
            for record in data:
                writer.writerow(record)

        print(f"{len(data)} records written to {output_file} Successfully!")
    
    except Exception as e:
        print(f"Error: {e}")