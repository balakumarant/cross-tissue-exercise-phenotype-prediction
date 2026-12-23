| Model ID | Biological Depot | Predictor Architecture | Delta VO2max RMSE | Delta VO2max R2 | Delta % Body Fat RMSE | Delta % Body Fat R2 | Generalization Verdict |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Null Reference | None | Training fold sample mean (intercept-only) | 8.122 ± 0.061 | -0.024 ± 0.015 | 2.800 ± 0.019 | -0.017 ± 0.014 | Uninformative baseline reference |
| M1 Benchmark | Physiological / Design | Group + Sex + Baseline physiological outcome | 4.4805 ± 0.1335 | 0.6882 ± 0.0187 | 1.6668 ± 0.0381 | 0.6393 ± 0.0166 | Authoritative primary benchmark |
| M1_nobaseline | Design Only | Group + Sex (excludes baseline outcome) | 5.564 ± 0.078 | 0.519 ± 0.013 | 1.985 ± 0.025 | 0.489 ± 0.013 | Confirms >50% variance from design factors |
| M2a_SKMGN | Gastrocnemius Muscle | M1 + SKMGN Expression (Top 2 PCs, fold-fitted) | 6.903 ± 0.241 | 0.260 ± 0.052 | 1.972 ± 0.060 | 0.495 ± 0.031 | Significant performance loss (Nadeau-Bengio p=0.0027) |
| M2b_SKMVL | Vastus Lateralis Muscle | M1 + SKMVL Expression (Top 2 PCs, fold-fitted) | 6.125 ± 0.217 | 0.417 ± 0.041 | 2.103 ± 0.039 | 0.426 ± 0.021 | Significant performance loss (Nadeau-Bengio p=0.0109) |
| M3a_WATSC | Subcutaneous White Fat | M1 + WATSC Expression (Top 2 PCs, fold-fitted) | 6.629 ± 0.214 | 0.318 ± 0.045 | 2.123 ± 0.051 | 0.415 ± 0.028 | Significant performance loss (Nadeau-Bengio p=0.0005) |
| M3b_BAT | Brown Adipose Tissue | M1 + BAT Expression (Top 2 PCs, fold-fitted) | 7.980 ± 0.316 | 0.010 ± 0.077 | 2.744 ± 0.125 | 0.021 ± 0.089 | Catastrophic predictive collapse (R2 ~ 0) |
| M4a_SKMGN_WATSC | Muscle + White Fat | M1 + SKMGN (2 PCs) + WATSC (2 PCs) | 7.460 ± 0.332 | 0.135 ± 0.078 | 2.064 ± 0.086 | 0.446 ± 0.047 | Overfitting; severe generalization decay |
| M4b_SKMVL_WATSC | Vastus + White Fat | M1 + SKMVL (2 PCs) + WATSC (2 PCs) | 6.681 ± 0.281 | 0.306 ± 0.059 | 2.089 ± 0.059 | 0.433 ± 0.032 | Overfitting; severe generalization decay |
| M4c_SKMGN_BAT | Muscle + Brown Fat | M1 + SKMGN (2 PCs) + BAT (2 PCs) | 8.534 ± 0.519 | -0.134 ± 0.137 | 2.355 ± 0.114 | 0.279 ± 0.070 | Worse than null intercept-only model |
| M4d_SKMVL_BAT | Vastus + Brown Fat | M1 + SKMVL (2 PCs) + BAT (2 PCs) | 7.965 ± 0.307 | 0.014 ± 0.075 | 2.747 ± 0.136 | 0.018 ± 0.097 | Catastrophic predictive collapse |
