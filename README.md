# OpenMRS Automation

> Lightweight automation utilities for exporting and reporting OpenMRS data.

## Overview

This project contains small utilities to load configuration, export data in different formats, and produce simple reports. It is intended to be run from the repository root.

## Structure (key files)
- `openmrs_automation/main.py` - entry point to run the automation flows.
- `openmrs_automation/config.json` - runtime configuration (API endpoints, credentials, output paths).
- `openmrs_automation/db.py` - database access / data retrieval helpers.
- `openmrs_automation/exporters/` - exporters for CSV, JSON, XML:
  - `csv_exporter.py`, `json_exporter.py`, `xml_exporter.py`
- `openmrs_automation/reports/audit_report.py` - basic reporting utilities.
- `openmrs_automation/utils/` - helpers: `load_config.py`, `build_output_path.py`.
- `openmrs_automation/output/` - default output directory for exported files.

## Prerequisites
- Python 3.8+ installed.
- (Optional) create a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

If there is no `requirements.txt`, install dependencies used by the exporters as needed (e.g., `pandas` or `lxml`).

## Configuration
Edit `openmrs_automation/config.json` to set endpoints, credentials, and output paths before running. Example keys:

- `api_url` - OpenMRS API base URL
- `username`, `password` - credentials (or configure token-based auth)
- `output_dir` - where exporters write files (defaults to `openmrs_automation/output`)

Keep secrets out of source control; prefer environment variables or a secrets manager in production.

## Running
From the repository root run:

```powershell
python openmrs_automation/main.py
```

The `main.py` script will load `config.json`, fetch data (via `db.py`) and write exports into the configured `output` folder using the exporter modules.

## Exporters
Each exporter implements a small interface (read data, transform, write file). To run a single exporter from code, import the exporter and call its primary function; for example:

```python
from openmrs_automation.exporters.csv_exporter import export_to_csv
export_to_csv(records, output_path)
```

Exported files are placed under `openmrs_automation/output/` by default.

## Reports
Run or import `openmrs_automation/reports/audit_report.py` to generate simple audit reports from exported data.

## Development
- Follow standard Python packaging and linting workflows.
- Add tests alongside modules (there are currently no tests included).

## Next steps / Tips
- Add a `requirements.txt` for reproducible installs.
- Add a small CLI or arguments to `main.py` to select exporters or reports.
- Add unit tests for exporters and `load_config`.



## Author

### Sunday Elesi
(Digital Transformation | Software Engineering | Health Informatics | Agentic AI | Capacity Building)

Email: sundayelesi@gmail.com
