import urllib.request
import json
import zipfile
import io
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

os.makedirs("lib", exist_ok=True)

url = "https://pypi.org/pypi/rdata/json"
print("Fetching rdata release info from PyPI...")
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode('utf-8'))
        releases = data['releases']
        latest_ver = data['info']['version']
        print(f"Latest rdata version: {latest_ver}")
        files = releases[latest_ver]
        whl_info = [f for f in files if f['filename'].endswith('.whl')][0]
        whl_url = whl_info['url']
        print(f"Downloading wheel: {whl_url} ({whl_info['size']} bytes)...")
        
        req_whl = urllib.request.Request(whl_url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req_whl) as resp_whl:
            whl_bytes = resp_whl.read()
            with zipfile.ZipFile(io.BytesIO(whl_bytes)) as z:
                z.extractall("lib")
            print("Successfully extracted rdata into lib/!")
except Exception as e:
    print("Error:", e)
