# Reproducibility Guide and Verification Package (Revised)

**Project:** Multi-Tissue Transcriptomic Associations with Exercise Adaptation (MoTrPAC Rat Cohort)  
**Repository Directory:** `stage5_manuscript_revision/`  
**Date:** October 2026 (Stage 5 Revision)

This reproducibility package provides step-by-step instructions, computational dependencies, and execution scripts to reproduce all analyses, tables, figures, statistical tests, and evidence records reported in the revised manuscript.

---

## 1. Directory Structure

```text
roomsplat-main/
├── data/
│   ├── pheno/
│   │   ├── rat_endurance_training_phenotypes_adult.csv
│   │   ├── training_regimen_metadata.csv
│   │   └── rat_metadata_merged.csv
│   ├── rnaseq_processed/
│   │   ├── SKMGN_log2cpm_normalized.csv
│   │   ├── SKMVL_log2cpm_normalized.csv
│   │   ├── WATSC_log2cpm_normalized.csv
│   │   ├── BAT_log2cpm_normalized.csv
│   │   └── rna_seq_quality_manifest.csv
│   └── cohorts/
│       ├── verified_30_animal_outcome_cohort.csv
│       ├── verified_50_animal_sequencing_cohort.csv
│       └── cohort_validation_report.json
├── results/
│   ├── model_comparison.csv
│   ├── out_of_fold_predictions.csv
│   ├── paired_model_differences.csv
│   ├── feature_stability.csv
│   └── permutation_results.csv
├── stage3_1_audit/
│   ├── audit_summary.md
│   ├── metric_recalculation.csv
│   ├── paired_difference_audit.csv
│   └── permutation_audit.md
├── stage4_manuscript/               # Preserved Stage 4 baseline artifacts
├── stage5_peer_review/              # Independent peer review audit reports
└── stage5_manuscript_revision/      # Revised publication-ready manuscript package
    ├── manuscript_full.md
    ├── abstract.md
    ├── figure_captions.md
    ├── table_captions.md
    ├── references.bib
    ├── evidence_traceability.csv
    ├── limitations_and_risk_register.md
    ├── reproducibility_README.md
    ├── revision_log.md
    ├── tables/
    └── figures/
```

---

## 2. Software Requirements & Environment Setup

The analytical pipeline is implemented in pure Python (3.10+) with standard scientific libraries:

```bash
# Recommended Python virtual environment setup
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On Linux/macOS:
# source venv/bin/activate

# Core scientific dependencies
pip install numpy>=1.24.0 pandas>=2.0.0 scipy>=1.10.0 scikit-learn>=1.3.0 matplotlib>=3.7.0 seaborn>=0.12.0
```

---

## 3. End-to-End Reproduction Pipeline

To reproduce the analysis from processed data files to published manuscript artifacts, execute the following commands in sequence:

```powershell
# Step 1: Process MoTrPAC data and build analysis cohort
python scripts/stage2_process_motrpac_data.py

# Step 2: Run nested cross-validation and exploratory modeling
python scripts/stage3_evaluate_models.py

# Step 3: Run independent statistical audit and corrected Nadeau-Bengio tests
python scripts/stage3_1_audit_pipeline.py

# Step 4: Render publication-quality manuscript figures at 300 DPI
python scripts/stage4_generate_manuscript_figures.py
```

---

## 4. Key Metric Verification Reference

Verify that reproduced numerical outputs exactly match these canonical values:

| Metric | Source File | Expected Canonical Value |
|---|---|---|
| M1 Ridge Pooled RMSE ($\Delta\text{VO}_{2\text{max}}$) | `stage3_1_audit/metric_recalculation.csv` | **$4.480 \pm 0.130$** $\text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$ |
| M1 Ridge Pooled $R^2$ ($\Delta\text{VO}_{2\text{max}}$) | `stage3_1_audit/metric_recalculation.csv` | **$0.688 \pm 0.018$** |
| M4a Ridge Pooled RMSE ($\Delta\text{VO}_{2\text{max}}$) | `stage3_1_audit/metric_recalculation.csv` | **$7.460 \pm 0.165$** $\text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$ |
| M4a vs M1 Nadeau-Bengio $p$-value | `stage3_1_audit/paired_difference_audit.csv` | **$0.0013$** |
| M1 Ridge Pooled RMSE ($\Delta\%\text{ body fat}$) | `stage3_1_audit/metric_recalculation.csv` | **$1.667 \pm 0.037\%$** |
| M4a Ridge Pooled RMSE ($\Delta\%\text{ body fat}$) | `stage3_1_audit/metric_recalculation.csv` | **$2.064 \pm 0.084\%$** |
| M4a vs M1 Nadeau-Bengio $p$-value ($\Delta\%\text{ body fat}$) | `stage3_1_audit/paired_difference_audit.csv` | **$0.0919$** (trend toward error inflation) |
| ElasticNet Mean Pairwise Jaccard Index | `results/feature_stability.csv` | **$0.1772 \pm 0.0815$** |
| Conditional Permutation RMSE Inflation | `results/permutation_results.csv` | **$+1.708 \pm 0.427$** $\text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$ |
