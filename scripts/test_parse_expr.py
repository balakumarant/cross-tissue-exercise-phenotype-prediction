import sys
sys.path.insert(0, 'lib')
import rdata
import os
import pandas as pd

sys.stdout.reconfigure(encoding='utf-8')

for fname in ["TRNSCRPT_SKMGN_NORM_DATA.rda", "TRNSCRPT_SKMGN_RAW_COUNTS.rda"]:
    fpath = os.path.join("data/raw", fname)
    print("=" * 80)
    print(f"Inspecting {fname}...")
    parsed = rdata.parser.parse_file(fpath)
    converted = rdata.conversion.convert(parsed)
    print("Keys:", list(converted.keys()))
    obj_name = list(converted.keys())[0]
    df = converted[obj_name]
    print(f"Object: {obj_name}, Type: {type(df)}")
    if isinstance(df, pd.DataFrame):
        print(f"Shape: {df.shape}")
        print("Index preview (first 5):", df.index[:5].tolist())
        print("Columns preview (first 5):", df.columns[:5].tolist())
        print("Data preview (first 3 rows, 3 cols):")
        print(df.iloc[:3, :3])
    elif isinstance(df, dict):
        print(f"Dict keys: {list(df.keys())[:10]}")
