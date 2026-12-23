import os
import sys
import pandas as pd

sys.stdout.reconfigure(encoding='utf-8')

pda = pd.read_csv('stage3_1_audit/paired_difference_audit.csv')
print("Columns in paired_difference_audit.csv:", pda.columns.tolist())
print(pda.to_string())
