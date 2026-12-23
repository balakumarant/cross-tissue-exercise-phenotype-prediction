import xml.etree.ElementTree as ET
import sys

sys.stdout.reconfigure(encoding='utf-8')

tree = ET.parse("data/PMC11031218.xml")
root = tree.getroot()

table = root.find('.//table-wrap')
if table is not None:
    print("TABLE CAPTION:", "".join(table.find('caption').itertext()))
    for row in table.findall('.//tr'):
        cells = ["".join(c.itertext()).strip() for c in (row.findall('th') + row.findall('td'))]
        print(" | ".join(cells))
