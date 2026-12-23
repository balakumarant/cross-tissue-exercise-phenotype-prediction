import pandas as pd
import re

df = pd.read_csv("data/geo/GSE224310_samples.csv")

def extract_meta(row):
    title = str(row['title'])
    source = str(row['source_name_ch1'])
    
    # Subject
    subj_m = re.search(r'subject\s*(\d+)', source, re.IGNORECASE)
    subject = subj_m.group(1) if subj_m else None
    
    # Tissue
    tissue = "Muscle" if "Muscle" in title or "muscle" in source.lower() else "Adipose"
    
    # Timepoint / condition
    # E.g., Muscle_Baseline_rep1, Muscle_Baseline_Acute_rep1, Muscle_Post_Training_rep1, Muscle_Post_Training_Acute_rep1
    # SAT_Baseline_rep1, SAT_Baseline_Acute_rep1, SAT_Post_Training_rep1, SAT_Post_Training_Acute_rep1
    condition = "Unknown"
    if "baseline_acute" in title.lower() or "untrained after exercise" in source.lower():
        condition = "Baseline_Acute"
    elif "post_training_acute" in title.lower() or "post training after exercise" in source.lower():
        condition = "PostTraining_Acute"
    elif "baseline" in title.lower() or "before training" in source.lower() or "untrained before exercise" in source.lower():
        condition = "Baseline"
    elif "post_training" in title.lower() or "post training" in source.lower():
        condition = "PostTraining"
    
    return pd.Series({
        'GSM': row['GSM'],
        'Subject': subject,
        'Tissue': tissue,
        'Condition': condition,
        'Title': title,
        'Source': source
    })

parsed = df.apply(extract_meta, axis=1)
print("Parsed summary:")
print(pd.crosstab([parsed['Tissue'], parsed['Condition']], parsed['Subject'].notnull()))

print("\nCrosstab Tissue x Condition:")
print(pd.crosstab(parsed['Tissue'], parsed['Condition'], margins=True))

print("\nUnique subjects count:", parsed['Subject'].nunique())
print("Unique subjects:", sorted(parsed['Subject'].unique().astype(int)))

# Subject-level availability matrix:
subj_mat = pd.crosstab(parsed['Subject'], [parsed['Tissue'], parsed['Condition']])
print("\nSubject x (Tissue, Condition) table:")
print(subj_mat)
parsed.to_csv("data/geo/GSE224310_parsed_samples.csv", index=False)
