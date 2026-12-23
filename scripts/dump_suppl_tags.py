import xml.etree.ElementTree as ET
import sys

sys.stdout.reconfigure(encoding='utf-8')

tree = ET.parse("data/PMC10113153.xml")
root = tree.getroot()

for sm in root.findall('.//supplementary-material'):
    print("TAG:", sm.tag, sm.attrib)
    for child in sm:
        print("  CHILD:", child.tag, child.attrib, child.text)
    print("  ALL TEXT:", "".join(sm.itertext()))
