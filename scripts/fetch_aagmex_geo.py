import urllib.request
import re
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

os.makedirs("data/aagmex", exist_ok=True)

series_list = ['GSE95674', 'GSE95675', 'GSE95676']

for acc in series_list:
    num_part = re.search(r'\d+', acc).group()
    prefix = acc[:-3] + "nnn" if len(num_part) >= 3 else "GSEnnn"
    mat_url = f"https://ftp.ncbi.nlm.nih.gov/geo/series/{prefix}/{acc}/matrix/{acc}_series_matrix.txt.gz"
    local_path = f"data/aagmex/{acc}_series_matrix.txt.gz"
    
    print(f"Checking {mat_url}...")
    req = urllib.request.Request(mat_url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req) as resp:
            content = resp.read()
            with open(local_path, "wb") as f:
                f.write(content)
            print(f"  Downloaded {local_path} ({len(content)} bytes)")
    except Exception as e:
        print(f"  Failed matrix download for {acc}: {e}")
        
    # Also check full text summary from cgi
    cgi_url = f"https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={acc}&targ=self&form=text&view=full"
    try:
        req = urllib.request.Request(cgi_url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as resp:
            text = resp.read().decode('utf-8', errors='ignore')
            with open(f"data/aagmex/{acc}_full.txt", "w", encoding="utf-8") as f:
                f.write(text)
            print(f"  Downloaded {acc}_full.txt ({len(text)} bytes)")
    except Exception as e:
        print(f"  Failed cgi text for {acc}: {e}")
