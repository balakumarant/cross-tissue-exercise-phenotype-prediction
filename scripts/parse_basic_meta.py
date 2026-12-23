import urllib.request
import re
import os
import sys

# Force utf-8 stdout
sys.stdout.reconfigure(encoding='utf-8')

for acc in ['GSE224310', 'GSE72462']:
    print("="*60)
    print(f"Auditing {acc}...")
    fname = f"{acc}_full.txt"
    if os.path.exists(fname):
        with open(fname, "r", encoding="utf-8") as f:
            lines = f.readlines()
        print(f"{acc} full.txt lines: {len(lines)}")
        for l in lines:
            if any(k in l for k in ['!Series_title', '!Series_summary', '!Series_overall_design', '!Series_relation', '!Series_pubmed_id', '!Series_platform_id', '!Series_type']):
                print(l.strip())
