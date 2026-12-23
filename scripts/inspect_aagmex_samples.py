import gzip
import os
import sys
import pandas as pd
import re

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
            elif line.startswith("!Series_supplementary_file"):
                print("Series Supp:", line.strip())
            elif line.startswith("!Series_platform_id"):
                print("Series Platform:", line.strip())
                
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

for acc in ['GSE95674', 'GSE95675']:
    fp = f"data/aagmex/{acc}_series_matrix.txt.gz"
    if not os.path.exists(fp):
        continue
    df = parse_geo_matrix(fp)
    print("=" * 80)
    print(f"DATASET {acc}: {len(df)} samples")
    print("Columns:", [c for c in df.columns if not c.startswith('contact_') and not c.startswith('extract_')])
    
    print("\nFirst 3 rows of key metadata:")
    for col in ['GSM', 'title', 'source_name_ch1', 'description']:
        if col in df:
            print(f"  {col}: {df[col].iloc[:3].tolist()}")
            
    char_cols = [c for c in df.columns if c.startswith('char_')]
    print(f"\nCharacteristics columns ({len(char_cols)} found):")
    for c in char_cols:
        val_sample = df[c].value_counts().head(5).to_dict()
        print(f"  {c}: {len(df[c].unique())} unique values, preview: {val_sample}")
        
    df.to_csv(f"data/aagmex/{acc}_samples.csv", index=False)
    print(f"Saved data/aagmex/{acc}_samples.csv")
