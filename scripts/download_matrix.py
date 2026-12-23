import urllib.request
import re
import os
import gzip
import sys

sys.stdout.reconfigure(encoding='utf-8')

# Function to get series matrix URL
def get_matrix_url(geo_id):
    # Determine directory prefix e.g. GSE224nnn
    num_part = re.search(r'\d+', geo_id).group()
    if len(num_part) < 3:
        prefix = "GSEnnn"
    else:
        prefix = geo_id[:-3] + "nnn"
    url = f"https://ftp.ncbi.nlm.nih.gov/geo/series/{prefix}/{geo_id}/matrix/{geo_id}_series_matrix.txt.gz"
    return url

os.makedirs("data/geo", exist_ok=True)

for acc in ['GSE161749', 'GSE161750', 'GSE208032', 'GSE224310', 'GSE72462']:
    mat_url = get_matrix_url(acc)
    local_path = f"data/geo/{acc}_series_matrix.txt.gz"
    print(f"Checking {mat_url}...")
    req = urllib.request.Request(mat_url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req) as resp:
            content = resp.read()
            with open(local_path, "wb") as f:
                f.write(content)
            print(f"  Downloaded {local_path}: {len(content)} bytes")
    except Exception as e:
        print(f"  Failed: {e}")
