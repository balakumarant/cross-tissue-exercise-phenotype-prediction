import bz2
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

with bz2.open('data/motrpac/PHENO.rda', 'rb') as f:
    raw = f.read()

print(f"Decompressed size: {len(raw)} bytes")

# Extract ASCII strings of length >= 3
strings = re.findall(rb'[a-zA-Z0-9_. -]{3,}', raw)
clean_strings = [s.decode('ascii', errors='ignore') for s in strings]
print(f"Total string tokens: {len(clean_strings)}")

# Look for variable names / column names
cols = [s for s in clean_strings if any(k in s.lower() for k in ['pid', 'vial', 'fat', 'lean', 'vo2', 'lactate', 'glucose', 'insulin', 'weight', 'tissue', 'group', 'sex', 'sacrificetime', 'intervention'])]
print(f"Matching candidate variable strings ({len(cols)}):")
print(set(cols[:50]))

# Check if insulin is mentioned anywhere in the strings
insulin_matches = [s for s in clean_strings if 'insulin' in s.lower()]
print(f"Mentions of insulin: {set(insulin_matches)}")

# Check mentions of glucose
glucose_matches = [s for s in clean_strings if 'glucose' in s.lower()]
print(f"Mentions of glucose: {set(glucose_matches)}")

# Check mentions of HOMA or Matsuda
homa_matches = [s for s in clean_strings if 'homa' in s.lower() or 'matsuda' in s.lower()]
print(f"Mentions of HOMA / Matsuda: {set(homa_matches)}")

# Check mentions of vo2
vo2_matches = [s for s in clean_strings if 'vo2' in s.lower()]
print(f"Mentions of vo2: {set(vo2_matches)}")

# Check mentions of fat / lean
fat_matches = [s for s in clean_strings if 'fat' in s.lower() or 'lean' in s.lower()]
print(f"Mentions of fat / lean: {set(fat_matches)}")
