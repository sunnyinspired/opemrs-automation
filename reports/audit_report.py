from datetime import datetime


def generate_audit_report(data, output_file):
    try:
        report_date = datetime.now().strftime("%d-%m-%Y, %H:%M:%S")
        total_records = len(data)
        total_active = 0
        total_LTFU = 0
        total_age_above_100 = 0
        for record in data:
            if record["CurrentARTStatus_Pharmacy"] == "Active":
                total_active += 1
            else:
                total_LTFU += 1

            if record["Current_Age"] is not None and record["Current_Age"] > 100:
                total_age_above_100 += 1

       
        report_text = f'''
        OpenMRS Automation Export Audit Report
        --------------------------------------

        Generated on: {report_date}

        Total records processed: {total_records}

        Data Quality Checks:
        - Patients with age > 100: {total_age_above_100}

        ART Status Summary:
        - Active Patients: {total_active} ({round((total_active / total_records) * 100, 1)})
        - Inactive Patients: {total_LTFU} ({round((total_LTFU / total_records) * 100, 1)})

        Output files:
        - output/patients.csv
        - output/patients.json
        - output/patients.xml

        '''

        with open(output_file, "w") as file:
            file.write(report_text)

        return total_records

    except Exception as e:
        print("Error: ", e)

