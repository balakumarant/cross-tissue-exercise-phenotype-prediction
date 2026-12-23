import urllib.request
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

os.makedirs("data/suppl", exist_ok=True)

files = [
    '41366_2023_1271_MOESM1_ESM.docx',
    '41366_2023_1271_MOESM2_ESM.docx',
    '41366_2023_1271_MOESM5_ESM.docx',
    '41366_2023_1271_MOESM6_ESM.docx',
]

urls = [
    ("PMC", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10113153/bin/"),
    ("Springer", "https://static-content.springer.com/esm/art%3A10.1038%2Fs41366-023-01271-y/MediaObjects/")
]

for fname in files:
    downloaded = False
    for source, base_url in urls:
        full_url = base_url + fname
        print(f"Trying {source}: {full_url}...")
        req = urllib.request.Request(full_url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
        try:
            with urllib.request.urlopen(req) as resp:
                content = resp.read()
                out_path = f"data/suppl/{fname}"
                with open(out_path, "wb") as f:
                    f.write(content)
                print(f"  Successfully downloaded {out_path} ({len(content)} bytes)")
                downloaded = True
                break
        except Exception as e:
            print(f"  Failed from {source}: {e}")
