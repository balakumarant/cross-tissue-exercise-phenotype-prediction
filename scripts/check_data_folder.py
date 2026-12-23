import urllib.request
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

url = "https://api.github.com/repos/MoTrPAC/MotrpacRatTraining6moData/contents/data"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode('utf-8'))
        print(f"Files in data/ ({len(data)} items):")
        for item in data[:30]:
            print(f"  {item['name']:35} ({item.get('size', 0):10} bytes) -> {item.get('download_url')}")
        for item in data:
            if any(k in item['name'].lower() for k in ['pheno', 'meta', 'skmgn', 'skmvl', 'watsc', 'bat']):
                print(f"Key file: {item['name']:35} ({item.get('size', 0):10} bytes) -> {item.get('download_url')}")
except Exception as e:
    print("Error:", e)
