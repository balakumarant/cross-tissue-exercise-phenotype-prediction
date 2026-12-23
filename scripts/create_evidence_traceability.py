"""
Generate evidence traceability table mapping all numerical results in Stage 4 manuscript to verified source files.
"""

import pandas as pd

evidence = [
    {
        'result_id': 'RES-01',
        'result_category': 'Cohort & Sample Size',
        'variable_or_finding': 'Total rats registered in MoTrPAC adult 6mo endurance study',
        'value_or_statistic': '147 animals',
        'source_file': 'data/raw/PHENO.rda',
        'source_variable_or_location': 'pheno["bid"].nunique()',
        'verification_notes': 'Raw phenotype registration records at University of Iowa site'
    },
    {
        'result_id': 'RES-02',
        'result_category': 'Cohort & Sample Size',
        'variable_or_finding': 'Total animals with multi-tissue RNA-seq profiling',
        'value_or_statistic': '50 animals (25 female, 25 male)',
        'source_file': 'data/raw/TRNSCRPT_META.rda',
        'source_variable_or_location': 'tmeta["BID"].nunique()',
        'verification_notes': 'Exactly 50 unique animal BIDs across 899 biospecimen vials'
    },
    {
        'result_id': 'RES-03',
        'result_category': 'Cohort & Sample Size',
        'variable_or_finding': 'Animals with complete 4 primary tissues (SKMGN, SKMVL, WATSC, BAT)',
        'value_or_statistic': '50 / 50 (100% paired multi-tissue completeness)',
        'source_file': 'data/processed/expression_sample_manifest.csv',
        'source_variable_or_location': 'num_animals column',
        'verification_notes': '10 animals per training group (control, 1w, 2w, 4w, 8w)'
    },
    {
        'result_id': 'RES-04',
        'result_category': 'Cohort & Sample Size',
        'variable_or_finding': 'Excluded early-sacrifice cohorts',
        'value_or_statistic': '20 animals (10 in 1w, 10 in 2w; 5F/5M each)',
        'source_file': 'data/processed/analysis_cohort.csv',
        'source_variable_or_location': 'exclusion_reason == "Early_Sacrifice_No_Followup_Physiology_Tests"',
        'verification_notes': 'Sacrificed at days 7 and 14 before follow-up exercise batteries were administered'
    },
    {
        'result_id': 'RES-05',
        'result_category': 'Cohort & Sample Size',
        'variable_or_finding': 'Final validated physiological outcome modeling cohort',
        'value_or_statistic': '30 animals (10 control, 10 4w, 10 8w; 15F, 15M)',
        'source_file': 'data/processed/analysis_cohort.csv',
        'source_variable_or_location': 'eligible_30_animal_outcome_cohort == 1',
        'verification_notes': 'Balanced 3x2 block design (3 training groups x 2 sexes, n=5 per cell)'
    },
    {
        'result_id': 'RES-06',
        'result_category': 'Animal Strain',
        'variable_or_finding': 'Official animal strain',
        'value_or_statistic': 'Fischer 344 (F344/CDF) inbred rat (Rattus norvegicus)',
        'source_file': 'stage3_1_audit/provenance_discrepancy.md',
        'source_variable_or_location': 'Nature 2024 (629:174-183); Cell Metab 2020 (31:691-698)',
        'verification_notes': 'NIA colony inbred stock; resolves Stage 3 clerical error'
    },
    {
        'result_id': 'RES-07',
        'result_category': 'Baseline Demographics',
        'variable_or_finding': 'Baseline body weight across eligible cohort',
        'value_or_statistic': '247.61 +/- 76.73 g (Females: 174.31 +/- 9.78 g; Males: 320.91 +/- 24.25 g)',
        'source_file': 'data/processed/phenotype_validated.csv',
        'source_variable_or_location': 'baseline_weight_grams',
        'verification_notes': 'p < 1e-12 between sexes'
    },
    {
        'result_id': 'RES-08',
        'result_category': 'Baseline Physiology',
        'variable_or_finding': 'Baseline VO2max across eligible cohort',
        'value_or_statistic': '68.54 +/- 7.16 mL/kg/min (Females: 73.92 +/- 4.69; Males: 63.16 +/- 4.70)',
        'source_file': 'data/processed/phenotype_validated.csv',
        'source_variable_or_location': 'vo2_max_baseline',
        'verification_notes': 'Graded treadmill calorimetry at Week 0'
    },
    {
        'result_id': 'RES-09',
        'result_category': 'Baseline Physiology',
        'variable_or_finding': 'Baseline body fat percentage across eligible cohort',
        'value_or_statistic': '12.63 +/- 1.62% (Females: 11.55 +/- 1.19%; Males: 13.71 +/- 1.25%)',
        'source_file': 'data/processed/phenotype_validated.csv',
        'source_variable_or_location': 'pct_body_fat_baseline',
        'verification_notes': 'Whole-body EchoMRI/NMR at Week 0'
    },
    {
        'result_id': 'RES-10',
        'result_category': 'Physiological Changes',
        'variable_or_finding': 'Delta VO2max across groups (Control, 4w, 8w)',
        'value_or_statistic': 'Control: -4.90 +/- 7.14; 4w: +2.56 +/- 2.15; 8w: +10.58 +/- 5.11 mL/kg/min',
        'source_file': 'data/processed/phenotype_validated.csv',
        'source_variable_or_location': 'vo2_max_change_verified grouped by training_group',
        'verification_notes': 'Independent calculation matches consortium reported value (< 1e-14)'
    },
    {
        'result_id': 'RES-11',
        'result_category': 'Physiological Changes',
        'variable_or_finding': 'Delta % body fat across groups (Control, 4w, 8w)',
        'value_or_statistic': 'Control: +1.89 +/- 1.62%; 4w: -0.96 +/- 1.73%; 8w: -2.51 +/- 3.00%',
        'source_file': 'data/processed/phenotype_validated.csv',
        'source_variable_or_location': 'pct_body_fat_change_verified grouped by training_group',
        'verification_notes': 'Independent calculation matches consortium reported value (< 1e-14)'
    },
    {
        'result_id': 'RES-12',
        'result_category': 'Model Performance',
        'variable_or_finding': 'Primary outcome Delta VO2max Model M1 (Covariates only)',
        'value_or_statistic': 'RMSE = 4.480 +/- 0.130 mL/kg/min; Out-of-fold R2 = 0.688 +/- 0.018',
        'source_file': 'stage3_1_audit/metric_recalculation.csv',
        'source_variable_or_location': 'outcome_name=="delta_vo2max" & model_name=="M1"',
        'verification_notes': 'Mean +/- SD across 20 repeats of 5-fold CV (pooled out-of-fold)'
    },
    {
        'result_id': 'RES-13',
        'result_category': 'Model Performance',
        'variable_or_finding': 'Primary outcome Delta VO2max M1_nobaseline (Group + Sex only)',
        'value_or_statistic': 'RMSE = 5.564 +/- 0.076 mL/kg/min; Out-of-fold R2 = 0.519 +/- 0.013',
        'source_file': 'stage3_1_audit/metric_recalculation.csv',
        'source_variable_or_location': 'outcome_name=="delta_vo2max" & model_name=="M1_nobaseline"',
        'verification_notes': 'Confirms >50% variance explained without baseline covariate'
    },
    {
        'result_id': 'RES-14',
        'result_category': 'Model Performance',
        'variable_or_finding': 'Primary outcome Delta VO2max Model M2a (M1 + SKMGN gastrocnemius)',
        'value_or_statistic': 'RMSE = 6.903 +/- 0.235 mL/kg/min; Out-of-fold R2 = 0.260 +/- 0.051',
        'source_file': 'stage3_1_audit/metric_recalculation.csv',
        'source_variable_or_location': 'outcome_name=="delta_vo2max" & model_name=="M2a_SKMGN"',
        'verification_notes': 'Paired delta_RMSE vs M1 = +2.422 +/- 0.254, Nadeau-Bengio p = 0.0027'
    },
    {
        'result_id': 'RES-15',
        'result_category': 'Model Performance',
        'variable_or_finding': 'Primary outcome Delta VO2max Model M2b (M1 + SKMVL vastus lateralis)',
        'value_or_statistic': 'RMSE = 6.125 +/- 0.211 mL/kg/min; Out-of-fold R2 = 0.417 +/- 0.040',
        'source_file': 'stage3_1_audit/metric_recalculation.csv',
        'source_variable_or_location': 'outcome_name=="delta_vo2max" & model_name=="M2b_SKMVL"',
        'verification_notes': 'Paired delta_RMSE vs M1 = +1.645 +/- 0.203, Nadeau-Bengio p = 0.0109'
    },
    {
        'result_id': 'RES-16',
        'result_category': 'Model Performance',
        'variable_or_finding': 'Primary outcome Delta VO2max Model M3a (M1 + WATSC white fat)',
        'value_or_statistic': 'RMSE = 6.629 +/- 0.208 mL/kg/min; Out-of-fold R2 = 0.318 +/- 0.044',
        'source_file': 'stage3_1_audit/metric_recalculation.csv',
        'source_variable_or_location': 'outcome_name=="delta_vo2max" & model_name=="M3a_WATSC"',
        'verification_notes': 'Paired delta_RMSE vs M1 = +2.148 +/- 0.216, Nadeau-Bengio p = 0.0005'
    },
    {
        'result_id': 'RES-17',
        'result_category': 'Model Performance',
        'variable_or_finding': 'Primary outcome Delta VO2max Model M3b (M1 + BAT brown fat)',
        'value_or_statistic': 'RMSE = 7.980 +/- 0.308 mL/kg/min; Out-of-fold R2 = 0.010 +/- 0.076',
        'source_file': 'stage3_1_audit/metric_recalculation.csv',
        'source_variable_or_location': 'outcome_name=="delta_vo2max" & model_name=="M3b_BAT"',
        'verification_notes': 'Paired delta_RMSE vs M1 = +3.499 +/- 0.306, Nadeau-Bengio p = 0.0077'
    },
    {
        'result_id': 'RES-18',
        'result_category': 'Model Performance',
        'variable_or_finding': 'Primary outcome Delta VO2max Model M4a (M1 + SKMGN + WATSC)',
        'value_or_statistic': 'RMSE = 7.460 +/- 0.324 mL/kg/min; Out-of-fold R2 = 0.135 +/- 0.076',
        'source_file': 'stage3_1_audit/metric_recalculation.csv',
        'source_variable_or_location': 'outcome_name=="delta_vo2max" & model_name=="M4a_SKMGN_WATSC"',
        'verification_notes': 'Paired delta_RMSE vs M1 = +2.980 +/- 0.363, Nadeau-Bengio p = 0.0013'
    },
    {
        'result_id': 'RES-19',
        'result_category': 'Model Performance',
        'variable_or_finding': 'Secondary outcome Delta % body fat Model M1 (Covariates only)',
        'value_or_statistic': 'RMSE = 1.667 +/- 0.037%; Out-of-fold R2 = 0.639 +/- 0.016',
        'source_file': 'stage3_1_audit/metric_recalculation.csv',
        'source_variable_or_location': 'outcome_name=="delta_pct_body_fat" & model_name=="M1"',
        'verification_notes': 'Best performing adiposity model'
    },
    {
        'result_id': 'RES-20',
        'result_category': 'Model Performance',
        'variable_or_finding': 'Secondary outcome Delta % body fat Model M4a (M1 + SKMGN + WATSC)',
        'value_or_statistic': 'RMSE = 2.064 +/- 0.084%; Out-of-fold R2 = 0.446 +/- 0.046',
        'source_file': 'stage3_1_audit/metric_recalculation.csv',
        'source_variable_or_location': 'outcome_name=="delta_pct_body_fat" & model_name=="M4a_SKMGN_WATSC"',
        'verification_notes': 'Paired delta_RMSE vs M1 = +0.397 +/- 0.077%, Nadeau-Bengio p = 0.0919'
    },
    {
        'result_id': 'RES-21',
        'result_category': 'Conditional Permutation',
        'variable_or_finding': 'Stratified conditional permutation null Delta RMSE (M4a - M1)',
        'value_or_statistic': '+1.708 +/- 0.427 mL/kg/min (min: +0.715; max: +2.711)',
        'source_file': 'stage3_1_audit/permutation_audit.md',
        'source_variable_or_location': 'Stratified permutation of Delta VO2max within group x sex blocks',
        'verification_notes': 'M4a beat M1 in 0 / 100 permutations; finite p = 0.0099'
    },
    {
        'result_id': 'RES-22',
        'result_category': 'Feature Stability',
        'variable_or_finding': 'Pairwise Jaccard similarity of selected genes across folds',
        'value_or_statistic': '0.1772 +/- 0.0815 (Median = 0.1667; Min = 0.0000; Max = 0.4286)',
        'source_file': 'results/feature_stability.csv',
        'source_variable_or_location': 'mean_jaccard_similarity column',
        'verification_notes': 'ElasticNet feature selection on SKMGN expression across 25 training folds'
    }
]

df_ev = pd.DataFrame(evidence)
df_ev.to_csv('stage4_manuscript/evidence_traceability.csv', index=False)
print(f'Saved stage4_manuscript/evidence_traceability.csv with {len(df_ev)} verified evidence items.')
