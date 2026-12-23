import pandas as pd
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

os.makedirs("results/dataset_audit", exist_ok=True)

pheno = pd.read_parquet("data/motrpac/PHENO.parquet")
tmeta = pd.read_parquet("data/motrpac/TRNSCRPT_META.parquet")

tmeta['bid'] = tmeta['BID'].astype(int)
pheno['bid'] = pheno['bid'].astype(int)

# Merge tmeta with animal-level pheno
animal_pheno = pheno.drop_duplicates('bid').set_index('bid')

mapping_rows = []
for idx, row in tmeta.iterrows():
    b_id = row['bid']
    p_id = int(row['PID']) if pd.notna(row['PID']) else None
    vial = str(row['viallabel'])
    tissue = str(row['Tissue'])
    
    # Tissue code
    tissue_code = "UNKNOWN"
    if "Gastrocnemius" in tissue:
        tissue_code = "SKMGN"
    elif "Vastus" in tissue:
        tissue_code = "SKMVL"
    elif "White Adipose" in tissue:
        tissue_code = "WATSC"
    elif "Brown Adipose" in tissue:
        tissue_code = "BAT"
    else:
        tissue_code = tissue.replace(" Powder", "")
        
    p_info = animal_pheno.loc[b_id] if b_id in animal_pheno.index else None
    
    group = p_info['group'] if p_info is not None else "Unknown"
    intervention = p_info['intervention'] if p_info is not None else "Unknown"
    sex = p_info['sex'] if p_info is not None else "Unknown"
    sac_time = p_info['sacrificetime'] if p_info is not None else "Unknown"
    d_sac = p_info['key.d_sacrifice'] if p_info is not None else "Unknown"
    
    vo2_change = p_info['calculated.variables.vo2_max_change'] if p_info is not None else None
    fat_change = p_info['calculated.variables.pct_body_fat_change'] if p_info is not None else None
    
    has_pheno = pd.notna(vo2_change) and pd.notna(fat_change)
    
    mapping_rows.append({
        'Animal_BID': b_id,
        'Animal_PID': p_id,
        'Vial_Label': vial,
        'Tissue_Description': tissue,
        'Tissue_Code': tissue_code,
        'Training_Group': group,
        'Intervention': intervention,
        'Sex': sex,
        'Sacrifice_Time': sac_time,
        'Sacrifice_Date': d_sac,
        'VO2_Max_Change': vo2_change,
        'Pct_Body_Fat_Change': fat_change,
        'Expression_File': f"TRNSCRPT_{tissue_code}_NORM_DATA.rda",
        'Phenotype_File': "PHENO.rda",
        'Matching_Status': "Matched_Complete_Pheno" if has_pheno else "Matched_Incomplete_Pheno"
    })

df_map = pd.DataFrame(mapping_rows)
print(f"Sample mapping table created with {len(df_map)} rows.")
print("Matching status distribution:")
print(df_map['Matching_Status'].value_counts())

df_map.to_csv("results/dataset_audit/motrpac_sample_mapping.csv", index=False)
print("Saved results/dataset_audit/motrpac_sample_mapping.csv!")

# Unique animal level summary
animal_summary = df_map.drop_duplicates('Animal_BID')
print(f"\nUnique animal count: {len(animal_summary)}")
print("Unique animals by Matching_Status:")
print(animal_summary['Matching_Status'].value_counts())
