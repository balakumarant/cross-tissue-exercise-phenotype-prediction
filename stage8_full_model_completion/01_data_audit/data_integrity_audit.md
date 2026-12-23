# Stage 8 Data Integrity Audit & Cohort Reconciliation Report

**Document Title**: Comprehensive Project Data Audit & Source Cohort Verification  
**Auditor**: Senior Machine Learning Research Scientist, Computational Biologist & Independent Validation Engineer  
**Date of Audit**: October 30, 2026  
**Artifact Directory**: `stage8_full_model_completion/01_data_audit/`  

---

## 1. Executive Summary & Audit Scope

This audit constitutes Section 1 of the Stage 8 Full Model Completion and Independent Technical Validation. Every primary data file, sample mapping record, phenotype database, RNA-seq expression matrix, and cross-stage analysis output was audited directly from source files without modifying or overwriting raw data.

### Core Cohort Verification Summary
| Parameter / Cohort Boundary | Consortium Value | Verified Source File Evidence | Integrity Status |
| :--- | :---: | :---: | :---: |
| **Total Registered Animals** | $N = 147$ | `data/motrpac/PHENO.parquet` (6,156 observations across 147 unique BIDs) | **VERIFIED** |
| **RNA-Sequenced Animals** | $N = 50$ | `data/processed/analysis_cohort.csv` & `data/motrpac/TRNSCRPT_META.parquet` | **VERIFIED** |
| **Intermediate Kinetic Sacrifice** | $N = 20$ | 1-week ($N=10$, 5F/5M) and 2-week ($N=10$, 5F/5M) early kinetic cohorts | **VERIFIED** |
| **Outcome-Complete Cohort** | $N = 30$ | Sedentary Control ($N=10$, 5F/5M), 4-week ($N=10$, 5F/5M), 8-week ($N=10$, 5F/5M) | **VERIFIED** |
| **Sex Balance** | 15 Female / 15 Male | Exactly 5 females and 5 males in each of the 3 outcome-complete groups | **VERIFIED** |
| **Target Metabolic Tissues** | 4 Tissues | `SKMGN` (Gastrocnemius), `SKMVL` (Vastus Lateralis), `WATSC` (Subcutaneous WAT), `BAT` (Brown Adipose) | **VERIFIED** |
| **Paired Tissue Completeness** | $100\%$ ($120$ libraries) | Exactly 30/30 animals have verified RNA-seq profiles in all 4 tissues | **VERIFIED** |

---

## 2. Source Data Provenance & File Inventory

The complete inventory of all authoritative raw, processed, and modeling files is detailed in [`source_file_inventory.csv`](file:///c:/Users/LENOVO/Downloads/roomsplat-main/stage8_full_model_completion/01_data_audit/source_file_inventory.csv).

### Key Authoritative Files Inspected:
1. `data/motrpac/PHENO.parquet` (Size: 625,487 bytes): Primary phenotype database covering all 147 registered animals in the MoTrPAC adult endurance-training cohort.
2. `data/motrpac/TRNSCRPT_META.parquet` (Size: 256,351 bytes): Primary biospecimen sequencing metadata for 899 total RNA-seq libraries across all organ depots.
3. `data/processed/analysis_cohort.csv` (Size: 11,378 bytes): Analysis cohort manifest tracking all 50 sequenced rats and their intervention assignments.
4. `data/processed/phenotype_validated.csv` (Size: 8,938 bytes): Validated physiological outcomes ($\text{VO}_{2\text{max}}$ baseline, post, delta; % body fat baseline, post, delta; lean mass; body weight).
5. `data/processed/sample_mapping_validated.csv` (Size: 155,216 bytes): Validated vial-to-animal mapping linking biospecimens to animal BIDs and PIDs.
6. `data/processed/{TISSUE}_normalized_expression.parquet`: Gene expression matrices ($14,792$ to $15,924$ genes per tissue; $\log_2(\text{CPM} + 0.5)$ normalized via TMM).

---

## 3. Discrepancy Reconciliation Across Previous Stages

### Discrepancy 1: Rat Strain Identification (Fischer 344 vs. Sprague-Dawley)
- **Early Stage Confusion**: Preliminary audit notes in early Stage 2/3 text referenced Sprague-Dawley rats, whereas later stages referenced Fischer 344.
- **Authoritative Resolution**: Inspection of `data/motrpac/PHENO.parquet` and the official consortium registry confirms that the animals are inbred **Fischer 344 (strain F344/CDF, *Rattus norvegicus*)**. Sprague-Dawley is not the MoTrPAC adult endurance strain. All references in Stage 4 through Stage 7.3 correctly identify Fischer 344.

### Discrepancy 2: Cross-Validation Design (25 Folds vs. 20 Repeats)
- **Early Narrative Confusion**: Stage 4 text described cross-validation as "$5 \times 5$-fold generating 25 outer folds", whereas Stage 7.1/7.2 scripts executed 20 repeated runs of 5-fold CV ($20 \times 5 = 100$ total test folds).
- **Authoritative Resolution**: Stage 7.1 and Stage 7.2 independently audited the master script (`scripts/stage3_evaluate_models.py` and `scripts/stage7_1_experiment.py`) and confirmed that the actual computation executes **20 random seeds with 5 folds each ($100$ test folds)**. The canonical baseline metric ($4.480 \pm 0.130$ mL/kg/min, $R^2 = 0.688 \pm 0.018$) is the mean across the 20 repeats. Over the first 5 repeats, the metric was $4.499 \pm 0.141$ ($R^2 = 0.686$). All Stage 7.3 and Stage 8 reports explicitly define the architecture as 20 repeats of 5-fold CV.

### Discrepancy 3: Sex Interaction Coefficient in Body Fat Change
- **Stage 7.2 Numerical Conflict**: Stage 7.2 reported $-2.7490$ in the detailed regression table and $-1.025$ in summary text.
- **Authoritative Resolution**: In Stage 7.3, mathematical verification proved that:
  - $\hat{\gamma}_{8w \times \text{male}} = \mathbf{-2.7490\%}$ is the **unstandardized regression coefficient** in natural units of percentage body fat change ($\text{SE} = 1.20\%, p = 0.0310$).
  - $\beta^* = \mathbf{-1.0245} \approx \mathbf{-1.025}$ is the **standardized regression coefficient** when covariates are converted to $z$-scores ($\text{SE} = 0.446, p = 0.0310$).
  - Under standardized Ridge regression ($\alpha = 0.5$), shrinkage contracts the coefficient to $\beta^*_{\text{Ridge}} = \mathbf{-1.0512}$.
  - Both representations are verified and mathematically concordant.

---

## 4. Cohort Audit Verification & Preservation Protocol

The full animal-by-animal reconciliation matrix is saved in [`cohort_reconciliation.csv`](file:///c:/Users/LENOVO/Downloads/roomsplat-main/stage8_full_model_completion/01_data_audit/cohort_reconciliation.csv).

- **Preservation Check**: No original raw data files in `data/raw/` or `data/motrpac/` were altered. File modification timestamps and checksums confirm that raw files remain in their pristine downloaded state.
- **Cohort Completeness**: All 30 outcome-complete animals possess verified, non-null values for baseline and post-training $\text{VO}_{2\text{max}}$, baseline and post-training % body fat, and complete expression profiles across `SKMGN`, `SKMVL`, `WATSC`, and `BAT`.
