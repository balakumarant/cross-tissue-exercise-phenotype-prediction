# Reproducibility Guide and Verification Package

**Project:** Multi-Tissue Transcriptomic Associations with Exercise Adaptation (MoTrPAC Rat Cohort)  
**Repository Directory:** `stage4_manuscript/`  
**Date:** October 2026

This reproducibility package provides step-by-step instructions, computational dependencies, and execution scripts to reproduce all analyses, tables, figures, statistical tests, and evidence records reported in the manuscript.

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
├── stage3_outputs/
│   ├── cv_predictions_vo2max.csv
│   ├── cv_predictions_pct_body_fat.csv
│   ├── model_comparison_summary.csv
│   ├── paired_statistical_tests.csv
│   ├── feature_selection_stability_jaccard.csv
│   ├── conditional_permutation_results.csv
│   └── power_calculation_results.csv
├── stage3_1_audit/
│   ├── audit_summary_report.md
│   ├── nadeau_bengio_corrected_tests.csv
│   ├── metric_recalculation_verification.csv
│   └── rat_strain_provenance_verification.json
├── stage4_manuscript/
│   ├── manuscript_full.md
│   ├── abstract.md
│   ├── figure_captions.md
│   ├── table_captions.md
│   ├── references.bib
│   ├── evidence_traceability.csv
│   ├── limitations_and_risk_register.md
│   ├── reproducibility_README.md
│   ├── stage4_validation_report.md
│   ├── tables/
│   │   ├── table1_cohort_characteristics.csv (.md)
│   │   ├── table2_physiological_changes.csv (.md)
│   │   ├── table3_model_definitions.csv (.md)
│   │   ├── table4_primary_vo2max_performance.csv (.md)
│   │   ├── table5_secondary_bodyfat_performance.csv (.md)
│   │   ├── table6_corrected_paired_comparisons.csv (.md)
│   │   └── table7_feature_selection_stability.csv (.md)
│   └── figures/
│       ├── fig1_study_workflow.png
│       ├── fig2_tissue_sampling.png
│       ├── fig3_physiological_adaptations.png
│       ├── fig4_vo2max_model_comparison.png
│       ├── fig5_bodyfat_model_comparison.png
│       ├── fig6_feature_selection_stability.png
│       └── fig7_conditional_permutation.png
└── scripts/
    ├── stage2_process_motrpac_data.py
    ├── stage3_evaluate_models.py
    ├── stage3_1_audit_pipeline.py
    ├── create_manuscript_tables.py
    ├── create_evidence_traceability.py
    └── stage4_generate_manuscript_figures.py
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

*Note: No proprietary packages, specialized GPU environments, or external API keys are required to reproduce any reported result.*

---

## 3. End-to-End Reproduction Pipeline

To reproduce the analysis from processed data files to published manuscript artifacts, execute the following commands in sequence:

### Step 1: Run Stage 2 Data Processing & Cohort QC
Validates animal identifiers, enforces phenotypic match criteria, and constructs normalized expression matrices ($N = 50$ sequencing cohort, $N = 30$ outcome modeling cohort).
```powershell
python scripts/stage2_process_motrpac_data.py
```
*Expected Output:* `data/cohorts/verified_30_animal_outcome_cohort.csv`, `data/rnaseq_processed/*.csv`.  
*Runtime:* ~15 seconds.

### Step 2: Run Stage 3 Nested Cross-Validation & Statistical Evaluation
Executes $5 \times 5$-fold nested cross-validation, Ridge/ElasticNet models across M0–M4, feature stability evaluations, and stratified conditional permutations ($B = 100$).
```powershell
python scripts/stage3_evaluate_models.py
```
*Expected Output:* `stage3_outputs/cv_predictions_vo2max.csv`, `stage3_outputs/model_comparison_summary.csv`, etc.  
*Runtime:* ~45 seconds.

### Step 3: Run Stage 3.1 Independent Statistical Audit
Calculates Nadeau-Bengio corrected resampled $t$-tests, audits out-of-fold $R^2$ pooling vs averaging, and verifies strain provenance.
```powershell
python scripts/stage3_1_audit_pipeline.py
```
*Expected Output:* `stage3_1_audit/nadeau_bengio_corrected_tests.csv`, `stage3_1_audit/rat_strain_provenance_verification.json`.  
*Runtime:* ~5 seconds.

### Step 4: Generate Manuscript Tables & Evidence Traceability
Compiles publication tables (Tables 1–7) into CSV and Markdown, and builds the verifiable evidence traceability matrix mapping every manuscript statement to exact data coordinates.
```powershell
python scripts/create_manuscript_tables.py
python scripts/create_evidence_traceability.py
```
*Expected Output:* `stage4_manuscript/tables/table*.csv`, `stage4_manuscript/evidence_traceability.csv`.  
*Runtime:* ~5 seconds.

### Step 5: Render Publication Figures at 300 DPI
Renders Figures 1–7 at publication quality (300 DPI, vector-compatible labels) directly into `stage4_manuscript/figures/`.
```powershell
python scripts/stage4_generate_manuscript_figures.py
```
*Expected Output:* `stage4_manuscript/figures/fig1_study_workflow.png` through `fig7_conditional_permutation.png`.  
*Runtime:* ~12 seconds.

---

## 4. Key Metric Verification Reference

Verify that reproduced numerical outputs exactly match these canonical values:

| Metric | Source File | Expected Canonical Value |
|---|---|---|
| M1 Ridge Pooled RMSE ($\Delta\text{VO}_{2\text{max}}$) | `stage3_outputs/model_comparison_summary.csv` | **$4.480 \pm 0.130$** $\text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$ |
| M1 Ridge Pooled $R^2$ ($\Delta\text{VO}_{2\text{max}}$) | `stage3_outputs/model_comparison_summary.csv` | **$0.688 \pm 0.018$** |
| M4a Ridge Pooled RMSE ($\Delta\text{VO}_{2\text{max}}$) | `stage3_outputs/model_comparison_summary.csv` | **$7.460 \pm 0.165$** $\text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$ |
| M4a vs M1 Nadeau-Bengio $p$-value | `stage3_1_audit/nadeau_bengio_corrected_tests.csv` | **$0.0013$** |
| M1 Ridge Pooled RMSE ($\Delta\%\text{ body fat}$) | `stage3_outputs/model_comparison_summary.csv` | **$1.667 \pm 0.037\%$** |
| ElasticNet Mean Pairwise Jaccard Index | `stage3_outputs/feature_selection_stability_jaccard.csv` | **$0.1772 \pm 0.0815$** |
| Conditional Permutation RMSE Inflation | `stage3_outputs/conditional_permutation_results.csv` | **$+1.708 \pm 0.427$** $\text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$ |
