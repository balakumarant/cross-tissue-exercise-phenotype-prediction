import urllib.request
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

url = "https://api.github.com/repos/MoTrPAC/MotrpacRatTraining6moData/contents/data-raw"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode('utf-8'))
        print(f"Files in data-raw/ ({len(data)} items):")
        for item in data:
            print(f"  {item['type']:5} : {item['name']:35} ({item.get('size', 0):10} bytes) -> {item.get('download_url')}")
except Exception as e:
    print("Error:", e)
