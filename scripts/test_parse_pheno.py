import sys
sys.path.insert(0, 'lib')
import rdata
import pandas as pd

sys.stdout.reconfigure(encoding='utf-8')

print("Testing rdata on PHENO.rda...")
try:
    parsed = rdata.parser.parse_file("data/motrpac/PHENO.rda")
    converted = rdata.conversion.convert(parsed)
    print("PHENO object keys:", converted.keys())
    df_pheno = converted['PHENO']
    print(f"PHENO shape: {df_pheno.shape}")
    print("PHENO columns (first 25):", df_pheno.columns[:25].tolist())
    df_pheno.to_parquet("data/motrpac/PHENO.parquet")
    print("Saved data/motrpac/PHENO.parquet!")
except Exception as e:
    print("Error parsing PHENO.rda:", e)

print("\nTesting rdata on TRNSCRPT_META.rda...")
try:
    parsed_meta = rdata.parser.parse_file("data/motrpac/TRNSCRPT_META.rda")
    converted_meta = rdata.conversion.convert(parsed_meta)
    print("TRNSCRPT_META keys:", converted_meta.keys())
    df_meta = converted_meta['TRNSCRPT_META']
    print(f"TRNSCRPT_META shape: {df_meta.shape}")
    print("TRNSCRPT_META columns (first 25):", df_meta.columns[:25].tolist())
    df_meta.to_parquet("data/motrpac/TRNSCRPT_META.parquet")
    print("Saved data/motrpac/TRNSCRPT_META.parquet!")
except Exception as e:
    print("Error parsing TRNSCRPT_META.rda:", e)
