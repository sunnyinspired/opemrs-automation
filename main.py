from utils import load_config, build_output_path
from db import get_patients_data
from exporters import export_to_json, export_to_csv, export_to_xml
from reports.audit_report import generate_audit_report


def run_pipeline():
    config = load_config()
    output_paths = build_output_path(config)

    patient_data = get_patients_data(config)

    csv_count = export_to_csv(patient_data, output_paths["csv"])
    print(f"CSV export complete: {csv_count} records")

    json_count = export_to_json(patient_data, output_paths["json"])
    print(f"JSON export complete: {json_count} records")

    xml_count = export_to_xml(patient_data, output_paths["xml"])
    print(f"XML export complete: {xml_count} records")

    audit_count = generate_audit_report(patient_data, output_paths["report"])
    print(f"Audit export complete!")


if __name__ == "__main__":
    run_pipeline()