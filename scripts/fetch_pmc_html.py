import urllib.request
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

url = "https://pmc.ncbi.nlm.nih.gov/articles/PMC4880154/"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
try:
    with urllib.request.urlopen(req) as resp:
        html = resp.read().decode('utf-8')
        print(f"Loaded {len(html)} bytes from PMC")
        with open("data/aagmex/PMC4880154.html", "w", encoding="utf-8") as f:
            f.write(html)
        # Look for PDF links, supplemental data links, dbGaP links, GEO links
        links = re.findall(r'href="([^"]+)"', html)
        print("Total links:", len(links))
        interesting = [l for l in links if any(k in l.lower() for k in ['suppl', 'data', 'pdf', 'doi', 'nih', 'jcem', 'table'])]
        print("Interesting links:")
        for l in interesting[:25]:
            print("  ", l)
except Exception as e:
    print("Error:", e)
