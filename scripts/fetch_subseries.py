import urllib.request
import re
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

subseries = ['GSE161749', 'GSE161750', 'GSE208032', 'GSE72462', 'GSE224310']

for acc in subseries:
    url = f"https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={acc}&targ=self&form=text&view=full"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    print(f"Fetching {acc} full metadata...")
    try:
        with urllib.request.urlopen(req) as resp:
            text = resp.read().decode('utf-8', errors='ignore')
            with open(f"{acc}_full.txt", "w", encoding="utf-8") as f:
                f.write(text)
            print(f"  Saved {acc}_full.txt ({len(text)} bytes)")
    except Exception as e:
        print(f"  Error fetching {acc}: {e}")
