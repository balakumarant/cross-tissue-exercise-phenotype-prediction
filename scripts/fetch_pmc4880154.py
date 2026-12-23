import urllib.request
import json
import xml.etree.ElementTree as ET
import sys

sys.stdout.reconfigure(encoding='utf-8')

url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=PMC4880154&retmode=xml"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as resp:
        xml_text = resp.read().decode('utf-8')
        with open("data/aagmex/PMC4880154.xml", "w", encoding="utf-8") as f:
            f.write(xml_text)
        print("Saved PMC4880154.xml:", len(xml_text))
except Exception as e:
    print("Error:", e)
