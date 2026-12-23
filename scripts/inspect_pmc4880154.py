import xml.etree.ElementTree as ET
import sys
import re

sys.stdout.reconfigure(encoding='utf-8')

tree = ET.parse("data/aagmex/PMC4880154.xml")
root = tree.getroot()

print("Root tag:", root.tag)
for child in root:
    print("Child:", child.tag)

# Let's see article meta
article_meta = root.find('.//article-meta')
if article_meta is not None:
    for m in article_meta:
        print(f"Meta tag: {m.tag} | text: {''.join(m.itertext())[:100]}")

# Look for supplementary material
for sm in root.findall('.//supplementary-material'):
    print("Suppl material:", sm.attrib, "".join(sm.itertext()))

# Look for external links / data availability
for ext in root.findall('.//ext-link'):
    print("Ext link:", ext.attrib, "".join(ext.itertext()))

# Look for all text in the XML
all_text = "".join(root.itertext())
print(f"Total XML text length: {len(all_text)}")

# Check mentions of dbGaP, accession, SI, insulin sensitivity, supplementary table, supplemental, etc.
terms = ['dbgap', 'phz', 'phs', 'supplement', 'table', 'insulin sensitivity', 'fsivgtt', 'si ', 'bmi']
for t in terms:
    matches = re.findall(rf'([^.\n]*?{t}[^.\n]*?\.)', all_text, re.IGNORECASE)
    print(f"Term '{t}' ({len(matches)} matches):")
    for m in matches[:5]:
        print("  ->", m.strip())
