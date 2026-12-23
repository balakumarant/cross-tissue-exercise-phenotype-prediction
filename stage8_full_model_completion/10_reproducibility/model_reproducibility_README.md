# Stage 8 Modeling Pipeline Reproducibility Guide

**Project**: Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Directory**: `stage8_full_model_completion/`  
**Certification**: 100% Deterministic Reproducibility Verified  

---

## 1. Quick-Start Guide (Single-Command Execution)

To reproduce the entire Stage 8 modeling suite, validation audits, figures, and statistical tests from scratch, execute:

```bash
# 1. Ensure required dependencies are installed
pip install -r stage8_full_model_completion/10_reproducibility/requirements.txt

# 2. Run the master end-to-end pipeline orchestrator
python stage8_full_model_completion/10_reproducibility/run_complete_analysis.py
```

This single command executes all 8 sub-pipelines sequentially, verifies artifact creation, and generates `stage8_full_model_completion/10_reproducibility/execution_manifest.json`.

---

## 2. Deterministic Reproducibility Specifications

To ensure mathematical reproducibility across different operating systems, Python environments, and hardware platforms:
1. **Canonical Random Seed List**:
   All 20 repeated cross-validation runs use the deterministic seed sequence:
   `[42, 101, 202, 303, 404, 505, 606, 707, 808, 909, 111, 222, 333, 444, 555, 666, 777, 888, 999, 1234]`.
2. **Stratified Splitting**:
   Outer folds are partitioned using `StratifiedKFold(n_splits=5, shuffle=True, random_state=seed)` stratified on the joint Cartesian product `training_group + '_' + sex` (6 balanced strata).
3. **Leakage-Free Nested Isolation**:
   - `StandardScaler()` is strictly fitted on each 24-animal training fold and applied to the 6-animal test fold.
   - For transcriptomic models, top 2,000 gene IQR variance filtering and PCA dimensionality reduction are fitted exclusively on the 24 training animals.

---

## 3. Directory and Artifact Inventory

The Stage 8 directory is structured into 12 functional validation components:

```
stage8_full_model_completion/
├── stage8_completion_report.md                # Master Synthesis and Executive Sign-Off Report
│
├── 01_data_audit/                             # Cohort Provenance and Source Data Inventory
│   ├── data_integrity_audit.md               # Detailed audit of 147 -> 50 -> 30 animals
│   ├── source_file_inventory.csv             # Checksums and paths of all source files
│   └── cohort_reconciliation.csv             # Animal-level eligibility classification
│
├── 02_preprocessing/                          # Leakage-Free Preprocessing Pipeline
│   ├── final_preprocessing_pipeline.md       # Comprehensive mathematical specification
│   ├── preprocessing_validation.py           # Preprocessing audit verification script
│   └── leakage_validation_report.md          # 5-stage leakage proof
│
├── 03_primary_model/                          # Primary M1 Model Reproduction Suite
│   ├── final_primary_model.py                # Authoritative Ridge M1 model script
│   ├── primary_model_metrics.csv             # Numerical cross-validation performance metrics
│   ├── primary_model_fold_predictions.csv    # 100-fold animal-level predictions
│   └── primary_model_reproduction_report.md  # Detailed reproduction technical report
│
├── 04_transcriptomic_models/                  # Multi-Tissue Omics Comparison Suite
│   ├── run_tx_comparison.py                  # Evaluates all 11 model configurations
│   ├── transcriptomic_model_comparison.csv   # Comprehensive performance matrix
│   └── transcriptomic_comparison_report.md   # HDLSS and biostatistical analysis
│
├── 05_robustness/                             # Robustness and Sensitivity Suite
│   ├── robustness_analysis.py                # 59-configuration sensitivity test script
│   ├── robustness_results.csv                # Complete numerical sensitivity matrix
│   └── robustness_report.md                  # Analysis of alpha, features, PCA, and LOOCV
│
├── 06_individual_predictions/                 # Individual Animal Error Analysis
│   ├── generate_individual_predictions.py    # Generates animal metrics and plots
│   ├── individual_animal_predictions.csv     # 60 records (30 animals x 2 outcomes)
│   ├── individual_error_analysis.md          # In-depth outlier case analysis
│   └── individual_prediction_plots/          # 6 publication-grade diagnostic plots
│
├── 07_uncertainty_calibration/                # Calibration and Prediction Intervals
│   ├── run_calibration_analysis.py           # Calibration and conformal interval script
│   ├── calibration_analysis.csv              # Empirical coverage at 50, 80, 90, 95%
│   ├── prediction_interval_analysis.md       # Individual prediction interval guide
│   └── uncertainty_analysis.md               # Tripartite uncertainty separation guide
│
├── 08_statistical_validation/                 # Formal Hypothesis Testing Suite
│   ├── run_model_comparisons.py              # Statistical testing script
│   ├── model_comparison_tests.csv            # Animal t-test, Wilcoxon, and Nadeau-Bengio
│   ├── statistical_discrepancy_log.md        # Historical discrepancy reconcilement
│   └── final_statistical_validation.md       # Formal statistical report and sign-off
│
├── 09_external_validation/                    # External Validation and Transferability
│   ├── external_validation_availability.md   # Audit of public GEO datasets
│   └── generalisation_assessment.md          # Domain transferability boundary analysis
│
├── 10_reproducibility/                        # Master Reproducibility Package
│   ├── final_model_architecture.png          # High-resolution architectural diagram
│   ├── model_reproducibility_README.md       # This guide
│   ├── requirements.txt                      # Python environment dependencies
│   ├── run_complete_analysis.py              # Master end-to-end pipeline orchestrator
│   ├── execution_manifest.json               # Auto-generated execution audit log
│   └── render_architecture_diagram.py        # Diagram rendering source script
│
├── 11_scientific_limitations/                 # Scientific Claims & Risk Register
│   ├── scientific_claims_audit.md            # Line-by-line audit of paper claims
│   ├── limitations_register.md               # Itemized register of methodological limits
│   └── future_validation_requirements.md     # Protocol for future experimental cohorts
│
└── 12_final_verdict/                          # Technical Sign-Off
    └── final_technical_verdict.md            # Formal Pass/Fail Certification
```

---

## 4. Hardware and Runtime Environment

- **Target OS**: Windows, Linux, or macOS.
- **Python**: Python 3.10+ (tested on Python 3.13.2).
- **Runtime**: Complete pipeline executes in under 60 seconds on standard consumer CPU.
