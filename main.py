from db import get_patients_data
from exporters.csv_exporter import export_to_csv
from pathlib import Path
import json
from exporters.json_exporter import export_to_json
from exporters.xml_exporter import export_to_xml
from reports.audit_report import generate_audit_report

with open("config.json", "r") as config_file:
    config_data = config_file.read()

config = json.loads(config_data)
output_dir = Path(config["output_dir"])
output_path_csv = output_dir.joinpath("patients.csv")
output_path_json = output_dir.joinpath("patients.json")
output_path_xml = output_dir.joinpath("patients.xml")
# output_path_report = output_dir.joinpath("report.txt")

patient_data = get_patients_data()

# export_to_csv(patient_data, output_path_csv)
#export_to_json(patient_data, output_path_json)
#export_to_xml(patient_data, output_path_xml)
generate_audit_report(patient_data, "report.txt")
