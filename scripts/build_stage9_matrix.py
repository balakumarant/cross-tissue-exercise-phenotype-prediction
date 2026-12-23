import pandas as pd
import openpyxl

rows = [
    {
        'item_id': 'STM-001',
        'category': 'Cohort Provenance',
        'variable_or_metric': 'Consortium Registered Animal Count',
        'canonical_value': '147 animals',
        'source_file': 'data/raw/PHENO.rda / data/processed/analysis_cohort.csv',
        'exact_location': 'pheno["bid"].nunique()',
        'verification_level': 'Stage 8.1 Certified',
        'notes': 'MoTrPAC adult 6mo endurance study registered at UIowa site'
    },
    {
        'item_id': 'STM-002',
        'category': 'Cohort Provenance',
        'variable_or_metric': 'RNA-Sequenced Animal Count',
        'canonical_value': '50 animals (25 female, 25 male)',
        'source_file': 'data/raw/TRNSCRPT_META.rda / stage8_full_model_completion/01_data_audit/cohort_audit_summary.json',
        'exact_location': 'tmeta["BID"].nunique()',
        'verification_level': 'Stage 8.1 Certified',
        'notes': '5 training groups: Sedentary Control, 1w, 2w, 4w, 8w (10 animals per group, 5F/5M)'
    },
    {
        'item_id': 'STM-003',
        'category': 'Cohort Provenance',
        'variable_or_metric': 'Excluded Early-Sacrifice Animals',
        'canonical_value': '20 animals (10 in 1w, 10 in 2w; 5F/5M each)',
        'source_file': 'data/processed/analysis_cohort.csv',
        'exact_location': 'exclusion_reason == "Early_Sacrifice_No_Followup_Physiology_Tests"',
        'verification_level': 'Stage 8.1 Certified',
        'notes': 'Sacrificed at d7 and d14 before post-training physiological batteries administered'
    },
    {
        'item_id': 'STM-004',
        'category': 'Cohort Provenance',
        'variable_or_metric': 'Final Outcome-Complete Modeling Cohort',
        'canonical_value': '30 animals (10 Control, 10 4-week, 10 8-week; 15F/15M)',
        'source_file': 'data/processed/analysis_cohort.csv / stage8_full_model_completion/01_data_audit/cohort_audit_summary.json',
        'exact_location': 'eligible_30_animal_outcome_cohort == 1',
        'verification_level': 'Stage 8.1 Certified',
        'notes': 'Balanced 3x2 factorial design (3 groups x 2 sexes, n=5 per cell)'
    },
    {
        'item_id': 'STM-005',
        'category': 'Cohort Provenance',
        'variable_or_metric': 'Animal Strain & Taxonomy',
        'canonical_value': 'Fischer 344 (F344/CDF) inbred rat (Rattus norvegicus)',
        'source_file': 'stage3_1_audit/provenance_discrepancy.md / Nature 2024 (629:174-183)',
        'exact_location': 'Section 2.1 & Nature 2024 citation',
        'verification_level': 'Stage 8.1 Certified',
        'notes': 'Resolves clerical error in Stage 3 (Sprague-Dawley). Inbred NIA colony stock.'
    },
    {
        'item_id': 'STM-006',
        'category': 'Tissue Depots',
        'variable_or_metric': 'Tissue Specimen Profiles per Animal',
        'canonical_value': '4 paired tissues: SKMGN, SKMVL, WATSC, BAT (120 RNA-seq profiles total)',
        'source_file': 'data/processed/expression_sample_manifest.csv',
        'exact_location': 'num_tissues_complete == 4',
        'verification_level': 'Stage 8.1 Certified',
        'notes': 'Gastrocnemius, Vastus lateralis, Subcutaneous white adipose, Brown adipose'
    },
    {
        'item_id': 'STM-007',
        'category': 'Baseline Phenotypes',
        'variable_or_metric': 'Baseline Body Weight',
        'canonical_value': '247.61 ± 76.73 g (Females: 174.31 ± 9.78 g, Males: 320.91 ± 24.25 g)',
        'source_file': 'data/processed/phenotype_validated.csv',
        'exact_location': 'baseline_weight_grams',
        'verification_level': 'Stage 8.1 Certified',
        'notes': 'Sex dimorphism significant (p < 1e-12)'
    },
    {
        'item_id': 'STM-008',
        'category': 'Baseline Phenotypes',
        'variable_or_metric': 'Baseline VO2max',
        'canonical_value': '68.54 ± 7.16 mL/kg/min (Females: 73.92 ± 4.69, Males: 63.16 ± 4.70)',
        'source_file': 'data/processed/phenotype_validated.csv',
        'exact_location': 'vo2_max_baseline',
        'verification_level': 'Stage 8.1 Certified',
        'notes': 'Graded treadmill indirect calorimetry at Week 0'
    },
    {
        'item_id': 'STM-009',
        'category': 'Baseline Phenotypes',
        'variable_or_metric': 'Baseline Body Fat Percentage',
        'canonical_value': '12.63 ± 1.62% (Females: 11.55 ± 1.19%, Males: 13.71 ± 1.25%)',
        'source_file': 'data/processed/phenotype_validated.csv',
        'exact_location': 'pct_body_fat_baseline',
        'verification_level': 'Stage 8.1 Certified',
        'notes': 'Whole-body EchoMRI/NMR at Week 0'
    },
    {
        'item_id': 'STM-010',
        'category': 'Physiological Adaptation',
        'variable_or_metric': 'Delta VO2max across Training Groups',
        'canonical_value': 'Control: -4.90 ± 7.14; 4w: +2.56 ± 2.15; 8w: +10.58 ± 5.11 mL/kg/min',
        'source_file': 'data/processed/phenotype_validated.csv',
        'exact_location': 'vo2_max_change_verified grouped by training_group',
        'verification_level': 'Stage 8.1 Certified',
        'notes': 'Overall cohort change: +2.75 ± 8.17 mL/kg/min'
    },
    {
        'item_id': 'STM-011',
        'category': 'Physiological Adaptation',
        'variable_or_metric': 'Delta % Body Fat across Training Groups',
        'canonical_value': 'Control: +1.89 ± 1.62%; 4w: -0.96 ± 1.73%; 8w: -2.51 ± 3.00% pts',
        'source_file': 'data/processed/phenotype_validated.csv',
        'exact_location': 'pct_body_fat_change_verified grouped by training_group',
        'verification_level': 'Stage 8.1 Certified',
        'notes': 'Overall cohort change: -0.53 ± 2.82 percentage points'
    },
    {
        'item_id': 'STM-012',
        'category': 'Primary Benchmark M1',
        'variable_or_metric': 'Delta VO2max M1 Repeat-Mean RMSE and R2',
        'canonical_value': 'RMSE = 4.4805 ± 0.1335 mL/kg/min; R2 = 0.6882 ± 0.0187; Pearson r = 0.8396 ± 0.0097',
        'source_file': 'stage8_full_model_completion/03_primary_model/primary_model_metrics.json',
        'exact_location': 'metrics["delta_vo2max"]["repeat_mean"]',
        'verification_level': 'Stage 8.1 Model Lock Certified',
        'notes': '20 repeats of 5-fold CV (100 outer test folds), Ridge alpha=1.0'
    },
    {
        'item_id': 'STM-013',
        'category': 'Primary Benchmark M1',
        'variable_or_metric': 'Delta VO2max M1 Pooled Consensus RMSE and R2',
        'canonical_value': 'Pooled RMSE = 4.4565 mL/kg/min; Pooled R2 = 0.6918; Pooled Pearson r = 0.8423',
        'source_file': 'stage8_full_model_completion/03_primary_model/primary_model_metrics.json',
        'exact_location': 'metrics["delta_vo2max"]["pooled"]',
        'verification_level': 'Stage 8.1 Model Lock Certified',
        'notes': 'Averaged consensus predictions per animal across 20 repeats'
    },
    {
        'item_id': 'STM-014',
        'category': 'Primary Benchmark M1',
        'variable_or_metric': 'Delta % Body Fat M1 Repeat-Mean RMSE and R2',
        'canonical_value': 'RMSE = 1.6668 ± 0.0381% pts; R2 = 0.6393 ± 0.0166; Pearson r = 0.8033 ± 0.0093',
        'source_file': 'stage8_full_model_completion/03_primary_model/primary_model_metrics.json',
        'exact_location': 'metrics["delta_pct_body_fat"]["repeat_mean"]',
        'verification_level': 'Stage 8.1 Model Lock Certified',
        'notes': '20 repeats of 5-fold CV (100 outer test folds), Ridge alpha=1.0'
    },
    {
        'item_id': 'STM-015',
        'category': 'Primary Benchmark M1',
        'variable_or_metric': 'Delta % Body Fat M1 Pooled Consensus RMSE and R2',
        'canonical_value': 'Pooled RMSE = 1.6588% pts; Pooled R2 = 0.6429; Pooled Pearson r = 0.8059',
        'source_file': 'stage8_full_model_completion/03_primary_model/primary_model_metrics.json',
        'exact_location': 'metrics["delta_pct_body_fat"]["pooled"]',
        'verification_level': 'Stage 8.1 Model Lock Certified',
        'notes': 'Averaged consensus predictions per animal across 20 repeats'
    },
    {
        'item_id': 'STM-016',
        'category': 'Sensitivity Models',
        'variable_or_metric': 'Delta VO2max Tuned Ridge (alpha=0.1) Performance',
        'canonical_value': 'RMSE = 4.3450 ± 0.1055 mL/kg/min; R2 = 0.7069 ± 0.0142',
        'source_file': 'stage8_full_model_completion/08_statistical_validation/paired_statistical_tests.json',
        'exact_location': 'sensitivity_metrics["delta_vo2max"]["tuned_ridge"]',
        'verification_level': 'Stage 8.1 Model Lock Certified',
        'notes': 'Designated sensitivity analysis; not a primary advancement'
    },
    {
        'item_id': 'STM-017',
        'category': 'Sensitivity Models',
        'variable_or_metric': 'Delta % Body Fat Tuned Ridge (alpha=0.5) Performance',
        'canonical_value': 'RMSE = 1.5647 ± 0.0389% pts; R2 = 0.6821 ± 0.0158',
        'source_file': 'stage8_1_final_independent_audit/final_model_lock.md',
        'exact_location': 'Table 2, Row 4',
        'verification_level': 'Stage 8.1 Model Lock Certified',
        'notes': 'Designated sensitivity analysis; not a primary advancement'
    },
    {
        'item_id': 'STM-018',
        'category': 'Sensitivity Models',
        'variable_or_metric': 'Ordinary Least Squares (alpha=0) Performance',
        'canonical_value': 'Delta VO2max: RMSE = 4.3466 ± 0.1058, R2 = 0.7067; Delta %BF: RMSE = 1.5719, R2 = 0.6791',
        'source_file': 'stage8_1_final_independent_audit/final_model_lock.md',
        'exact_location': 'Table 2, Rows 2 & 5',
        'verification_level': 'Stage 8.1 Model Lock Certified',
        'notes': 'Confirms model stability and well-conditioning in unpenalized OLS'
    },
    {
        'item_id': 'STM-019',
        'category': 'Sensitivity Models',
        'variable_or_metric': 'Leave-One-Out CV (LOOCV) Performance',
        'canonical_value': 'Delta VO2max: RMSE = 4.3814, R2 = 0.7021; Delta %BF: RMSE = 1.5814, R2 = 0.6755',
        'source_file': 'stage8_1_final_independent_audit/final_model_lock.md',
        'exact_location': 'Table 2, Rows 3 & 6',
        'verification_level': 'Stage 8.1 Model Lock Certified',
        'notes': 'Confirms resampling invariance: Delta R2 < 0.036 vs 20x5 CV'
    },
    {
        'item_id': 'STM-020',
        'category': 'Paired Tests',
        'variable_or_metric': 'Tuned Ridge vs M1 Animal-level Paired t-test (MSE)',
        'canonical_value': 't = -0.7464, p = 0.4614 (df = 29)',
        'source_file': 'stage8_1_final_independent_audit/statistical_discrepancy_resolution.md',
        'exact_location': 'Section 1.1 & Table 1',
        'verification_level': 'Stage 8.1 Certified Canonical',
        'notes': 'Reconciled from Stage 7.2 (p=0.5989). Non-significant error difference.'
    },
    {
        'item_id': 'STM-021',
        'category': 'Paired Tests',
        'variable_or_metric': 'Tuned Ridge vs M1 Animal-level Paired t-test (MAE)',
        'canonical_value': 't = -0.5629, p = 0.5778 (df = 29)',
        'source_file': 'stage8_1_final_independent_audit/statistical_discrepancy_resolution.md',
        'exact_location': 'Section 1.1 & Table 1',
        'verification_level': 'Stage 8.1 Certified Canonical',
        'notes': 'Reconciled from Stage 8 (p=0.7970). Non-significant absolute error difference.'
    },
    {
        'item_id': 'STM-022',
        'category': 'Paired Tests',
        'variable_or_metric': 'Tuned Ridge vs M1 Wilcoxon Signed-Rank Test',
        'canonical_value': 'MSE: W = 198.0, p = 0.4901; MAE: W = 205.0, p = 0.5843',
        'source_file': 'stage8_1_final_independent_audit/statistical_discrepancy_resolution.md',
        'exact_location': 'Section 1.1 & Table 1',
        'verification_level': 'Stage 8.1 Certified Canonical',
        'notes': 'Non-parametric confirmation of non-significance'
    },
    {
        'item_id': 'STM-023',
        'category': 'Paired Tests',
        'variable_or_metric': 'Tuned Ridge vs M1 Nadeau-Bengio Corrected Resampled t-test',
        'canonical_value': 't = -1.575, p = 0.1317 (df = 19)',
        'source_file': 'stage8_1_final_independent_audit/statistical_discrepancy_resolution.md',
        'exact_location': 'Section 1.1 & Table 1',
        'verification_level': 'Stage 8.1 Certified Canonical',
        'notes': 'Reconciled from Stage 7.2 resampled repeat variance (p=0.0481). Non-significant.'
    },
    {
        'item_id': 'STM-024',
        'category': 'Transcriptomic Models',
        'variable_or_metric': 'Single-Tissue Muscle Models (M2a SKMGN, M2b SKMVL)',
        'canonical_value': 'M2a: RMSE = 6.903, R2 = 0.260; M2b: RMSE = 6.125, R2 = 0.417',
        'source_file': 'stage8_full_model_completion/04_transcriptomic_models/transcriptomic_benchmark_summary.json',
        'exact_location': 'models["M2a_SKMGN"], models["M2b_SKMVL"]',
        'verification_level': 'Stage 8.1 Certified',
        'notes': 'Severe performance degradation vs M1 (R2 = 0.688)'
    },
    {
        'item_id': 'STM-025',
        'category': 'Transcriptomic Models',
        'variable_or_metric': 'Single-Tissue Adipose Models (M3a WATSC, M3b BAT)',
        'canonical_value': 'M3a: RMSE = 6.629, R2 = 0.318; M3b: RMSE = 7.980, R2 = 0.010',
        'source_file': 'stage8_full_model_completion/04_transcriptomic_models/transcriptomic_benchmark_summary.json',
        'exact_location': 'models["M3a_WATSC"], models["M3b_BAT"]',
        'verification_level': 'Stage 8.1 Certified',
        'notes': 'Brown adipose exhibits catastrophic predictive collapse (R2 ~ 0)'
    },
    {
        'item_id': 'STM-026',
        'category': 'Transcriptomic Models',
        'variable_or_metric': 'Multi-Tissue Paired Models (M4a-M4d)',
        'canonical_value': 'M4a: R2 = 0.135; M4b: R2 = 0.306; M4c: R2 = -0.134; M4d: R2 = 0.014',
        'source_file': 'stage8_full_model_completion/04_transcriptomic_models/transcriptomic_benchmark_summary.json',
        'exact_location': 'models["M4a_SKMGN_WATSC"] through ["M4d_SKMVL_BAT"]',
        'verification_level': 'Stage 8.1 Certified',
        'notes': 'Adding more tissue dimensions exacerbates estimation variance'
    },
    {
        'item_id': 'STM-027',
        'category': 'Transcriptomic Conclusion',
        'variable_or_metric': 'Mandatory Transcriptomic Statement',
        'canonical_value': 'The tested terminal post-training transcriptomic feature representations did not demonstrate incremental out-of-fold predictive value beyond the physiological benchmark in this N=30 cohort.',
        'source_file': 'stage8_1_final_independent_audit/transcriptomic_claim_validation.md',
        'exact_location': 'Executive Statement & Lock Specification',
        'verification_level': 'Stage 8.1 Mandatory Standard Phrasing',
        'notes': 'Must appear unaltered in Abstract, Results, and Discussion'
    },
    {
        'item_id': 'STM-028',
        'category': 'Feature Stability',
        'variable_or_metric': 'ElasticNet Feature Selection Stability',
        'canonical_value': 'Mean Jaccard similarity: 0.1772 ± 0.0815 (Median = 0.1618, Min = 0.0373, Max = 0.5981)',
        'source_file': 'stage6_submission_package/tables/table7_feature_selection_stability.csv',
        'exact_location': 'table7_feature_selection_stability.csv',
        'verification_level': 'Stage 8.1 Certified',
        'notes': 'Evaluated across 25 folds (SKMGN, 13,774 genes, alpha=0.5, l1_ratio=0.7). 0 genes selected in 100% of folds, 3 in >50%.'
    },
    {
        'item_id': 'STM-029',
        'category': 'Sex Interaction',
        'variable_or_metric': 'Exploratory 8-Week x Male Interaction on Delta % Body Fat',
        'canonical_value': 'gamma = -2.75 percentage points (SE = 1.20, 95% CI [-5.23, -0.27], p = 0.0310, HC3 p = 0.0298)',
        'source_file': 'stage7_3_final_manuscript_harmonisation/statistical_reporting_decisions.md',
        'exact_location': 'Section 3.1 & Stage 7.2 validation',
        'verification_level': 'Stage 8.1 Exploratory Certified',
        'notes': 'Non-significant after Bonferroni correction (alpha = 0.0071). Out-of-fold paired gain non-significant (p = 0.1612).'
    },
    {
        'item_id': 'STM-030',
        'category': 'Conditioning Diagnostics',
        'variable_or_metric': 'Design Matrix Rank & Condition Number',
        'canonical_value': 'Full rank 5 (dim 30x5). Condition number kappa: Delta VO2max = 4.79; Delta % Body Fat = 4.57',
        'source_file': 'stage8_1_final_independent_audit/design_matrix_conditioning_audit.md',
        'exact_location': 'Table 1 & Section 3',
        'verification_level': 'Stage 8.1 Certified',
        'notes': 'Well below collinearity threshold (kappa < 30). VIFs < 2.50 across all covariates.'
    },
    {
        'item_id': 'STM-031',
        'category': 'Prediction Bands',
        'variable_or_metric': 'Exploratory Descriptive Error Margins',
        'canonical_value': 'Delta VO2max: ± 8.79 mL/kg/min; Delta % Body Fat: ± 3.27 percentage points',
        'source_file': 'stage8_1_final_independent_audit/prediction_interval_independent_audit.md',
        'exact_location': 'Table 1 & Resolution Protocol',
        'verification_level': 'Stage 8.1 Certified Descriptive Only',
        'notes': 'Reclassified as empirical descriptive error margins. Finite-sample conformal guarantees rejected.'
    },
    {
        'item_id': 'STM-032',
        'category': 'External Validation',
        'variable_or_metric': 'External Repository Accession Audit',
        'canonical_value': 'No suitable independent validation dataset was identified in the repositories and accessions examined.',
        'source_file': 'stage8_1_final_independent_audit/external_validation_claim_audit.md',
        'exact_location': 'Table 1 & Section 4',
        'verification_level': 'Stage 8.1 Mandatory Standard Phrasing',
        'notes': 'Audited 6 GEO accessions: GSE161749, GSE161750, GSE208032, GSE224310, GSE72462, GSE95674. None met design matching.'
    }
]

df = pd.DataFrame(rows)
df.to_csv('stage9_scientific_manuscript/01_source_traceability_matrix.csv', index=False, encoding='utf-8')
df.to_excel('stage9_scientific_manuscript/01_source_traceability_matrix.xlsx', index=False)
print('Successfully generated 01_source_traceability_matrix.csv and .xlsx with', len(df), 'certified rows.')
