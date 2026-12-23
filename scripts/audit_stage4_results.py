import os
import sys
import pandas as pd
import numpy as np

sys.stdout.reconfigure(encoding='utf-8')

print("=== 1. Metric Recalculation Audit ===")
mr = pd.read_csv('stage3_1_audit/metric_recalculation.csv')
for _, r in mr.iterrows():
    print(f"{r['outcome_name']} | {r['model_name']} | Pooled RMSE: {r['mean_pooled_rmse']:.3f} +/- {r['sd_pooled_rmse']:.3f} | Pooled R2: {r['mean_pooled_r2']:.3f} +/- {r['sd_pooled_r2']:.3f} | Fold RMSE: {r['mean_fold_rmse']:.3f} | Fold R2: {r['mean_fold_r2']:.3f}")

print("\n=== 2. Paired Difference Audit ===")
pda = pd.read_csv('stage3_1_audit/paired_difference_audit.csv')
for _, r in pda.iterrows():
    print(f"{r['comparison_model']} | delta_RMSE: {r['mean_rep_delta_rmse']:.3f} +/- {r['sd_rep_delta_rmse']:.3f} | t_stat: {r['corrected_t_stat']:.3f} | p_val: {r['corrected_p_value']:.4f} | sig: {r['significant_corrected_05']}")

print("\n=== 3. Permutation Audit ===")
with open('stage3_1_audit/permutation_audit.md', 'r', encoding='utf-8') as f:
    lines = [line.strip() for line in f if line.strip().startswith('|') or 'RMSE' in line or 'p-value' in line][:20]
    for l in lines:
        print(l)

print("\n=== 4. Feature Stability ===")
fs = pd.read_csv('results/feature_stability.csv')
print(fs.to_string())

print("\n=== 5. Model Comparison CSV in results ===")
mc = pd.read_csv('results/model_comparison.csv')
print(mc.to_string())
