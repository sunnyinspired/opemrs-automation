from pathlib import Path

def build_output_path(config):
    output_dir = Path(config["output_dir"])
    output_dir.mkdir(parents=True, exist_ok=True)
    output_paths = {
        "csv": output_dir / "patients.csv",
        "json": output_dir / "patients.json",
        "xml": output_dir / "patients.xml",
        "report": output_dir / "audit_report.txt"
    }
    
    return output_paths