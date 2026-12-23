"""
Individual Animal Prediction and Error Analysis Suite
Computes consensus predictions, residuals, stability across 20 CV repeats,
and generates publication-quality diagnostic plots.
"""

import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns

OUTPUT_DIR = "stage8_full_model_completion/06_individual_predictions"
PLOTS_DIR = os.path.join(OUTPUT_DIR, "individual_prediction_plots")
os.makedirs(PLOTS_DIR, exist_ok=True)

# 1. Load fold predictions from Section 03
fold_preds = pd.read_csv("stage8_full_model_completion/03_primary_model/primary_model_fold_predictions.csv")
fold_preds['animal_bid'] = fold_preds['animal_bid'].astype(str)
fold_preds['training_group'] = fold_preds['training_group'].str.capitalize()
fold_preds['sex'] = fold_preds['sex'].str.capitalize()

outcomes = fold_preds['outcome_name'].unique()

summary_records = []

for outcome in outcomes:
    sub = fold_preds[fold_preds['outcome_name'] == outcome].copy()
    
    # Group by animal_bid
    grouped = sub.groupby(['animal_bid', 'training_group', 'sex'])
    
    for (bid, group, sex), grp in grouped:
        y_true = grp['y_true'].iloc[0]
        preds = grp['y_pred'].values
        
        pred_mean = np.mean(preds)
        pred_sd = np.std(preds, ddof=1) if len(preds) > 1 else 0.0
        residual_mean = y_true - pred_mean
        abs_error_mean = np.abs(residual_mean)
        rel_error_pct = (abs_error_mean / (np.abs(y_true) + 1e-5)) * 100.0
        
        # 95% empirical interval of out-of-fold predictions across repeats
        ci_lower = np.percentile(preds, 2.5)
        ci_upper = np.percentile(preds, 97.5)
        
        summary_records.append({
            'outcome': outcome,
            'animal_bid': str(bid),
            'training_group': group,
            'sex': sex,
            'actual_value': y_true,
            'consensus_pred': pred_mean,
            'pred_sd_across_repeats': pred_sd,
            'consensus_residual': residual_mean,
            'consensus_abs_error': abs_error_mean,
            'rel_error_pct': rel_error_pct,
            'pred_ci95_lower': ci_lower,
            'pred_ci95_upper': ci_upper,
            'n_evaluations': len(preds)
        })

df_summary = pd.DataFrame(summary_records)
out_csv = os.path.join(OUTPUT_DIR, "individual_animal_predictions.csv")
df_summary.to_csv(out_csv, index=False)
print(f"Saved {out_csv} with {len(df_summary)} individual animal records.")

# Set visual style
sns.set_theme(style="whitegrid", font_scale=1.1)

# Generate plots for each outcome
for outcome in outcomes:
    sub = df_summary[df_summary['outcome'] == outcome].copy()
    unit = "mL/kg/min" if "vo2" in outcome else "%"
    outcome_name = r"$\Delta\mathrm{VO}_{2\mathrm{max}}$" if "vo2" in outcome else r"$\Delta\%\ \mathrm{Body\ Fat}$"
    
    # 1. Actual vs Predicted Scatter Plot with Group/Sex Faceting
    fig, ax = plt.subplots(figsize=(8, 7))
    palette = {'Control': '#7f7f7f', '4w': '#1f77b4', '8w': '#2ca02c'}
    markers = {'Female': 'o', 'Male': 's'}
    
    for grp in ['Control', '4w', '8w']:
        for s in ['Female', 'Male']:
            mask = (sub['training_group'] == grp) & (sub['sex'] == s)
            if mask.sum() > 0:
                pts = sub[mask]
                ax.errorbar(
                    pts['actual_value'], pts['consensus_pred'],
                    yerr=pts['pred_sd_across_repeats'] * 1.96,
                    fmt=markers[s], color=palette[grp],
                    label=f"{grp} ({s})", alpha=0.85, capsize=3, markersize=8
                )
                
    # Identity line
    lims = [
        min(sub['actual_value'].min(), sub['consensus_pred'].min()) - 1,
        max(sub['actual_value'].max(), sub['consensus_pred'].max()) + 1
    ]
    ax.plot(lims, lims, '--', color='black', alpha=0.6, label='Ideal (y = x)')
    ax.set_xlim(lims)
    ax.set_ylim(lims)
    ax.set_xlabel(f"Observed {outcome_name} ({unit})", fontweight='bold')
    ax.set_ylabel(f"Cross-Validated Predicted {outcome_name} ({unit})", fontweight='bold')
    ax.set_title(f"Primary M1 Model: Observed vs Predicted {outcome_name}\n(20 Repeated 5-Fold CV Consensus)", fontweight='bold')
    ax.legend(bbox_to_anchor=(1.02, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, f"{outcome}_observed_vs_predicted.png"), dpi=300)
    plt.close()
    
    # 2. Individual Residual Plot across Animals sorted by BID
    sub_sorted = sub.sort_values(by=['training_group', 'animal_bid']).reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(14, 6))
    colors = [palette[g] for g in sub_sorted['training_group']]
    bars = ax.bar(sub_sorted['animal_bid'], sub_sorted['consensus_residual'], color=colors, alpha=0.85, edgecolor='black', linewidth=0.5)
    ax.axhline(0, color='black', linestyle='-', linewidth=0.8)
    
    # Add SD error bars
    ax.errorbar(
        sub_sorted['animal_bid'], sub_sorted['consensus_residual'],
        yerr=sub_sorted['pred_sd_across_repeats'],
        fmt='none', ecolor='black', capsize=2, alpha=0.7
    )
    
    # Legend for groups
    from matplotlib.patches import Patch
    legend_elements = [
        Patch(facecolor=palette['Control'], edgecolor='black', label='Control'),
        Patch(facecolor=palette['4w'], edgecolor='black', label='4-Week Training'),
        Patch(facecolor=palette['8w'], edgecolor='black', label='8-Week Training')
    ]
    ax.legend(handles=legend_elements, loc='upper right')
    ax.set_xlabel("Animal Identifier (BID)", fontweight='bold')
    ax.set_ylabel(f"Prediction Error / Residual ({unit})", fontweight='bold')
    ax.set_title(f"Individual Animal Residuals across 20 Repeated CV Cycles: {outcome_name}", fontweight='bold')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, f"{outcome}_individual_residuals.png"), dpi=300)
    plt.close()

    # 3. Residual Distribution by Sex and Group
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.boxplot(data=sub, x='training_group', y='consensus_residual', hue='sex', palette='Set2', ax=ax)
    sns.stripplot(data=sub, x='training_group', y='consensus_residual', hue='sex', dodge=True, color='black', alpha=0.6, ax=ax)
    ax.axhline(0, color='red', linestyle='--', alpha=0.7)
    ax.set_xlabel("Training Group", fontweight='bold')
    ax.set_ylabel(f"Consensus Residual ({unit})", fontweight='bold')
    ax.set_title(f"Residual Distribution by Training Group and Sex: {outcome_name}", fontweight='bold')
    # clean up duplicate legend from stripplot
    handles, labels = ax.get_legend_handles_labels()
    ax.legend(handles[:2], labels[:2], title="Sex")
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, f"{outcome}_residual_distribution.png"), dpi=300)
    plt.close()

print(f"Generated all individual prediction plots in {PLOTS_DIR}.")
