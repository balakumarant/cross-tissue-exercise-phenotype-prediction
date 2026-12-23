import pandas as pd
import gzip
import os

# Verify exact numbers for GSE224310
gse224 = pd.read_csv("data/geo/GSE224310_parsed_samples.csv")
print("GSE224310 breakdown:")
print(f"Total samples: {len(gse224)}")
print(f"Unique subjects: {gse224['Subject'].nunique()}")
print("Tissue counts:\n", gse224['Tissue'].value_counts())
print("Condition counts:\n", gse224['Condition'].value_counts())
print("Tissue x Condition:\n", pd.crosstab(gse224['Tissue'], gse224['Condition']))

# Baseline muscle subjects
bl_muscle = set(gse224[(gse224['Tissue'] == 'Muscle') & (gse224['Condition'] == 'Baseline')]['Subject'])
# Baseline adipose subjects
bl_adipose = set(gse224[(gse224['Tissue'] == 'Adipose') & (gse224['Condition'] == 'Baseline')]['Subject'])
paired_baseline = bl_muscle.intersection(bl_adipose)

print(f"\nSubjects with Baseline Muscle: {len(bl_muscle)} (Subjects: {sorted([int(x) for x in bl_muscle])})")
print(f"Subjects with Baseline Adipose: {len(bl_adipose)} (Subjects: {sorted([int(x) for x in bl_adipose])})")
print(f"Subjects with Paired Baseline Muscle + Adipose: {len(paired_baseline)} (Subjects: {sorted([int(x) for x in paired_baseline])})")

# GSE72462 breakdown
gse72 = pd.read_csv("data/geo/GSE72462_samples.csv")
print("\n" + "="*50)
print("GSE72462 breakdown:")
print(f"Total samples: {len(gse72)}")
import re
gse72['Subject'] = gse72['source_name_ch1'].apply(lambda x: re.search(r'subject\s*(\d+)', str(x)).group(1))
print(f"Unique subjects: {gse72['Subject'].nunique()} (Subjects: {sorted([int(x) for x in gse72['Subject'].unique()])})")
print("Tissues:\n", gse72['char_1'].value_counts())
print("Sex:\n", gse72['char_2'].value_counts())
print("Age:\n", gse72['char_3'].value_counts().head(5))
print("Insulin sensitivity class:\n", gse72['char_0'].value_counts())

# Timepoints: Baseline vs Post
gse72['Timepoint'] = gse72['title'].apply(lambda x: 'Baseline' if 'Baseline' in str(x) else 'Post_intervention')
print("Timepoints:\n", gse72['Timepoint'].value_counts())
