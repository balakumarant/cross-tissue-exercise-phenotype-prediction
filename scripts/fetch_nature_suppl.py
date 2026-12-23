import urllib.request
import re
import sys
import json

sys.stdout.reconfigure(encoding='utf-8')

# The article DOI is 10.1038/s41366-023-01271-y
# Let's inspect the Nature article webpage or PMC article webpage for supplementary files
url = "https://www.nature.com/articles/s41366-023-01271-y"
print(f"Fetching Nature article page {url}...")
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
try:
    with urllib.request.urlopen(req) as resp:
        html = resp.read().decode('utf-8')
        print(f"Loaded {len(html)} bytes")
        # Find links to supplementary files
        suppl_links = re.findall(r'href="([^"]*(?:MOESM|suppl|media)[^"]*)"', html, re.IGNORECASE)
        print("Nature Suppl links found:", set(suppl_links))
except Exception as e:
    print("Error:", e)

# Also check PMC page
pmc_url = "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10113153/"
print(f"Fetching PMC page {pmc_url}...")
req2 = urllib.request.Request(pmc_url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
try:
    with urllib.request.urlopen(req2) as resp:
        html2 = resp.read().decode('utf-8')
        print(f"Loaded {len(html2)} bytes")
        suppl_links2 = re.findall(r'href="([^"]*(?:bin|moesm|suppl)[^"]*)"', html2, re.IGNORECASE)
        print("PMC Suppl links found:", set(suppl_links2))
except Exception as e:
    print("Error:", e)
