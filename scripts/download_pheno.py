import urllib.request
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

os.makedirs("data/motrpac", exist_ok=True)

url = "https://raw.githubusercontent.com/MoTrPAC/MotrpacRatTraining6moData/main/data/PHENO.rda"
local_path = "data/motrpac/PHENO.rda"

print(f"Downloading {url}...")
try:
    with urllib.request.urlopen(url) as resp:
        content = resp.read()
        with open(local_path, "wb") as f:
            f.write(content)
        print(f"Saved {local_path}: {len(content)} bytes")
except Exception as e:
    print("Error:", e)
