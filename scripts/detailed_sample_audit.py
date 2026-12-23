import gzip
import re
import os
import sys
import pandas as pd

sys.stdout.reconfigure(encoding='utf-8')

def parse_geo_matrix(filepath):
    meta = {}
    with gzip.open(filepath, "rt", encoding="utf-8", errors="ignore") as f:
        for line in f:
            if line.startswith("!series_matrix_table_begin"):
                break
            if line.startswith("!Sample_"):
                parts = line.strip().split("\t")
                key = parts[0]
                values = [p.strip('"') for p in parts[1:]]
                if key not in meta:
                    meta[key] = []
                meta[key].append(values)
    
    # Construct sample dataframe
    # Typically keys with 1 occurrence become columns
    # !Sample_characteristics_ch1 may have multiple rows
    gsm_ids = meta['!Sample_geo_accession'][0]
    df = pd.DataFrame({'GSM': gsm_ids})
    
    for key, val_list in meta.items():
        if key == '!Sample_geo_accession':
            continue
        if key == '!Sample_characteristics_ch1':
            for i, line_vals in enumerate(val_list):
                df[f"char_{i}"] = line_vals
        elif len(val_list) == 1:
            clean_key = key.replace('!Sample_', '')
            df[clean_key] = val_list[0]
        else:
            for i, line_vals in enumerate(val_list):
                clean_key = f"{key.replace('!Sample_', '')}_{i}"
                df[clean_key] = line_vals
    return df

for acc in ['GSE224310', 'GSE161749', 'GSE161750', 'GSE208032', 'GSE72462']:
    fp = f"data/geo/{acc}_series_matrix.txt.gz"
    if not os.path.exists(fp):
        continue
    df = parse_geo_matrix(fp)
    print("=" * 80)
    print(f"DATASET: {acc} (Shape: {df.shape})")
    print("Columns:", df.columns.tolist())
    print("\nFirst 3 rows:")
    for col in df.columns:
        print(f"  {col}: {df[col].iloc[:3].tolist()}")
    
    # Check subjects / participants
    # In source_name_ch1 or title or description, extract subject ID
    print("\nSample source_name_ch1 preview (first 10):")
    for s in df['source_name_ch1'].head(10):
        print("  ", s)
    
    if 'characteristics_ch1' in df.columns or any(c.startswith('char_') for c in df.columns):
        char_cols = [c for c in df.columns if c.startswith('char_')]
        print("\nCharacteristics columns:")
        for c in char_cols:
            print(f"  {c}: {df[c].value_counts().to_dict()}")
            
    df.to_csv(f"data/geo/{acc}_samples.csv", index=False)
    print(f"Saved data/geo/{acc}_samples.csv")
