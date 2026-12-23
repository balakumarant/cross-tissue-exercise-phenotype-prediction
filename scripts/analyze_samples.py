import pandas as pd
import re

for acc in ['GSE224310', 'GSE161749', 'GSE161750', 'GSE208032', 'GSE72462']:
    df = pd.read_csv(f"data/geo/{acc}_samples.csv")
    print("="*60)
    print(f"Dataset {acc}: {len(df)} samples")
    print("Columns:", [c for c in df.columns if not c.startswith('contact_') and not c.startswith('extract_')])
    
    # Extract subjects
    # In source_name_ch1 or description, extract subject ID
    def get_subject(row):
        for col in ['source_name_ch1', 'description', 'title']:
            val = str(row.get(col, ''))
            m = re.search(r'subject\s*(\d+)', val, re.IGNORECASE)
            if m:
                return m.group(1)
            m2 = re.search(r'rep(\d+)', val, re.IGNORECASE)
            if m2:
                return f"rep{m2.group(1)}"
        return "Unknown"
        
    df['Subject_ID'] = df.apply(get_subject, axis=1)
    print("Unique subjects count:", df['Subject_ID'].nunique())
    print("Sample subjects:", df['Subject_ID'].unique()[:10])
    
    # Check tissue and timepoint
    print("Titles preview (first 5):", df['title'].head(5).tolist())
    print("Source names preview (first 5):", df['source_name_ch1'].head(5).tolist())
    
    # Check if any column contains insulin, HOMA, Matsuda, glucose, OGTT
    clinical_cols = []
    for col in df.columns:
        # check unique values or col name
        col_text = " ".join(df[col].astype(str).tolist()[:5])
        if any(term in col_text.lower() for term in ['insulin', 'matsuda', 'homa', 'glucose', 'ogtt', 'responder', 'bmi', 'vo2']):
            clinical_cols.append(col)
    print("Potential clinical/outcome columns:", clinical_cols)
    for cc in clinical_cols:
        print(f"  Col {cc}: sample values: {df[cc].iloc[:5].tolist()}")
