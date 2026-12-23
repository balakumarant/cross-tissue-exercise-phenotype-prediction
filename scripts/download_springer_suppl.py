import urllib.request
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

files = [
    '41366_2023_1271_MOESM1_ESM.docx',
    '41366_2023_1271_MOESM2_ESM.docx',
    '41366_2023_1271_MOESM3_ESM.png',
    '41366_2023_1271_MOESM4_ESM.png',
    '41366_2023_1271_MOESM5_ESM.docx',
    '41366_2023_1271_MOESM6_ESM.docx',
]

base_url = "https://static-content.springer.com/esm/art%3A10.1038%2Fs41366-023-01271-y/MediaObjects/"

for fname in files:
    full_url = base_url + fname
    print(f"Downloading {full_url}...")
    req = urllib.request.Request(full_url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
    try:
        with urllib.request.urlopen(req) as resp:
            content = resp.read()
            out_path = f"data/suppl/{fname}"
            with open(out_path, "wb") as f:
                f.write(content)
            print(f"  Saved {out_path} ({len(content)} bytes)")
    except Exception as e:
        print(f"  Failed: {e}")
