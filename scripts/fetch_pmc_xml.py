import urllib.request
import re
import xml.etree.ElementTree as ET
import sys
import json
import os

sys.stdout.reconfigure(encoding='utf-8')

def check_pmc(pmc_id):
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmc_id}&retmode=xml"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    print(f"Fetching XML for {pmc_id}...")
    try:
        with urllib.request.urlopen(req) as resp:
            xml_text = resp.read().decode('utf-8')
            with open(f"data/{pmc_id}.xml", "w", encoding="utf-8") as f:
                f.write(xml_text)
            print(f"  Saved data/{pmc_id}.xml ({len(xml_text)} bytes)")
            
            # Check for supplementary materials or tables in XML
            root = ET.fromstring(xml_text)
            # Find supplementary material
            suppls = root.findall('.//supplementary-material')
            print(f"  Supplementary materials found: {len(suppls)}")
            for sm in suppls:
                href = sm.get('{http://www.w3.org/1999/xlink}href')
                caption = "".join(sm.itertext()).strip()
                print(f"    href: {href} | caption: {caption[:100]}")
    except Exception as e:
        print(f"  Error: {e}")

os.makedirs("data", exist_ok=True)
check_pmc("PMC10113153")
check_pmc("PMC11031218")
