import urllib.request
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

urls = [
    "http://press.endocrine.org/doi/suppl/10.1210/jc.2015-3336/suppl_file/jc-15-3336.pdf",
    "https://academic.oup.com/jcem/article-lookup/doi/10.1210/jc.2015-3336",
    "https://pmc.ncbi.nlm.nih.gov/articles/PMC4880154/bin/jc-15-3336.pdf"
]

for u in urls:
    print(f"Trying {u}...")
    try:
        req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
        with urllib.request.urlopen(req, timeout=10) as resp:
            content = resp.read()
            print(f"  Success: {len(content)} bytes")
            if u.endswith('.pdf'):
                with open("data/aagmex/jc-15-3336.pdf", "wb") as f:
                    f.write(content)
                print("  Saved jc-15-3336.pdf")
                break
    except Exception as e:
        print(f"  Error: {e}")
