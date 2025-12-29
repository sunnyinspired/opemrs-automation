import json

def export_to_json(data, output_file):
    try:
        with open(output_file, "w") as file:
            json.dump(data, fp=file, indent=4)
            

        print(f"{len(data)} records written to {output_file} Successfully!")

    except Exception as e:
        print(f"Error: {e}")