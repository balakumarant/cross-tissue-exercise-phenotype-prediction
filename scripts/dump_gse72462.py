import pandas as pd
import sys

sys.stdout.reconfigure(encoding='utf-8')

df = pd.read_csv("data/geo/GSE72462_samples.csv")
print("GSE72462 columns:")
for col in df.columns:
    print(f"{col}: {df[col].iloc[0]}")

print("\nAll 36 rows summary:")
cols_to_show = ['GSM', 'title', 'source_name_ch1', 'char_0', 'char_1', 'char_2', 'char_3', 'description']
print(df[cols_to_show].to_string())
