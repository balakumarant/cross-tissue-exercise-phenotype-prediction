import urllib.request
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

def list_geo_suppl(geo_id):
    num_part = re.search(r'\d+', geo_id).group()
    prefix = geo_id[:-3] + "nnn" if len(num_part) >= 3 else "GSEnnn"
    url = f"https://ftp.ncbi.nlm.nih.gov/geo/series/{prefix}/{geo_id}/suppl/"
    print(f"Listing {url}...")
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req) as resp:
            html = resp.read().decode('utf-8')
            matches = re.findall(r'href="([^"]+)"', html)
            return [m for m in matches if not m.startswith('?') and not m.startswith('/')]
    except Exception as e:
        print(f"  Error: {e}")
        return []

for acc in ['GSE224310', 'GSE161749', 'GSE161750', 'GSE208032', 'GSE72462']:
    files = list_geo_suppl(acc)
    print(f"{acc} supplementary files: {files}")
