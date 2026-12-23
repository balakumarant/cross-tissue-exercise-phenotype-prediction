import pandas as pd
import sys

sys.stdout.reconfigure(encoding='utf-8')

df_fat = pd.read_csv("data/aagmex/GSE95674_samples.csv")
df_mus = pd.read_csv("data/aagmex/GSE95675_samples.csv")

print(f"Adipose samples (GSE95674): {len(df_fat)}")
print(f"Muscle samples (GSE95675): {len(df_mus)}")

# Inspect title formatting
df_fat['Subject_ID'] = df_fat['title'].str.strip()
df_mus['Subject_ID'] = df_mus['title'].str.strip().str.replace(r'-M$', '', regex=True)

fat_subjects = set(df_fat['Subject_ID'])
mus_subjects = set(df_mus['Subject_ID'])

overlap = fat_subjects.intersection(mus_subjects)
fat_only = fat_subjects - mus_subjects
mus_only = mus_subjects - fat_subjects

print(f"Unique Adipose Subject IDs: {len(fat_subjects)}")
print(f"Unique Muscle Subject IDs: {len(mus_subjects)}")
print(f"Matched Subject IDs across BOTH tissues: {len(overlap)}")
print(f"Adipose-only subjects: {len(fat_only)} -> {sorted(list(fat_only))[:10]}")
print(f"Muscle-only subjects: {len(mus_only)} -> {sorted(list(mus_only))[:10]}")

# Check description or other identifiers
print("\nAdipose first 5 (Subject, GSM, title, desc, char_0, char_1):")
for _, r in df_fat[['Subject_ID', 'GSM', 'title', 'description', 'char_0', 'char_1']].head(5).iterrows():
    print(dict(r))

print("\nMuscle first 5 (Subject, GSM, title, desc, char_0, char_1):")
for _, r in df_mus[['Subject_ID', 'GSM', 'title', 'description', 'char_0', 'char_1']].head(5).iterrows():
    print(dict(r))
