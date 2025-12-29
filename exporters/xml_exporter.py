import xml.etree.ElementTree as ET

def export_to_xml(data, output_file):
    try:
        root = ET.Element("Patients")
        for record in data:
            patient = ET.SubElement(root, "Patient")
            for key, value in record.items():
                ET.SubElement(patient, str(key)).text = str(value) if value is not None else ""

        tree = ET.ElementTree(root)

        with open(output_file, "wb") as xml_file:
            tree.write(xml_file, encoding="utf-8", xml_declaration=True)

        print(f"{len(data)} successfully exported to {output_file}")

    except Exception as e:
        print("Error: ", e)