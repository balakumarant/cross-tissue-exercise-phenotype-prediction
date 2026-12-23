import gzip
import urllib.request
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

# 1. Check all header lines in GSE95674 series matrix
print("Checking all sample characteristics in GSE95674...")
with gzip.open("data/aagmex/GSE95674_series_matrix.txt.gz", "rt", encoding="utf-8", errors="ignore") as f:
    for line in f:
        if line.startswith("!series_matrix_table_begin"):
            break
        if "!Sample_characteristics" in line:
            parts = line.strip().split("\t")
            print(f"Sample char line: {parts[0]}: {len(parts)-1} items, first 3: {parts[1:4]}")

# 2. Check all header lines in GSE95675 series matrix
print("Checking all sample characteristics in GSE95675...")
with gzip.open("data/aagmex/GSE95675_series_matrix.txt.gz", "rt", encoding="utf-8", errors="ignore") as f:
    for line in f:
        if line.startswith("!series_matrix_table_begin"):
            break
        if "!Sample_characteristics" in line:
            parts = line.strip().split("\t")
            print(f"Sample char line: {parts[0]}: {len(parts)-1} items, first 3: {parts[1:4]}")

# 3. Check GEO suppl listing for GSE95674 and GSE95675 and GSE95676
for acc in ['GSE95674', 'GSE95675', 'GSE95676']:
    url = f"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE95nnn/{acc}/suppl/"
    print(f"Checking {url}...")
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as resp:
            html = resp.read().decode('utf-8')
            matches = re.findall(r'href="([^"]+)"', html)
            print(f"  {acc} suppl files:", [m for m in matches if not m.startswith('?') and not m.startswith('/')])
    except Exception as e:
        print(f"  Error: {e}")
