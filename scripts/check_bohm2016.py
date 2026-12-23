import urllib.request
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

# Check if PMID 27358493 has PMC
url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=27358493&retmode=json"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as resp:
        import json
        data = json.loads(resp.read().decode('utf-8'))
        print("PMID 27358493 summary:", data['result']['27358493'])
except Exception as e:
    print("Error:", e)
