import re

with open('stage4_manuscript/manuscript_full.md', 'r', encoding='utf-8') as f:
    text = f.read()

# Extract references section
ref_section = text.split('## References')[1] if '## References' in text else ''
refs = [line.strip() for line in ref_section.split('\n') if re.match(r'^\d+\.', line.strip())]

print(f"Total numbered references in manuscript: {len(refs)}")
for r in refs:
    print(r)

with open('stage4_manuscript/references.bib', 'r', encoding='utf-8') as f:
    bib = f.read()

bib_entries = re.findall(r'@\w+\{([^,]+),', bib)
print(f"\nTotal BibTeX entries in references.bib: {len(bib_entries)}")
print(bib_entries)
