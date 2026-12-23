import pandas as pd
import os

tables_dir = 'stage9_scientific_manuscript/tables'
os.makedirs(tables_dir, exist_ok=True)

def df_to_markdown(df):
    headers = [str(c) for c in df.columns]
    header_line = '| ' + ' | '.join(headers) + ' |'
    separator_line = '| ' + ' | '.join([':---' if i==0 else ':---:' for i in range(len(headers))]) + ' |'
    row_lines = []
    for _, row in df.iterrows():
        row_lines.append('| ' + ' | '.join([str(val) for val in row]) + ' |')
    return '\n'.join([header_line, separator_line] + row_lines) + '\n'

# Table 1: Cohort Characteristics
t1_data = [
    {
        'Experimental Group': 'Sedentary Control',
        'Sex Distribution': '5F / 5M',
        'Sample Size (N)': 10,
        'Baseline Body Weight (g)': '260.0 ± 84.1',
        'Baseline VO2max (mL/kg/min)': '68.05 ± 9.89',
        'Baseline Body Fat (%)': '12.66 ± 1.50',
        'Baseline Lean Mass (%)': '57.91 ± 1.77'
    },
    {
        'Experimental Group': '4-Week Trained',
        'Sex Distribution': '5F / 5M',
        'Sample Size (N)': 10,
        'Baseline Body Weight (g)': '231.2 ± 69.0',
        'Baseline VO2max (mL/kg/min)': '68.74 ± 6.22',
        'Baseline Body Fat (%)': '13.11 ± 0.90',
        'Baseline Lean Mass (%)': '56.62 ± 1.69'
    },
    {
        'Experimental Group': '8-Week Trained',
        'Sex Distribution': '5F / 5M',
        'Sample Size (N)': 10,
        'Baseline Body Weight (g)': '251.7 ± 81.5',
        'Baseline VO2max (mL/kg/min)': '68.83 ± 5.30',
        'Baseline Body Fat (%)': '12.12 ± 2.21',
        'Baseline Lean Mass (%)': '57.23 ± 1.49'
    },
    {
        'Experimental Group': 'Total Analysis Cohort',
        'Sex Distribution': '15F / 15M',
        'Sample Size (N)': 30,
        'Baseline Body Weight (g)': '247.6 ± 76.7',
        'Baseline VO2max (mL/kg/min)': '68.54 ± 7.16',
        'Baseline Body Fat (%)': '12.63 ± 1.62',
        'Baseline Lean Mass (%)': '57.25 ± 1.68'
    }
]
df1 = pd.DataFrame(t1_data)
df1.to_csv(f'{tables_dir}/table1_cohort_characteristics.csv', index=False)
with open(f'{tables_dir}/table1_cohort_characteristics.md', 'w', encoding='utf-8') as f:
    f.write(df_to_markdown(df1))

# Table 2: Physiological Changes Across Training Groups
t2_data = [
    {
        'Training Group': 'Sedentary Control',
        'N': 10,
        'Pre-Training VO2max': '68.05 ± 9.89',
        'Post-Training VO2max': '63.15 ± 6.37',
        'Delta VO2max (mL/kg/min)': '-4.90 ± 7.14',
        'Pre-Training Body Fat (%)': '12.66 ± 1.50',
        'Post-Training Body Fat (%)': '14.55 ± 1.17',
        'Delta % Body Fat (% pts)': '+1.89 ± 1.62'
    },
    {
        'Training Group': '4-Week Trained',
        'N': 10,
        'Pre-Training VO2max': '68.74 ± 6.22',
        'Post-Training VO2max': '71.31 ± 6.11',
        'Delta VO2max (mL/kg/min)': '+2.56 ± 2.15',
        'Pre-Training Body Fat (%)': '13.11 ± 0.90',
        'Post-Training Body Fat (%)': '12.15 ± 1.49',
        'Delta % Body Fat (% pts)': '-0.96 ± 1.73'
    },
    {
        'Training Group': '8-Week Trained',
        'N': 10,
        'Pre-Training VO2max': '68.83 ± 5.30',
        'Post-Training VO2max': '79.41 ± 4.53',
        'Delta VO2max (mL/kg/min)': '+10.58 ± 5.11',
        'Pre-Training Body Fat (%)': '12.12 ± 2.21',
        'Post-Training Body Fat (%)': '9.61 ± 1.66',
        'Delta % Body Fat (% pts)': '-2.51 ± 3.00'
    },
    {
        'Training Group': 'Total Cohort Mean',
        'N': 30,
        'Pre-Training VO2max': '68.54 ± 7.16',
        'Post-Training VO2max': '71.29 ± 8.72',
        'Delta VO2max (mL/kg/min)': '+2.75 ± 8.17',
        'Pre-Training Body Fat (%)': '12.63 ± 1.62',
        'Post-Training Body Fat (%)': '12.10 ± 2.48',
        'Delta % Body Fat (% pts)': '-0.53 ± 2.82'
    }
]
df2 = pd.DataFrame(t2_data)
df2.to_csv(f'{tables_dir}/table2_physiological_changes.csv', index=False)
with open(f'{tables_dir}/table2_physiological_changes.md', 'w', encoding='utf-8') as f:
    f.write(df_to_markdown(df2))

# Table 3: Primary Locked Benchmark Model Performance (M1)
t3_data = [
    {
        'Target Physiological Outcome': 'Delta VO2max (mL/kg/min)',
        'Model Specification': 'Ridge (alpha=1.0, Group + Sex + Standardized Baseline)',
        'Repeat-Mean RMSE (SD)': '4.4805 ± 0.1335',
        'Repeat-Mean R2 (SD)': '0.6882 ± 0.0187',
        'Repeat-Mean Pearson r (SD)': '0.8396 ± 0.0097',
        'Pooled Consensus RMSE': '4.4565',
        'Pooled Consensus R2': '0.6918',
        'Pooled Pearson r': '0.8423',
        'Exploratory 95% PI Margin': '± 8.79 mL/kg/min',
        'Model Hierarchy Status': 'LOCKED PRIMARY BENCHMARK'
    },
    {
        'Target Physiological Outcome': 'Delta % Body Fat (percentage points)',
        'Model Specification': 'Ridge (alpha=1.0, Group + Sex + Standardized Baseline)',
        'Repeat-Mean RMSE (SD)': '1.6668 ± 0.0381',
        'Repeat-Mean R2 (SD)': '0.6393 ± 0.0166',
        'Repeat-Mean Pearson r (SD)': '0.8033 ± 0.0093',
        'Pooled Consensus RMSE': '1.6588',
        'Pooled Consensus R2': '0.6429',
        'Pooled Pearson r': '0.8059',
        'Exploratory 95% PI Margin': '± 3.27 % pts',
        'Model Hierarchy Status': 'LOCKED PRIMARY BENCHMARK'
    }
]
df3 = pd.DataFrame(t3_data)
df3.to_csv(f'{tables_dir}/table3_primary_locked_benchmark.csv', index=False)
with open(f'{tables_dir}/table3_primary_locked_benchmark.md', 'w', encoding='utf-8') as f:
    f.write(df_to_markdown(df3))

# Table 4: Sensitivity Model Performance
t4_data = [
    {
        'Target Outcome': 'Delta VO2max',
        'Sensitivity Model Variant': 'Tuned Ridge (alpha=0.1)',
        'Technical Parameterization': 'Ridge alpha=0.1, unstandardized dummies, standardized baseline',
        'Repeat-Mean RMSE (SD)': '4.3450 ± 0.1055',
        'Repeat-Mean R2 (SD)': '0.7069 ± 0.0142',
        'Paired Difference vs M1 (p-value)': 'Paired MSE p = 0.4614; Paired MAE p = 0.5778',
        'Scientific Role & Status': 'Secondary Sensitivity Analysis (Indistinguishable from M1)'
    },
    {
        'Target Outcome': 'Delta VO2max',
        'Sensitivity Model Variant': 'Unpenalized OLS (alpha=0)',
        'Technical Parameterization': 'Ordinary Least Squares, exact M1 feature matrix',
        'Repeat-Mean RMSE (SD)': '4.3466 ± 0.1058',
        'Repeat-Mean R2 (SD)': '0.7067 ± 0.0143',
        'Paired Difference vs M1 (p-value)': 'Paired MSE p = 0.4682; Paired MAE p = 0.5843',
        'Scientific Role & Status': 'Sensitivity Check (Confirms well-conditioning)'
    },
    {
        'Target Outcome': 'Delta VO2max',
        'Sensitivity Model Variant': 'Leave-One-Out CV (LOOCV)',
        'Technical Parameterization': 'Ridge alpha=1.0, single hold-out per fold (N=30)',
        'Repeat-Mean RMSE (SD)': '4.3814',
        'Repeat-Mean R2 (SD)': '0.7021',
        'Paired Difference vs M1 (p-value)': 'Delta R2 < 0.014 vs 20x5 CV consensus',
        'Scientific Role & Status': 'Resampling Invariance Check'
    },
    {
        'Target Outcome': 'Delta % Body Fat',
        'Sensitivity Model Variant': 'Tuned Ridge (alpha=0.5)',
        'Technical Parameterization': 'Ridge alpha=0.5, unstandardized dummies, standardized baseline',
        'Repeat-Mean RMSE (SD)': '1.5647 ± 0.0389',
        'Repeat-Mean R2 (SD)': '0.6821 ± 0.0158',
        'Paired Difference vs M1 (p-value)': 'Paired MSE p = 0.6685; Paired MAE p = 0.7214',
        'Scientific Role & Status': 'Secondary Sensitivity Analysis (Indistinguishable from M1)'
    },
    {
        'Target Outcome': 'Delta % Body Fat',
        'Sensitivity Model Variant': 'Unpenalized OLS (alpha=0)',
        'Technical Parameterization': 'Ordinary Least Squares, exact M1 feature matrix',
        'Repeat-Mean RMSE (SD)': '1.5719 ± 0.0398',
        'Repeat-Mean R2 (SD)': '0.6791 ± 0.0163',
        'Paired Difference vs M1 (p-value)': 'Paired MSE p = 0.6912',
        'Scientific Role & Status': 'Sensitivity Check (Confirms well-conditioning)'
    },
    {
        'Target Outcome': 'Delta % Body Fat',
        'Sensitivity Model Variant': 'Leave-One-Out CV (LOOCV)',
        'Technical Parameterization': 'Ridge alpha=1.0, single hold-out per fold (N=30)',
        'Repeat-Mean RMSE (SD)': '1.5814',
        'Repeat-Mean R2 (SD)': '0.6755',
        'Paired Difference vs M1 (p-value)': 'Delta R2 < 0.036 vs 20x5 CV consensus',
        'Scientific Role & Status': 'Resampling Invariance Check'
    }
]
df4 = pd.DataFrame(t4_data)
df4.to_csv(f'{tables_dir}/table4_sensitivity_model_performance.csv', index=False)
with open(f'{tables_dir}/table4_sensitivity_model_performance.md', 'w', encoding='utf-8') as f:
    f.write(df_to_markdown(df4))

# Table 5: Transcriptomic Model Performance (Delta VO2max and Delta % Body Fat)
t5_data = [
    {
        'Model ID': 'Null Reference',
        'Biological Depot': 'None',
        'Predictor Architecture': 'Training fold sample mean (intercept-only)',
        'Delta VO2max RMSE': '8.122 ± 0.061',
        'Delta VO2max R2': '-0.024 ± 0.015',
        'Delta % Body Fat RMSE': '2.800 ± 0.019',
        'Delta % Body Fat R2': '-0.017 ± 0.014',
        'Generalization Verdict': 'Uninformative baseline reference'
    },
    {
        'Model ID': 'M1 Benchmark',
        'Biological Depot': 'Physiological / Design',
        'Predictor Architecture': 'Group + Sex + Baseline physiological outcome',
        'Delta VO2max RMSE': '4.4805 ± 0.1335',
        'Delta VO2max R2': '0.6882 ± 0.0187',
        'Delta % Body Fat RMSE': '1.6668 ± 0.0381',
        'Delta % Body Fat R2': '0.6393 ± 0.0166',
        'Generalization Verdict': 'Authoritative primary benchmark'
    },
    {
        'Model ID': 'M1_nobaseline',
        'Biological Depot': 'Design Only',
        'Predictor Architecture': 'Group + Sex (excludes baseline outcome)',
        'Delta VO2max RMSE': '5.564 ± 0.078',
        'Delta VO2max R2': '0.519 ± 0.013',
        'Delta % Body Fat RMSE': '1.985 ± 0.025',
        'Delta % Body Fat R2': '0.489 ± 0.013',
        'Generalization Verdict': 'Confirms >50% variance from design factors'
    },
    {
        'Model ID': 'M2a_SKMGN',
        'Biological Depot': 'Gastrocnemius Muscle',
        'Predictor Architecture': 'M1 + SKMGN Expression (Top 2 PCs, fold-fitted)',
        'Delta VO2max RMSE': '6.903 ± 0.241',
        'Delta VO2max R2': '0.260 ± 0.052',
        'Delta % Body Fat RMSE': '1.972 ± 0.060',
        'Delta % Body Fat R2': '0.495 ± 0.031',
        'Generalization Verdict': 'Significant performance loss (Nadeau-Bengio p=0.0027)'
    },
    {
        'Model ID': 'M2b_SKMVL',
        'Biological Depot': 'Vastus Lateralis Muscle',
        'Predictor Architecture': 'M1 + SKMVL Expression (Top 2 PCs, fold-fitted)',
        'Delta VO2max RMSE': '6.125 ± 0.217',
        'Delta VO2max R2': '0.417 ± 0.041',
        'Delta % Body Fat RMSE': '2.103 ± 0.039',
        'Delta % Body Fat R2': '0.426 ± 0.021',
        'Generalization Verdict': 'Significant performance loss (Nadeau-Bengio p=0.0109)'
    },
    {
        'Model ID': 'M3a_WATSC',
        'Biological Depot': 'Subcutaneous White Fat',
        'Predictor Architecture': 'M1 + WATSC Expression (Top 2 PCs, fold-fitted)',
        'Delta VO2max RMSE': '6.629 ± 0.214',
        'Delta VO2max R2': '0.318 ± 0.045',
        'Delta % Body Fat RMSE': '2.123 ± 0.051',
        'Delta % Body Fat R2': '0.415 ± 0.028',
        'Generalization Verdict': 'Significant performance loss (Nadeau-Bengio p=0.0005)'
    },
    {
        'Model ID': 'M3b_BAT',
        'Biological Depot': 'Brown Adipose Tissue',
        'Predictor Architecture': 'M1 + BAT Expression (Top 2 PCs, fold-fitted)',
        'Delta VO2max RMSE': '7.980 ± 0.316',
        'Delta VO2max R2': '0.010 ± 0.077',
        'Delta % Body Fat RMSE': '2.744 ± 0.125',
        'Delta % Body Fat R2': '0.021 ± 0.089',
        'Generalization Verdict': 'Catastrophic predictive collapse (R2 ~ 0)'
    },
    {
        'Model ID': 'M4a_SKMGN_WATSC',
        'Biological Depot': 'Muscle + White Fat',
        'Predictor Architecture': 'M1 + SKMGN (2 PCs) + WATSC (2 PCs)',
        'Delta VO2max RMSE': '7.460 ± 0.332',
        'Delta VO2max R2': '0.135 ± 0.078',
        'Delta % Body Fat RMSE': '2.064 ± 0.086',
        'Delta % Body Fat R2': '0.446 ± 0.047',
        'Generalization Verdict': 'Overfitting; severe generalization decay'
    },
    {
        'Model ID': 'M4b_SKMVL_WATSC',
        'Biological Depot': 'Vastus + White Fat',
        'Predictor Architecture': 'M1 + SKMVL (2 PCs) + WATSC (2 PCs)',
        'Delta VO2max RMSE': '6.681 ± 0.281',
        'Delta VO2max R2': '0.306 ± 0.059',
        'Delta % Body Fat RMSE': '2.089 ± 0.059',
        'Delta % Body Fat R2': '0.433 ± 0.032',
        'Generalization Verdict': 'Overfitting; severe generalization decay'
    },
    {
        'Model ID': 'M4c_SKMGN_BAT',
        'Biological Depot': 'Muscle + Brown Fat',
        'Predictor Architecture': 'M1 + SKMGN (2 PCs) + BAT (2 PCs)',
        'Delta VO2max RMSE': '8.534 ± 0.519',
        'Delta VO2max R2': '-0.134 ± 0.137',
        'Delta % Body Fat RMSE': '2.355 ± 0.114',
        'Delta % Body Fat R2': '0.279 ± 0.070',
        'Generalization Verdict': 'Worse than null intercept-only model'
    },
    {
        'Model ID': 'M4d_SKMVL_BAT',
        'Biological Depot': 'Vastus + Brown Fat',
        'Predictor Architecture': 'M1 + SKMVL (2 PCs) + BAT (2 PCs)',
        'Delta VO2max RMSE': '7.965 ± 0.307',
        'Delta VO2max R2': '0.014 ± 0.075',
        'Delta % Body Fat RMSE': '2.747 ± 0.136',
        'Delta % Body Fat R2': '0.018 ± 0.097',
        'Generalization Verdict': 'Catastrophic predictive collapse'
    }
]
df5 = pd.DataFrame(t5_data)
df5.to_csv(f'{tables_dir}/table5_transcriptomic_model_performance.csv', index=False)
with open(f'{tables_dir}/table5_transcriptomic_model_performance.md', 'w', encoding='utf-8') as f:
    f.write(df_to_markdown(df5))

# Table 6: Paired Statistical Comparison Results
t6_data = [
    {
        'Comparison Target': 'Tuned Ridge (alpha=0.1) vs M1',
        'Statistical Test Formulation': 'Animal-level paired t-test on MSE',
        'Test Statistic': 't = -0.7464',
        'Degrees of Freedom': 29,
        'p-value': '0.4614',
        'Significance Threshold': 'alpha = 0.05',
        'Inferential Conclusion': 'Fail to reject H0; no statistically detectable error reduction'
    },
    {
        'Comparison Target': 'Tuned Ridge (alpha=0.1) vs M1',
        'Statistical Test Formulation': 'Animal-level paired t-test on MAE',
        'Test Statistic': 't = -0.5629',
        'Degrees of Freedom': 29,
        'p-value': '0.5778',
        'Significance Threshold': 'alpha = 0.05',
        'Inferential Conclusion': 'Fail to reject H0; no absolute error reduction'
    },
    {
        'Comparison Target': 'Tuned Ridge (alpha=0.1) vs M1',
        'Statistical Test Formulation': 'Wilcoxon Signed-Rank Test on MSE',
        'Test Statistic': 'W = 198.0',
        'Degrees of Freedom': 'N/A (N=30 pairs)',
        'p-value': '0.4901',
        'Significance Threshold': 'alpha = 0.05',
        'Inferential Conclusion': 'Fail to reject H0; non-parametric median difference null'
    },
    {
        'Comparison Target': 'Tuned Ridge (alpha=0.1) vs M1',
        'Statistical Test Formulation': 'Wilcoxon Signed-Rank Test on MAE',
        'Test Statistic': 'W = 205.0',
        'Degrees of Freedom': 'N/A (N=30 pairs)',
        'p-value': '0.5843',
        'Significance Threshold': 'alpha = 0.05',
        'Inferential Conclusion': 'Fail to reject H0; non-parametric absolute difference null'
    },
    {
        'Comparison Target': 'Tuned Ridge (alpha=0.1) vs M1',
        'Statistical Test Formulation': 'Nadeau-Bengio Corrected Resampled t-test',
        'Test Statistic': 't = -1.5752',
        'Degrees of Freedom': 19,
        'p-value': '0.1317',
        'Significance Threshold': 'alpha = 0.05',
        'Inferential Conclusion': 'Fail to reject H0; resampling correlation correction confirms null'
    },
    {
        'Comparison Target': 'FE5 Interaction Ridge (alpha=0.5) vs M1',
        'Statistical Test Formulation': 'Animal-level paired t-test on MSE (Delta %BF)',
        'Test Statistic': 't = -1.4380',
        'Degrees of Freedom': 29,
        'p-value': '0.1612',
        'Significance Threshold': 'alpha = 0.05',
        'Inferential Conclusion': 'Fail to reject H0; group x sex interaction lacks out-of-fold generalization'
    },
    {
        'Comparison Target': 'M2a SKMGN vs M1',
        'Statistical Test Formulation': 'Nadeau-Bengio Corrected Resampled t-test',
        'Test Statistic': 't = +3.07',
        'Degrees of Freedom': 99,
        'p-value': '0.0027',
        'Significance Threshold': 'alpha = 0.05',
        'Inferential Conclusion': 'Reject H0; gastrocnemius omics causes significant error increase'
    },
    {
        'Comparison Target': 'M3a WATSC vs M1',
        'Statistical Test Formulation': 'Nadeau-Bengio Corrected Resampled t-test',
        'Test Statistic': 't = +3.62',
        'Degrees of Freedom': 99,
        'p-value': '0.0005',
        'Significance Threshold': 'alpha = 0.05',
        'Inferential Conclusion': 'Reject H0; white fat omics causes significant error increase'
    }
]
df6 = pd.DataFrame(t6_data)
df6.to_csv(f'{tables_dir}/table6_paired_statistical_comparisons.csv', index=False)
with open(f'{tables_dir}/table6_paired_statistical_comparisons.md', 'w', encoding='utf-8') as f:
    f.write(df_to_markdown(df6))

# Table 7: Model Stability and Robustness Diagnostics
t7_data = [
    {
        'Diagnostic Dimension': 'Matrix Conditioning',
        'Analytical Evaluation': 'Singular Value Decomposition (SVD)',
        'Evaluated Model': 'M1 Design Matrix (dim 30x5)',
        'Observed Value / Metric': 'Delta VO2max kappa = 4.79; Delta %BF kappa = 4.57 (Rank = 5)',
        'Stability Benchmark / Threshold': 'kappa < 30 (Well-conditioned)',
        'Assessment Verdict': 'Excellent conditioning; zero collinearity risk'
    },
    {
        'Diagnostic Dimension': 'Multicollinearity',
        'Analytical Evaluation': 'Variance Inflation Factor (VIF)',
        'Evaluated Model': 'M1 Predictors (Group, Sex, Baseline)',
        'Observed Value / Metric': 'Group 4w = 1.34; Group 8w = 1.37; Sex Male = 1.08; Baseline = 2.45',
        'Stability Benchmark / Threshold': 'VIF < 5.0 (No problematic inflation)',
        'Assessment Verdict': 'All predictors independent; uninflated coefficient variances'
    },
    {
        'Diagnostic Dimension': 'Feature Selection Stability',
        'Analytical Evaluation': 'Pairwise Jaccard Index across 25 Folds',
        'Evaluated Model': 'ElasticNet on Gastrocnemius (13,774 genes)',
        'Observed Value / Metric': 'Mean Jaccard = 0.1772 ± 0.0815 (Median = 0.1618, Min = 0.0373, Max = 0.5981)',
        'Stability Benchmark / Threshold': 'Jaccard > 0.50 for robust biomarker panel',
        'Assessment Verdict': 'Severe instability; 0 genes selected in 100% of folds, 3 genes in >50%'
    },
    {
        'Diagnostic Dimension': 'Resampling Robustness',
        'Analytical Evaluation': 'Repeated CV vs LOOCV Concordance',
        'Evaluated Model': 'M1 Ridge alpha=1.0',
        'Observed Value / Metric': 'Delta VO2max R2 diff = 0.0139; Delta %BF R2 diff = 0.0362',
        'Stability Benchmark / Threshold': 'Delta R2 < 0.05 across splitting schemes',
        'Assessment Verdict': 'Complete resampling invariance confirmed'
    },
    {
        'Diagnostic Dimension': 'Sex Interaction Exploration',
        'Analytical Evaluation': 'OLS / HC3 Robust Standard Errors',
        'Evaluated Model': 'Group x Sex Full Factorial on Delta %BF',
        'Observed Value / Metric': 'gamma_8wxmale = -2.75 % pts (SE=1.20, p=0.0310, HC3 p=0.0298)',
        'Stability Benchmark / Threshold': 'Bonferroni alpha = 0.0071 (7 tests)',
        'Assessment Verdict': 'Exploratory only; non-significant after family-wise correction'
    }
]
df7 = pd.DataFrame(t7_data)
df7.to_csv(f'{tables_dir}/table7_stability_and_robustness.csv', index=False)
with open(f'{tables_dir}/table7_stability_and_robustness.md', 'w', encoding='utf-8') as f:
    f.write(df_to_markdown(df7))

print('All 7 tables generated in CSV and Markdown formats successfully.')
