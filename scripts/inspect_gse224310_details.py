import pandas as pd
import re

for acc in ['GSE161749', 'GSE161750', 'GSE208032', 'GSE224310']:
    df = pd.read_csv(f"data/geo/{acc}_samples.csv")
    print("="*60)
    print(f"Dataset {acc}: {len(df)} samples")
    print("Titles:", df['title'].value_counts().head(10).to_dict())
    print("char_0:", df['char_0'].value_counts().to_dict() if 'char_0' in df else "no char_0")
    if 'char_1' in df:
        print("char_1:", df['char_1'].value_counts().to_dict())
    if 'char_2' in df:
        print("char_2:", df['char_2'].value_counts().to_dict())
    
    # Let's see unique conditions:
    # Look at title breakdown:
    # E.g. Muscle vs Adipose, Baseline vs Post_Training vs Acute, etc.
    titles = df['title'].tolist()
    sources = df['source_name_ch1'].tolist()
    for t, s in zip(titles[:15], sources[:15]):
        print(f"  {t}  -->  {s}")
