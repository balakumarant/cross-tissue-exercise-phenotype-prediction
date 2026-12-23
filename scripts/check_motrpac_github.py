import urllib.request
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

url = "https://api.github.com/repos/MoTrPAC/MotrpacRatTraining6moData/contents"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode('utf-8'))
        print("Root files in MotrpacRatTraining6moData:")
        for item in data:
            print(f"  {item['type']:5} : {item['name']:25} ({item.get('size', 0)} bytes)")
except Exception as e:
    print("Error:", e)

# Also check releases
url_rel = "https://api.github.com/repos/MoTrPAC/MotrpacRatTraining6moData/releases"
try:
    req = urllib.request.Request(url_rel, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req) as resp:
        rels = json.loads(resp.read().decode('utf-8'))
        print(f"\nReleases found: {len(rels)}")
        for r in rels[:3]:
            print(f"  Tag: {r.get('tag_name')} - Name: {r.get('name')}")
            assets = r.get('assets', [])
            print(f"    Assets: {len(assets)}")
            for a in assets:
                print(f"      {a['name']}: {a['size']} bytes -> {a['browser_download_url']}")
except Exception as e:
    print("Error releases:", e)
