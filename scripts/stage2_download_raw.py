import urllib.request
import os
import shutil
import hashlib
import sys

sys.stdout.reconfigure(encoding='utf-8')

os.makedirs("data/raw", exist_ok=True)
os.makedirs("logs", exist_ok=True)

# Copy existing PHENO and TRNSCRPT_META to data/raw if not already present
for f in ["PHENO.rda", "TRNSCRPT_META.rda"]:
    src = os.path.join("data/motrpac", f)
    dst = os.path.join("data/raw", f)
    if os.path.exists(src) and not os.path.exists(dst):
        shutil.copy2(src, dst)
        print(f"Copied {src} -> {dst}")

# Expression files to download
tissues = ["SKMGN", "SKMVL", "WATSC", "BAT"]
files_to_download = []
for t in tissues:
    files_to_download.append(f"TRNSCRPT_{t}_NORM_DATA.rda")
    files_to_download.append(f"TRNSCRPT_{t}_RAW_COUNTS.rda")

base_url = "https://raw.githubusercontent.com/MoTrPAC/MotrpacRatTraining6moData/main/data/"

checksums = {}

for fname in files_to_download:
    local_path = os.path.join("data/raw", fname)
    if not os.path.exists(local_path):
        url = base_url + fname
        print(f"Downloading {url}...")
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        try:
            with urllib.request.urlopen(req) as resp:
                content = resp.read()
                with open(local_path, "wb") as f:
                    f.write(content)
                print(f"  Saved {local_path} ({len(content)} bytes)")
        except Exception as e:
            print(f"  Error downloading {fname}: {e}")
    else:
        print(f"File exists: {local_path} ({os.path.getsize(local_path)} bytes)")

# Compute SHA256 for all raw files in data/raw
print("\n" + "=" * 80)
print("COMPUTING SHA256 CHECKSUMS FOR RAW FILES:")
for f in sorted(os.listdir("data/raw")):
    fpath = os.path.join("data/raw", f)
    if os.path.isfile(fpath):
        h = hashlib.sha256()
        with open(fpath, "rb") as fp:
            while chunk := fp.read(8192):
                h.update(chunk)
        csum = h.hexdigest()
        size = os.path.getsize(fpath)
        checksums[f] = (size, csum)
        print(f"{f:35} | {size:10} bytes | SHA256: {csum}")

# Save provenance and checksum report
with open("logs/raw_file_checksums.txt", "w", encoding="utf-8") as out:
    out.write("Filename\tSizeBytes\tSHA256\n")
    for f, (sz, cs) in checksums.items():
        out.write(f"{f}\t{sz}\t{cs}\n")
print("Saved logs/raw_file_checksums.txt")
