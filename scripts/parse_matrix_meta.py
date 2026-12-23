import gzip
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

datasets = ['GSE224310', 'GSE161749', 'GSE161750', 'GSE208032', 'GSE72462']

for acc in datasets:
    filepath = f"data/geo/{acc}_series_matrix.txt.gz"
    if not os.path.exists(filepath):
        continue
    print("=" * 80)
    print(f"ANALYZING {acc} ({filepath})")
    print("=" * 80)
    
    sample_headers = {}
    with gzip.open(filepath, "rt", encoding="utf-8", errors="ignore") as f:
        for line in f:
            if line.startswith("!series_matrix_table_begin"):
                break
            if line.startswith("!Sample_"):
                parts = line.strip().split("\t")
                key = parts[0]
                values = parts[1:]
                if key not in sample_headers:
                    sample_headers[key] = []
                sample_headers[key].append(values)
            elif line.startswith("!Series_supplementary_file"):
                print("Series Supp:", line.strip())
            elif line.startswith("!Series_platform_id"):
                print("Series Platform:", line.strip())
            elif line.startswith("!Series_sample_id"):
                pass
                
    num_samples = len(sample_headers.get('!Sample_geo_accession', [[]])[0]) if '!Sample_geo_accession' in sample_headers else 0
    print(f"Total samples: {num_samples}")
    
    for k, v in sample_headers.items():
        if k == '!Sample_characteristics_ch1':
            print(f"  {k} ({len(v)} lines):")
            for i, line_vals in enumerate(v):
                unique_vals = set(line_vals)
                preview = list(unique_vals)[:5]
                print(f"    Line {i}: {len(unique_vals)} unique values, e.g. {preview}")
        else:
            unique_vals = set(v[0]) if v else set()
            preview = list(unique_vals)[:5]
            print(f"  {k}: {len(v)} occurrences, {len(unique_vals)} unique values, e.g. {preview}")
