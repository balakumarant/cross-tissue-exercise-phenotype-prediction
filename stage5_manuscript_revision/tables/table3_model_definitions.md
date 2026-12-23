| Model ID | Model Family | Biological Depot | Predictor Formulation | Degrees of Freedom / Components |
| --- | --- | --- | --- | --- |
| Null | Reference Baseline | None | Training fold mean (intercept-only reference) | 0 parameters |
| M1 | Covariates Only | Phenotypic & Design | Training Group (4w, 8w vs control) + Sex + Baseline Physiological Value | 4 linear predictors |
| M1_nobaseline | Covariates Sensitivity | Design Variables | Training Group (4w, 8w vs control) + Sex (excludes baseline outcome) | 3 linear predictors |
| M2a_SKMGN | Single-Tissue Muscle | Gastrocnemius Muscle | M1 + Gastrocnemius Expression (Top 2 PCs, fold-fitted) | 4 covariates + 2 omics PCs |
| M2b_SKMVL | Single-Tissue Muscle | Vastus Lateralis Muscle | M1 + Vastus Lateralis Expression (Top 2 PCs, fold-fitted) | 4 covariates + 2 omics PCs |
| M3a_WATSC | Single-Tissue Adipose | Subcutaneous White Adipose | M1 + Subcutaneous White Fat Expression (Top 2 PCs, fold-fitted) | 4 covariates + 2 omics PCs |
| M3b_BAT | Single-Tissue Adipose | Brown Adipose Tissue | M1 + Brown Adipose Expression (Top 2 PCs, fold-fitted) | 4 covariates + 2 omics PCs |
| M4a_SKMGN_WATSC | Paired Multi-Tissue | Gastrocnemius + White Fat | M1 + SKMGN (2 PCs) + WATSC (2 PCs) | 4 covariates + 4 omics PCs |
| M4b_SKMVL_WATSC | Paired Multi-Tissue | Vastus Lateralis + White Fat | M1 + SKMVL (2 PCs) + WATSC (2 PCs) | 4 covariates + 4 omics PCs |
| M4c_SKMGN_BAT | Paired Multi-Tissue | Gastrocnemius + Brown Fat | M1 + SKMGN (2 PCs) + BAT (2 PCs) | 4 covariates + 4 omics PCs |
| M4d_SKMVL_BAT | Paired Multi-Tissue | Vastus Lateralis + Brown Fat | M1 + SKMVL (2 PCs) + BAT (2 PCs) | 4 covariates + 4 omics PCs |