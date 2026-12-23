import xml.etree.ElementTree as ET
import sys
import re

sys.stdout.reconfigure(encoding='utf-8')

tree = ET.parse("data/PMC10113153.xml")
root = tree.getroot()

# Let's inspect the supplementary materials links or text
for elem in root.iter():
    if 'suppl' in elem.tag.lower() or 'supplementary' in elem.tag.lower():
        print(elem.tag, elem.attrib, "".join(elem.itertext())[:150])

# Let's check references
refs = root.findall('.//ref')
print(f"Total references: {len(refs)}")
for r in refs:
    ref_id = r.get('id')
    citation = "".join(r.itertext())
    if any(k in citation.lower() for k in ['hoffmann', 'schneeweiss', 'böhm', 'bohm', 'gse', '2020', '2016']):
        print(f"  {ref_id}: {citation[:150]}")
