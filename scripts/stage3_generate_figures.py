"""
Stage 3: Figure Generation Script
MoTrPAC Rat Cohort Exploratory Modeling
Generates Figures 1 through 9 saved as high-resolution PNGs in figures/
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style='ticks', font_scale=1.1)
plt.rcParams['font.sans-serif'] = 'Arial'
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['figure.dpi'] = 300

os.makedirs('figures', exist_ok=True)

# Load data
cohort = pd.read_csv('data/processed/analysis_cohort.csv')
pheno = pd.read_csv('data/processed/phenotype_validated.csv')
p30 = pheno[cohort['eligible_30_animal_outcome_cohort'] == 1].copy()
comp = pd.read_csv('results/model_comparison.csv')
paired = pd.read_csv('results/paired_model_differences.csv')
oof = pd.read_csv('results/out_of_fold_predictions.csv')
perm = pd.read_csv('results/permutation_results.csv')
feat = pd.read_csv('results/feature_stability.csv')

# --- FIGURE 1: Cohort and Modeling Workflow Diagram ---
fig, ax = plt.subplots(figsize=(10, 6))
ax.axis('off')
boxes = [
    ("Total Registry\nN = 147", 0.1, 0.75, 0.2, 0.18, "#d9edf7"),
    ("Multi-Tissue RNA-Seq\nN = 50 (25F, 25M)", 0.4, 0.75, 0.22, 0.18, "#dff0d8"),
    ("Primary Outcome Cohort\nN = 30 (15F, 15M)\n10 Control, 10 4w, 10 8w", 0.72, 0.75, 0.24, 0.18, "#dff0d8"),
    ("Excluded Early Sacrifice\nN = 20 (10 Wk 1, 10 Wk 2)\nNo follow-up physiology", 0.4, 0.45, 0.22, 0.18, "#f2dede"),
    ("Repeated Stratified 5-Fold CV\n(20 Random Repeats = 100 Folds)\nBalanced by Group & Sex", 0.72, 0.45, 0.24, 0.18, "#fcf8e3"),
    ("Model Tiers Evaluated\nM1: Covariates Only\nM2: M1 + Muscle (SKMGN, SKMVL)\nM3: M1 + Adipose (WATSC, BAT)\nM4: M1 + Paired Tissues", 0.72, 0.1, 0.24, 0.24, "#fcf8e3")
]
for text, x, y, w, h, col in boxes:
    rect = plt.Rectangle((x, y), w, h, facecolor=col, edgecolor='black', linewidth=1.5, transform=ax.transAxes, zorder=2)
    ax.add_patch(rect)
    ax.text(x + w/2, y + h/2, text, ha='center', va='center', transform=ax.transAxes, fontsize=10, weight='bold')

# Add arrows
ax.annotate('', xy=(0.4, 0.84), xytext=(0.3, 0.84), arrowprops=dict(facecolor='black', width=1.5, headwidth=8))
ax.annotate('', xy=(0.72, 0.84), xytext=(0.62, 0.84), arrowprops=dict(facecolor='black', width=1.5, headwidth=8))
ax.annotate('', xy=(0.51, 0.63), xytext=(0.51, 0.75), arrowprops=dict(facecolor='black', width=1.5, headwidth=8))
ax.annotate('', xy=(0.84, 0.63), xytext=(0.84, 0.75), arrowprops=dict(facecolor='black', width=1.5, headwidth=8))
ax.annotate('', xy=(0.84, 0.34), xytext=(0.84, 0.45), arrowprops=dict(facecolor='black', width=1.5, headwidth=8))

plt.title("Figure 1: MoTrPAC Rat Cohort Workflow and Evaluation Framework", fontsize=14, weight='bold', pad=15)
plt.tight_layout()
plt.savefig('figures/fig1_workflow.png', dpi=300)
plt.close()

# --- FIGURE 2: Outcome Distributions by Training Group and Sex ---
fig, axes = plt.subplots(1, 2, figsize=(13, 5))

# VO2max change
sns.boxplot(data=p30, x='training_group', y='vo2_max_change_verified', hue='sex', palette='Set2', ax=axes[0])
sns.stripplot(data=p30, x='training_group', y='vo2_max_change_verified', hue='sex', dodge=True, color='black', alpha=0.7, size=6, ax=axes[0])
axes[0].set_title("A: Peak Aerobic Capacity Change (ΔVO₂max)", weight='bold')
axes[0].set_xlabel("Training Duration Group")
axes[0].set_ylabel("ΔVO₂max (mL·kg⁻¹·min⁻¹)")
axes[0].axhline(0, color='gray', linestyle='--', alpha=0.7)
handles, labels = axes[0].get_legend_handles_labels()
axes[0].legend(handles[:2], labels[:2], title="Sex")

# Body fat % change
sns.boxplot(data=p30, x='training_group', y='pct_body_fat_change_verified', hue='sex', palette='Set2', ax=axes[1])
sns.stripplot(data=p30, x='training_group', y='pct_body_fat_change_verified', hue='sex', dodge=True, color='black', alpha=0.7, size=6, ax=axes[1])
axes[1].set_title("B: Adiposity Change (Δ% Body Fat)", weight='bold')
axes[1].set_xlabel("Training Duration Group")
axes[1].set_ylabel("Δ% Body Fat (percentage points)")
axes[1].axhline(0, color='gray', linestyle='--', alpha=0.7)
handles, labels = axes[1].get_legend_handles_labels()
axes[1].legend(handles[:2], labels[:2], title="Sex")

plt.suptitle("Figure 2: Physiological Adaptation Distributions Across Experimental Strata (N = 30)", fontsize=13, weight='bold', y=1.03)
sns.despine()
plt.tight_layout()
plt.savefig('figures/fig2_outcome_distributions.png', dpi=300, bbox_inches='tight')
plt.close()

# --- FIGURE 3: Covariate Correlation Matrix ---
covs = p30[['vo2_max_baseline', 'pct_body_fat_baseline', 'baseline_weight_grams', 'vo2_max_change_verified', 'pct_body_fat_change_verified']].copy()
covs.columns = ['Base VO₂max', 'Base Body Fat %', 'Base Body Weight', 'ΔVO₂max', 'ΔBody Fat %']
corr = covs.corr()

plt.figure(figsize=(7, 6))
sns.heatmap(corr, annot=True, cmap='coolwarm', vmin=-1, vmax=1, fmt='.2f', square=True, cbar_kws={'label': 'Pearson Correlation (r)'})
plt.title("Figure 3: Inter-Correlation Among Baseline Covariates and Outcomes", fontsize=12, weight='bold', pad=15)
plt.tight_layout()
plt.savefig('figures/fig3_covariate_correlations.png', dpi=300)
plt.close()

# --- FIGURE 4: Tissue Expression Quality Summary ---
manifest = pd.read_csv('data/processed/expression_sample_manifest.csv')
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Filtered gene counts
sns.barplot(data=manifest, x='tissue_code', y='num_genes_norm_filtered', palette='Blues_d', ax=axes[0])
axes[0].set_title("A: Expressed Transcripts Retained After Filtering", weight='bold')
axes[0].set_xlabel("Tissue Depot")
axes[0].set_ylabel("Number of Genes")
for p in axes[0].patches:
    axes[0].annotate(f"{int(p.get_height()):,}", (p.get_x() + p.get_width() / 2., p.get_height() - 1500),
                    ha='center', va='center', color='white', weight='bold')

# Raw zero fractions
sns.barplot(data=manifest, x='tissue_code', y='raw_zero_fraction', palette='Purples_d', ax=axes[1])
axes[1].set_title("B: Raw Count Zero-Expression Fraction", weight='bold')
axes[1].set_xlabel("Tissue Depot")
axes[1].set_ylabel("Proportion of Zero Counts")
for p in axes[1].patches:
    axes[1].annotate(f"{p.get_height()*100:.1f}%", (p.get_x() + p.get_width() / 2., p.get_height() - 0.06),
                    ha='center', va='center', color='white', weight='bold')

plt.suptitle("Figure 4: RNA-Seq QC Metrics Across Hindlimb Muscle and Adipose Depots", fontsize=13, weight='bold', y=1.02)
sns.despine()
plt.tight_layout()
plt.savefig('figures/fig4_expression_qc_summary.png', dpi=300, bbox_inches='tight')
plt.close()

# --- FIGURE 5: Out-of-Fold Performance Comparison (M1-M4) ---
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

vo2_comp = comp[comp['outcome_name'] == 'delta_vo2max'].sort_values('mean_rmse')
sns.barplot(data=vo2_comp, x='mean_rmse', y='model_name', palette='viridis', ax=axes[0])
axes[0].set_title("A: Out-of-Fold RMSE (ΔVO₂max, mL/kg/min)\n(Lower is better)", weight='bold')
axes[0].set_xlabel("Mean Test RMSE ± SD")
axes[0].set_ylabel("Model Configuration")
for i, row in enumerate(vo2_comp.itertuples()):
    axes[0].errorbar(row.mean_rmse, i, xerr=row.sd_rmse, color='black', capsize=3)
    axes[0].annotate(f"R²={row.mean_r2:.2f}", (row.mean_rmse + 0.3, i), va='center', fontsize=9)

fat_comp = comp[comp['outcome_name'] == 'delta_pct_body_fat'].sort_values('mean_rmse')
sns.barplot(data=fat_comp, x='mean_rmse', y='model_name', palette='magma', ax=axes[1])
axes[1].set_title("B: Out-of-Fold RMSE (Δ% Body Fat, % pts)\n(Lower is better)", weight='bold')
axes[1].set_xlabel("Mean Test RMSE ± SD")
axes[1].set_ylabel("")
for i, row in enumerate(fat_comp.itertuples()):
    axes[1].errorbar(row.mean_rmse, i, xerr=row.sd_rmse, color='black', capsize=3)
    axes[1].annotate(f"R²={row.mean_r2:.2f}", (row.mean_rmse + 0.1, i), va='center', fontsize=9)

plt.suptitle("Figure 5: Out-of-Fold Cross-Validation Performance Comparison (20 Repeats of 5-Fold CV)", fontsize=13, weight='bold', y=1.02)
sns.despine()
plt.tight_layout()
plt.savefig('figures/fig5_model_performance_comparison.png', dpi=300, bbox_inches='tight')
plt.close()

# --- FIGURE 6: Paired Differences (Relative to M1) ---
fig, ax = plt.subplots(figsize=(10, 6))
paired_vo2 = paired[paired['outcome_name'] == 'delta_vo2max'].sort_values('mean_delta_rmse')
sns.barplot(data=paired_vo2, x='mean_delta_rmse', y='comparison_model', palette='Reds_d', ax=ax)
for i, row in enumerate(paired_vo2.itertuples()):
    ax.errorbar(row.mean_delta_rmse, i, xerr=row.sd_delta_rmse, color='black', capsize=3)
    ax.annotate(f"p={row.wilcoxon_p_value:.1e}", (row.mean_delta_rmse + 0.2, i), va='center', fontsize=9, weight='bold')

ax.axvline(0, color='blue', linestyle='--', linewidth=1.5, label='M1 Reference Baseline')
ax.set_title("Figure 6: Paired Difference in Prediction Error Relative to Baseline Model M1 (ΔVO₂max)\n(Positive ΔRMSE indicates increased error / worse performance than M1)", fontsize=11, weight='bold')
ax.set_xlabel("Mean Paired ΔRMSE (Model - M1) in mL·kg⁻¹·min⁻¹")
ax.set_ylabel("Comparison Model")
ax.legend(loc='lower right')
sns.despine()
plt.tight_layout()
plt.savefig('figures/fig6_paired_differences.png', dpi=300)
plt.close()

# --- FIGURE 7: Observed vs Out-of-Fold Estimated Outcomes ---
oof_vo2 = oof[(oof['outcome_name'] == 'delta_vo2max') & (oof['repeat_id'] == 1)]
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# M1
sub_m1 = oof_vo2[oof_vo2['model_name'] == 'M1']
sns.scatterplot(data=sub_m1, x='y_true', y='y_pred', hue='training_group', style='sex', s=80, palette='tab10', ax=axes[0])
axes[0].plot([-16, 20], [-16, 20], 'k--', alpha=0.7, label='Identity line')
axes[0].set_title("A: Model M1 (Covariates Only)\nOut-of-Fold R² = 0.69, RMSE = 4.48", weight='bold')
axes[0].set_xlabel("Observed ΔVO₂max (mL·kg⁻¹·min⁻¹)")
axes[0].set_ylabel("Out-of-Fold Predicted ΔVO₂max")
axes[0].legend(loc='upper left', fontsize=8)

# M4a
sub_m4a = oof_vo2[oof_vo2['model_name'] == 'M4a_SKMGN_WATSC']
sns.scatterplot(data=sub_m4a, x='y_true', y='y_pred', hue='training_group', style='sex', s=80, palette='tab10', ax=axes[1])
axes[1].plot([-16, 20], [-16, 20], 'k--', alpha=0.7, label='Identity line')
axes[1].set_title("B: Model M4a (M1 + SKMGN + WATSC)\nOut-of-Fold R² = 0.14, RMSE = 7.46", weight='bold')
axes[1].set_xlabel("Observed ΔVO₂max (mL·kg⁻¹·min⁻¹)")
axes[1].set_ylabel("Out-of-Fold Predicted ΔVO₂max")
axes[1].legend(loc='upper left', fontsize=8)

plt.suptitle("Figure 7: Observed vs Out-of-Fold Estimated Aerobic Adaptation", fontsize=13, weight='bold', y=1.02)
sns.despine()
plt.tight_layout()
plt.savefig('figures/fig7_observed_vs_predicted.png', dpi=300, bbox_inches='tight')
plt.close()

# --- FIGURE 8: Sensitivity Analysis Summary ---
sens_data = comp[(comp['outcome_name'] == 'delta_vo2max') & (comp['model_name'].isin(['M1', 'M1_nobaseline', 'M2a_SKMGN', 'M2b_SKMVL', 'M3a_WATSC', 'M3b_BAT']))].copy()
fig, ax = plt.subplots(figsize=(9, 5))
sns.barplot(data=sens_data, x='model_name', y='mean_r2', palette='Set1', ax=ax)
ax.errorbar(range(len(sens_data)), sens_data['mean_r2'], yerr=sens_data['sd_r2'], fmt='none', c='black', capsize=4)
ax.set_title("Figure 8: Sensitivity Analysis: Impact of Baseline Covariate and Tissue Depot Selection on R²", fontsize=11, weight='bold')
ax.set_xlabel("Model Specification")
ax.set_ylabel("Out-of-Fold R² (Mean ± SD)")
ax.axhline(0, color='gray', linestyle='--')
for i, v in enumerate(sens_data['mean_r2']):
    ax.text(i, v + 0.03, f"{v:.2f}", ha='center', weight='bold')
sns.despine()
plt.tight_layout()
plt.savefig('figures/fig8_sensitivity_summary.png', dpi=300)
plt.close()

# --- FIGURE 9: Permutation Distribution & Feature Stability ---
fig, axes = plt.subplots(1, 2, figsize=(13, 5))

# Permutation R2 distribution
sns.histplot(perm['m4a_r2'], kde=True, color='gray', ax=axes[0], bins=20)
axes[0].axvline(comp.query("outcome_name=='delta_vo2max' and model_name=='M4a_SKMGN_WATSC'")['mean_r2'].values[0],
                color='red', linestyle='--', linewidth=2, label='Observed M4a R² (0.14)')
axes[0].axvline(comp.query("outcome_name=='delta_vo2max' and model_name=='M1'")['mean_r2'].values[0],
                color='blue', linestyle='-', linewidth=2, label='Observed M1 R² (0.69)')
axes[0].set_title("A: Permutation Null Distribution (200 Iterations)\nEmpirical p-value testing", weight='bold')
axes[0].set_xlabel("Out-of-Fold R² Under Permuted Outcomes")
axes[0].set_ylabel("Frequency")
axes[0].legend(loc='upper right')

# Feature stability bar
feat_val = feat['mean_jaccard_similarity'].values[0]
axes[1].bar(['ElasticNet (SKMGN)'], [feat_val], color='coral', width=0.4)
axes[1].set_ylim(0, 1.0)
axes[1].axhline(0.5, color='darkgreen', linestyle=':', label='Moderate Stability Threshold (0.5)')
axes[1].axhline(0.2, color='gray', linestyle='--', label='Low Stability Threshold (0.2)')
axes[1].text(0, feat_val + 0.03, f"Jaccard = {feat_val:.4f}\n(Severe Instability)", ha='center', weight='bold')
axes[1].set_title("B: Feature Selection Stability Across CV Folds\n(Pairwise Jaccard Index)", weight='bold')
axes[1].set_ylabel("Mean Jaccard Similarity Index")
axes[1].legend(loc='upper right')

plt.suptitle("Figure 9: Permutation Significance Benchmark and Gene Selection Stability", fontsize=13, weight='bold', y=1.02)
sns.despine()
plt.tight_layout()
plt.savefig('figures/fig9_feature_stability_and_permutation.png', dpi=300, bbox_inches='tight')
plt.close()

print("All 9 figures generated and saved in figures/ successfully!")
