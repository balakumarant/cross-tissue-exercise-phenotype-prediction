import urllib.request
import gzip
import io
import sys

sys.stdout.reconfigure(encoding='utf-8')

url = "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE95nnn/GSE95674/suppl/GSE95674_normalized_matrix_adipose.txt.gz"
print(f"Reading first 20KB from {url}...")
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0', 'Range': 'bytes=0-30000'})
try:
    with urllib.request.urlopen(req) as resp:
        content = resp.read()
        print(f"Received {len(content)} bytes")
        # Try decompressing with gzip
        d = gzip.GzipFile(fileobj=io.BytesIO(content))
        head = d.read(2000).decode('utf-8', errors='ignore')
        lines = head.splitlines()
        print("First 5 lines:")
        for l in lines[:5]:
            print(l[:120])
except Exception as e:
    print("Error:", e)
