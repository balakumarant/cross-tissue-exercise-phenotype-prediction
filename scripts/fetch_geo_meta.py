import urllib.request
import re
import json
import os
import gzip
from bs4 import BeautifulSoup

def fetch_geo_summary(geo_id):
    url = f"https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={geo_id}&targ=self&form=text&view=full"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    print(f"Fetching {geo_id} summary...")
    try:
        with urllib.request.urlopen(req) as resp:
            text = resp.read().decode('utf-8', errors='ignore')
            return text
    except Exception as e:
        print(f"Error fetching {geo_id}: {e}")
        return None

def fetch_geo_html(geo_id):
    url = f"https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={geo_id}"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    print(f"Fetching {geo_id} HTML...")
    try:
        with urllib.request.urlopen(req) as resp:
            return resp.read().decode('utf-8', errors='ignore')
    except Exception as e:
        print(f"Error fetching {geo_id} html: {e}")
        return None

for acc in ['GSE224310', 'GSE72462']:
    print("="*60)
    print(f"Auditing {acc}...")
    txt = fetch_geo_summary(acc)
    if txt:
        with open(f"{acc}_full.txt", "w", encoding="utf-8") as f:
            f.write(txt)
        lines = txt.splitlines()
        print(f"{acc} total lines: {len(lines)}")
        for l in lines[:40]:
            print(l)
    html = fetch_geo_html(acc)
    if html:
        with open(f"{acc}.html", "w", encoding="utf-8") as f:
            f.write(html)
