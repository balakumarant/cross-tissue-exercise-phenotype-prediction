| Target Outcome | Sensitivity Model Variant | Technical Parameterization | Repeat-Mean RMSE (SD) | Repeat-Mean R2 (SD) | Paired Difference vs M1 (p-value) | Scientific Role & Status |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Delta VO2max | Tuned Ridge (alpha=0.1) | Ridge alpha=0.1, unstandardized dummies, standardized baseline | 4.3450 ± 0.1055 | 0.7069 ± 0.0142 | Paired MSE p = 0.4614; Paired MAE p = 0.5778 | Secondary Sensitivity Analysis (Indistinguishable from M1) |
| Delta VO2max | Unpenalized OLS (alpha=0) | Ordinary Least Squares, exact M1 feature matrix | 4.3466 ± 0.1058 | 0.7067 ± 0.0143 | Paired MSE p = 0.4682; Paired MAE p = 0.5843 | Sensitivity Check (Confirms well-conditioning) |
| Delta VO2max | Leave-One-Out CV (LOOCV) | Ridge alpha=1.0, single hold-out per fold (N=30) | 4.3814 | 0.7021 | Delta R2 < 0.014 vs 20x5 CV consensus | Resampling Invariance Check |
| Delta % Body Fat | Tuned Ridge (alpha=0.5) | Ridge alpha=0.5, unstandardized dummies, standardized baseline | 1.5647 ± 0.0389 | 0.6821 ± 0.0158 | Paired MSE p = 0.6685; Paired MAE p = 0.7214 | Secondary Sensitivity Analysis (Indistinguishable from M1) |
| Delta % Body Fat | Unpenalized OLS (alpha=0) | Ordinary Least Squares, exact M1 feature matrix | 1.5719 ± 0.0398 | 0.6791 ± 0.0163 | Paired MSE p = 0.6912 | Sensitivity Check (Confirms well-conditioning) |
| Delta % Body Fat | Leave-One-Out CV (LOOCV) | Ridge alpha=1.0, single hold-out per fold (N=30) | 1.5814 | 0.6755 | Delta R2 < 0.036 vs 20x5 CV consensus | Resampling Invariance Check |
