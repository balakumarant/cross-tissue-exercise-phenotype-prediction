import xml.etree.ElementTree as ET
import sys
import re

sys.stdout.reconfigure(encoding='utf-8')

for pmc in ['PMC10113153', 'PMC11031218']:
    tree = ET.parse(f"data/{pmc}.xml")
    root = tree.getroot()
    print("=" * 80)
    print(f"PMC: {pmc}")
    
    # Title
    title = "".join(root.find('.//article-title').itertext()) if root.find('.//article-title') is not None else "No title"
    print(f"Title: {title}")
    
    # Tables in main text
    tables = root.findall('.//table-wrap')
    print(f"Tables in main text: {len(tables)}")
    for t in tables:
        label = t.find('label')
        label_text = "".join(label.itertext()) if label is not None else "Table"
        caption = t.find('caption')
        cap_text = "".join(caption.itertext()) if caption is not None else ""
        print(f"  {label_text}: {cap_text}")
        
    # Search for insulin sensitivity, Matsuda, HOMA, OGTT, participant characteristics
    body = root.find('.//body')
    if body is not None:
        body_text = "".join(body.itertext())
        print(f"Body text length: {len(body_text)}")
        
        matches = re.findall(r'([^.\n]*?(?:insulin sensitivity|matsuda|homa|ogtt|glucose infusion)[^.\n]*?\.)', body_text, re.IGNORECASE)
        print(f"Matches for insulin sensitivity terms: {len(matches)}")
        for m in matches[:10]:
            print("  -->", m.strip())
            
        # Check mentions of subjects or participants
        subj_matches = re.findall(r'([^.\n]*?(?:participant|subject|cohort|responder)[^.\n]*?\.)', body_text, re.IGNORECASE)
        print(f"Matches for subject/cohort terms: {len(subj_matches)}")
        for sm in subj_matches[:5]:
            print("  -->", sm.strip())
