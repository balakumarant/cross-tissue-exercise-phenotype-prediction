from bs4 import BeautifulSoup
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open("data/aagmex/PMC4880154.html", "r", encoding="utf-8") as f:
    text = f.read()

# Search for exercise, intervention, training, longitudinal, acute, follow-up
for term in ['exercise', 'training', 'intervention', 'longitudinal', 'aagmex', 'follow-up', 'pre-intervention', 'post-intervention', 'post-training', 'acute']:
    matches = re.findall(rf'([^.\n]*?{term}[^.\n]*?\.)', text, re.IGNORECASE)
    print(f"Term '{term}': {len(matches)} matches")
    for m in matches[:3]:
        # remove HTML tags
        clean = re.sub(r'<[^>]+>', '', m).strip()
        print("  ->", clean)
