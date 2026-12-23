import urllib.request
import os

url = "https://raw.githubusercontent.com/MoTrPAC/MotrpacRatTraining6moData/main/data/TRNSCRPT_META.rda"
local_path = "data/motrpac/TRNSCRPT_META.rda"

print(f"Downloading {url}...")
try:
    with urllib.request.urlopen(url) as resp:
        content = resp.read()
        with open(local_path, "wb") as f:
            f.write(content)
        print(f"Saved {local_path}: {len(content)} bytes")
except Exception as e:
    print("Error:", e)
