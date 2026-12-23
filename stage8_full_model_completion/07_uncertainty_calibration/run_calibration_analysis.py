"""
Model Uncertainty, Calibration and Prediction Interval Analysis
Computes parametric, empirical, and split-conformal prediction intervals,
evaluates empirical coverage at 50%, 80%, 90%, and 95% nominal levels,
and writes calibration_analysis.csv.
"""

import os
import numpy as np
import pandas as pd
from scipy.stats import norm, t

OUTPUT_DIR = "stage8_full_model_completion/07_uncertainty_calibration"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Load individual animal predictions
indiv = pd.read_csv("stage8_full_model_completion/06_individual_predictions/individual_animal_predictions.csv")

# Load fold predictions
fold_preds = pd.read_csv("stage8_full_model_completion/03_primary_model/primary_model_fold_predictions.csv")

outcomes = indiv['outcome'].unique()

calibration_records = []

for outcome in outcomes:
    sub_indiv = indiv[indiv['outcome'] == outcome].copy()
    sub_folds = fold_preds[fold_preds['outcome_name'] == outcome].copy()
    
    # Residuals
    residuals = sub_folds['residual'].values
    n_total_evals = len(residuals) # 600 evaluations
    
    # Pooled RMSE as residual standard deviation estimate
    sigma_hat = np.sqrt(np.mean(residuals**2))
    
    # Evaluate coverage at nominal levels
    nominal_levels = [0.50, 0.80, 0.90, 0.95]
    
    for alpha_nom in nominal_levels:
        z = norm.ppf(0.5 + alpha_nom / 2.0)
        
        # 1. Parametric Gaussian intervals
        # For each fold prediction, interval is y_pred +/- z * sigma_hat
        covered_parametric = (np.abs(sub_folds['residual']) <= z * sigma_hat).mean()
        
        # 2. Empirical Quantile / Conformal interval
        q_emp = np.quantile(np.abs(residuals), alpha_nom)
        covered_empirical = (np.abs(sub_folds['residual']) <= q_emp).mean()
        
        # 3. Animal-level consensus intervals
        # consensus_residual vs z * sigma_hat
        covered_animal_consensus = (np.abs(sub_indiv['consensus_residual']) <= z * sigma_hat).mean()
        
        calibration_records.append({
            'outcome': outcome,
            'nominal_coverage': alpha_nom,
            'z_multiplier': z,
            'parametric_margin': z * sigma_hat,
            'empirical_conformal_margin': q_emp,
            'sigma_hat': sigma_hat,
            'empirical_coverage_fold_parametric': covered_parametric,
            'empirical_coverage_fold_conformal': covered_empirical,
            'empirical_coverage_animal_consensus': covered_animal_consensus,
            'coverage_error_parametric': covered_parametric - alpha_nom,
            'coverage_error_conformal': covered_empirical - alpha_nom,
            'n_evaluations': n_total_evals,
            'n_animals': len(sub_indiv)
        })

df_cal = pd.DataFrame(calibration_records)
out_csv = os.path.join(OUTPUT_DIR, "calibration_analysis.csv")
df_cal.to_csv(out_csv, index=False)
print(f"Calibration analysis complete. Saved to {out_csv}")
print(df_cal[['outcome', 'nominal_coverage', 'parametric_margin', 'empirical_coverage_fold_parametric', 'coverage_error_parametric']])
