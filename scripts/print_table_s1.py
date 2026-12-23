import zipfile
import xml.etree.ElementTree as ET
import sys

sys.stdout.reconfigure(encoding='utf-8')

with zipfile.ZipFile("data/suppl/41366_2023_1271_MOESM5_ESM.docx") as z:
    xml_content = z.read('word/document.xml')
    tree = ET.fromstring(xml_content)
    namespaces = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    tbl = tree.find('.//w:tbl', namespaces)
    rows = tbl.findall('.//w:tr', namespaces)
    for r in rows:
        cells = r.findall('.//w:tc', namespaces)
        row_data = ["".join([t.text for t in c.findall('.//w:t', namespaces) if t.text]).strip() for c in cells]
        print(" | ".join(row_data))
