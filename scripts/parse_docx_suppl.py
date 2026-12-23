import zipfile
import xml.etree.ElementTree as ET
import glob
import sys
import os

sys.stdout.reconfigure(encoding='utf-8')

def read_docx(docx_path):
    print("=" * 80)
    print(f"READING {docx_path}")
    try:
        with zipfile.ZipFile(docx_path) as z:
            xml_content = z.read('word/document.xml')
            tree = ET.fromstring(xml_content)
            
            # Extract paragraphs and tables
            namespaces = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
            
            # Print title / headings
            paragraphs = tree.findall('.//w:p', namespaces)
            print(f"Total paragraphs: {len(paragraphs)}")
            for p in paragraphs[:15]:
                texts = [node.text for node in p.findall('.//w:t', namespaces) if node.text]
                if texts:
                    print("P:", "".join(texts))
                    
            # Check tables
            tables = tree.findall('.//w:tbl', namespaces)
            print(f"Total tables: {len(tables)}")
            for ti, tbl in enumerate(tables):
                rows = tbl.findall('.//w:tr', namespaces)
                print(f"Table {ti+1} with {len(rows)} rows:")
                for r in rows[:10]:
                    cells = r.findall('.//w:tc', namespaces)
                    row_data = []
                    for c in cells:
                        c_text = "".join([t.text for t in c.findall('.//w:t', namespaces) if t.text])
                        row_data.append(c_text.strip())
                    print("  | " + " | ".join(row_data[:8]) + " |")
    except Exception as e:
        print(f"Error reading {docx_path}: {e}")

for f in sorted(glob.glob("data/suppl/*.docx")):
    read_docx(f)
