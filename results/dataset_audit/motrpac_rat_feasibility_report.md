# Research Data Feasibility Audit: MoTrPAC Public Rat Endurance-Training Dataset

**Investigation:** Feasibility Verification of the Molecular Transducers of Physical Activity Consortium (MoTrPAC) Adult Rat Endurance-Training Dataset for Multi-Tissue Transcriptomic Modeling  
**Primary Publication:** MoTrPAC Study Group. *Temporal dynamics of the multi-omic response to endurance exercise training*. **Nature**. 2024;629(8010):174-183. [doi:10.1038/s41586-023-06877-w](https://doi.org/10.1038/s41586-023-06877-w). [PMID: 38693245](https://pubmed.ncbi.nlm.nih.gov/38693245/). [PMC11116127](https://pmc.ncbi.nlm.nih.gov/articles/PMC11116127/)  
**Primary Repository:** MoTrPAC Data Hub ([motrpac-data.org](https://motrpac-data.org/)) & Official R Data Package ([MoTrPAC/MotrpacRatTraining6moData](https://github.com/MoTrPAC/MotrpacRatTraining6moData))  
**Auditor:** Antigravity Research Team (Computational Biology & Bioinformatics ML Pipeline)  
**Date:** 2026-10-29

---

## 1. Executive Summary & Core Scientific Findings

This feasibility audit investigated whether publicly downloadable data from the MoTrPAC 6-month-old Fischer 344 rat endurance-training study can support the proposed research project:
> *"Evaluating the Incremental Predictive Value of Skeletal Muscle and Adipose Tissue Transcriptomics for Predicting Exercise Adaptation Using Public Multi-Tissue Data."*

### Key Audit Discoveries:

1. **Experimental Design Constraint (Post-Mortem Terminal Sacrifice):**
   In MoTrPAC, rats were euthanized at the end of their assigned training period (1, 2, 4, or 8 weeks, plus sedentary controls). All solid tissues—including gastrocnemius (`SKMGN`), vastus lateralis (`SKMVL`), subcutaneous white adipose (`WATSC`), and brown adipose (`BAT`)—were **harvested post-mortem at sacrifice**. **There are NO baseline biopsies of muscle or adipose tissue taken from these rats prior to training.**
2. **Absence of Insulin Sensitivity Endpoints:**
   Insulin sensitivity ($S_I$, hyperinsulinemic-euglycemic clamp glucose infusion rate, or Matsuda index) was **not measured** in this rat endurance-training cohort.
3. **Genuine Publicly Measured Physiological Adaptations:**
   The study measured rigorous, validated, organism-level physiological adaptations before and after training:
   * **Aerobic Capacity:** $\text{VO}_{2\text{max}}$ via graded treadmill testing at baseline (`vo2_max_1`) and post-training (`vo2_max_2`), yielding $\Delta \text{VO}_{2\text{max}}$ (`calculated.variables.vo2_max_change`).
   * **Body Composition:** Quantitative NMR (QMR) body composition at baseline (`nmr_fat_1`, `nmr_lean_1`) and post-training (`nmr_fat_2`, `nmr_lean_2`), yielding $\Delta \text{\% Body Fat}$ (`calculated.variables.pct_body_fat_change`) and $\Delta \text{\% Lean Mass}$ (`calculated.variables.pct_body_lean_change`).
   * **Blood Lactate Response:** Exhaustion blood lactate at baseline and post-training (`calculated.variables.lactate_change_dueto_train`).
4. **Verified Sample and Subject Counts:**
   * In the RNA-seq transcriptomics cohort (`TRNSCRPT_META`), exactly **50 unique rats** were sequenced (25 males, 25 females), perfectly balanced across 5 groups: 1w ($n=10$), 2w ($n=10$), 4w ($n=10$), 8w ($n=10$), and sedentary controls ($n=10$).
   * Every one of these 50 rats has **paired transcriptomic profiles across gastrocnemius muscle, vastus lateralis muscle, subcutaneous white adipose, and brown adipose tissue** (along with 15 other tissues).
   * Exactly **30 of these 50 rats** (the 4w, 8w, and control groups) underwent post-training physiological testing and have complete $\Delta \text{VO}_{2\text{max}}$ and $\Delta \text{\% Body Fat}$ change scores. The 1w and 2w animals ($n=20$) were sacrificed before the 4/8-week physiological testing battery.
5. **Prospective Prediction vs. Concurrent Multi-Tissue Association:**
   Because all tissue gene expression was measured post-sacrifice, a prospective prediction model ($M_2, M_3, M_4$ using *baseline* expression to forecast *subsequent* exercise outcomes) is **biologically and structurally impossible** in this dataset. However, a **concurrent multi-tissue transcriptomic association study** (predicting training adaptation phenotypes $\Delta \text{VO}_{2\text{max}}$ or $\Delta \text{\% Body Fat}$ using endpoint tissue expression and training duration) or **classification of training exposure** is fully supported.

---

## 2. Deliverable A: Dataset Inventory & File Provenance

All files audited below were directly inspected using python extraction scripts on official MoTrPAC repositories without requiring registration, logins, or restricted access.

| Resource / File Name | Official Source / Direct URL | Format & Compressed Size | Record Count | Assay / Tissue / Content | Public Access Status |
| :--- | :--- | :---: | :---: | :--- | :---: |
| **`PHENO.rda`** | `https://raw.githubusercontent.com/MoTrPAC/MotrpacRatTraining6moData/main/data/PHENO.rda` | RData (bzip2 RDX2), 177 KB (decompressed: 31.4 MB) | 6,156 sample rows, 509 tracking variables | Comprehensive animal-level phenotypes, treadmill training logs, NMR fat/lean measurements, $\text{VO}_{2\text{max}}$ tests, and necropsy timing for 147 rats | **Fully Public** (Open access, CC-BY 4.0) |
| **`TRNSCRPT_META.rda`** | `https://raw.githubusercontent.com/MoTrPAC/MotrpacRatTraining6moData/main/data/TRNSCRPT_META.rda` | RData (xz RDX2), 97 KB | 899 rows, 83 columns | Sample-level RNA-seq metadata, library preparation, RIN scores, sequencing QC, mapping to animal `PID` and `BID` | **Fully Public** (Open access, CC-BY 4.0) |
| **`TRNSCRPT_SKMGN_NORM_DATA.rda`** | `https://raw.githubusercontent.com/MoTrPAC/MotrpacRatTraining6moData/main/data/TRNSCRPT_SKMGN_NORM_DATA.rda` | RData, 1.49 MB | 32,883 Ensembl gene rows $\times$ 50 vial columns | Normalized expression matrix ($\log_2\text{CPM}$) for Gastrocnemius Skeletal Muscle | **Fully Public** (Open access, CC-BY 4.0) |
| **`TRNSCRPT_SKMVL_NORM_DATA.rda`** | `https://raw.githubusercontent.com/MoTrPAC/MotrpacRatTraining6moData/main/data/TRNSCRPT_SKMVL_NORM_DATA.rda` | RData, 1.49 MB | 32,883 Ensembl gene rows $\times$ 50 vial columns | Normalized expression matrix ($\log_2\text{CPM}$) for Vastus Lateralis Skeletal Muscle | **Fully Public** (Open access, CC-BY 4.0) |
| **`TRNSCRPT_WATSC_NORM_DATA.rda`** | `https://raw.githubusercontent.com/MoTrPAC/MotrpacRatTraining6moData/main/data/TRNSCRPT_WATSC_NORM_DATA.rda` | RData, 1.87 MB | 32,883 Ensembl gene rows $\times$ 50 vial columns | Normalized expression matrix ($\log_2\text{CPM}$) for Subcutaneous White Adipose Tissue | **Fully Public** (Open access, CC-BY 4.0) |
| **`TRNSCRPT_BAT_NORM_DATA.rda`** | `https://raw.githubusercontent.com/MoTrPAC/MotrpacRatTraining6moData/main/data/TRNSCRPT_BAT_NORM_DATA.rda` | RData, 1.70 MB | 32,883 Ensembl gene rows $\times$ 50 vial columns | Normalized expression matrix ($\log_2\text{CPM}$) for Brown Adipose Tissue | **Fully Public** (Open access, CC-BY 4.0) |
| **MoTrPAC Data Hub Portal** | `https://motrpac-data.org/data-download/file-browser/` | Web GUI & Google Cloud Storage bucket (`gs://motrpac-data-hub/`) | Thousands of omics files | Raw FASTQ, BAM alignments, proteomics TMT, metabolomics mzML, ATAC-seq | **Fully Public** (Cloud egress fees may apply for raw TBs) |
| **Primary Publication** | `https://doi.org/10.1038/s41586-023-06877-w` | Nature 2024; 629:174–183 | Full study report | Landmark multi-omic temporal dynamics of endurance training in rats | **Fully Public** (Open Access PMC11116127) |

---

## 3. Deliverable B: Variable-Availability Matrix

The following table summarizes the availability and status of key variables in the audited MoTrPAC dataset:

| Variable Class | Specific Variable Name | Documentation in Source | Availability in Public Download | Missingness in Sequenced Animals ($N=50$) |
| :--- | :--- | :--- | :---: | :---: |
| **Subject Identifier** | `bid` (Biobank ID) & `pid` (Participant ID) | Integer tracking codes linking all tissues and phenotypes | **Publicly Available** | **0% missing** (50 / 50 present) |
| **Sample Identifier** | `viallabel` | 11-digit barcode on specimen cryovials | **Publicly Available** | **0% missing** (899 / 899 present) |
| **Demographics / Baseline** | `sex` (male / female) | Biological sex of Fischer 344 rats | **Publicly Available** | **0% missing** (25 male, 25 female) |
| **Demographics / Baseline** | `registration.weight` | Initial body weight at arrival (grams) | **Publicly Available** | **0% missing** (Mean: 239.3 g) |
| **Intervention / Group** | `group` (`1w`, `2w`, `4w`, `8w`, `control`) | Endurance training duration vs. sedentary control | **Publicly Available** | **0% missing** (10 animals per group) |
| **Tissue Timing** | `key.d_sacrifice` & `t_death` | Date and time of euthanasia | **Publicly Available** | **0% missing** (Terminal endpoint) |
| **Baseline Tissue Expression** | Biopsies at Week 0 | Not performed; rodents sacrificed at endpoint | **UNAVAILABLE** | **100% missing (Design constraint)** |
| **Endpoint Muscle Expression** | `TRNSCRPT_SKMGN_NORM_DATA` | Post-mortem Gastrocnemius RNA-seq | **Publicly Available** | **0% missing** (50 / 50 present) |
| **Endpoint Muscle Expression** | `TRNSCRPT_SKMVL_NORM_DATA` | Post-mortem Vastus Lateralis RNA-seq | **Publicly Available** | **0% missing** (50 / 50 present) |
| **Endpoint Adipose Expression** | `TRNSCRPT_WATSC_NORM_DATA` | Post-mortem Subcutaneous White Adipose RNA-seq | **Publicly Available** | **0% missing** (50 / 50 present) |
| **Endpoint Adipose Expression** | `TRNSCRPT_BAT_NORM_DATA` | Post-mortem Brown Adipose RNA-seq | **Publicly Available** | **0% missing** (50 / 50 present) |
| **Aerobic Outcome** | `vo2.max.test.vo2_max_1` | Pre-training baseline $\text{VO}_{2\text{max}}$ ($\text{mL}\cdot\text{kg}^{-1}\cdot\text{min}^{-1}$) | **Publicly Available** | **0% missing** (50 / 50 present) |
| **Aerobic Outcome** | `vo2.max.test.vo2_max_2` | Post-training $\text{VO}_{2\text{max}}$ ($\text{mL}\cdot\text{kg}^{-1}\cdot\text{min}^{-1}$) | **Publicly Available** | **40% missing** (30 / 50 present; 1w/2w omitted) |
| **Aerobic Response ($\Delta$)** | `calculated.variables.vo2_max_change` | Change in $\text{VO}_{2\text{max}}$ ($\text{VO}_{2\text{max},2} - \text{VO}_{2\text{max},1}$) | **Publicly Available** | **40% missing** (30 / 50 present: 10 in 4w, 10 in 8w, 10 in CTL) |
| **Body Comp Outcome** | `nmr.testing.nmr_fat_1` | Baseline body fat percentage via QMR NMR (%) | **Publicly Available** | **0% missing** (50 / 50 present) |
| **Body Comp Outcome** | `nmr.testing.nmr_fat_2` | Post-training body fat percentage via QMR NMR (%) | **Publicly Available** | **40% missing** (30 / 50 present) |
| **Body Comp Response ($\Delta$)** | `calculated.variables.pct_body_fat_change` | Change in body fat percentage ($\text{Fat}_2 - \text{Fat}_1$) | **Publicly Available** | **40% missing** (30 / 50 present: 10 in 4w, 10 in 8w, 10 in CTL) |
| **Metabolic Outcome** | `calculated.variables.lactate_change_dueto_train` | Change in exhaustion blood lactate ($\text{mmol/L}$) | **Publicly Available** | **40% missing** (30 / 50 present) |
| **Insulin Sensitivity ($S_I$)** | Clamp GIR, OGTT Matsuda, or FSIVGTT | Not evaluated in this rat training protocol | **UNAVAILABLE** | **100% missing (Not measured)** |

---

## 4. Deliverable C: Verified Matching Statistics

All counts below were computed directly from `TRNSCRPT_META.parquet` and `PHENO.parquet`:

* **Total unique rats in MoTrPAC study:** 147 animals.
* **Total unique rats with RNA-seq multi-tissue profiling:** **50 animals** (25 male, 25 female).
* **Rats with Gastrocnemius (`SKMGN`) expression:** **50** (100% of sequenced cohort).
* **Rats with Vastus Lateralis (`SKMVL`) expression:** **50** (100% of sequenced cohort).
* **Rats with Subcutaneous White Adipose (`WATSC`) expression:** **50** (100% of sequenced cohort).
* **Rats with Brown Adipose (`BAT`) expression:** **50** (100% of sequenced cohort).
* **Rats with BOTH Muscle and Adipose tissue profiles:** **50** (100% multi-tissue overlap).
* **Rats with BOTH tissues AND complete baseline/follow-up physiological outcomes:**
  * $\Delta \text{VO}_{2\text{max}}$: **30 rats** (10 from 4-week, 10 from 8-week, 10 from control; 15 female, 15 male).
  * $\Delta \text{\% Body Fat}$: **30 rats** (10 from 4-week, 10 from 8-week, 10 from control; 15 female, 15 male).
  * $\Delta \text{Blood Lactate}$: **30 rats** (10 from 4-week, 10 from 8-week, 10 from control; 15 female, 15 male).
* **Rats with complete data across tissues, outcomes, and baseline covariates (Sex, Baseline Weight, Baseline $\text{VO}_{2\text{max}}$, Baseline Fat %):** Exactly **30 rats**.
* Detailed sample-to-animal mapping for all 899 tissue samples has been exported to [motrpac_sample_mapping.csv](file:///c:/Users/LENOVO/Downloads/roomsplat-main/results/dataset_audit/motrpac_sample_mapping.csv).

---

## 5. Deliverable D: Model Feasibility Table

The research proposal outlined four prospective model families:
* **M1:** Baseline phenotype/covariates only.
* **M2:** Baseline phenotype/covariates + baseline skeletal-muscle expression.
* **M3:** Baseline phenotype/covariates + baseline adipose expression.
* **M4:** Baseline phenotype/covariates + baseline skeletal-muscle expression + baseline adipose expression.

### Evaluation Decision Matrix:

| Model | Original Prospective Formulation ($\Delta \text{Outcome}$) | Status | Justification & Root Cause | Adapted Formulation (Concurrent Association / Reverse Phenotyping) | Status |
| :--- | :--- | :---: | :--- | :--- | :---: |
| **M1** | Baseline Weight + Sex + Baseline $\text{VO}_{2\text{max}}$ $\rightarrow$ $\Delta \text{VO}_{2\text{max}}$ | **PASS** | Valid prospective design. Baseline covariates were measured prior to training, and outcomes ($\Delta \text{VO}_{2\text{max}}$, $\Delta \text{Fat}$) exist for $N=30$ animals. | Baseline Covariates $\rightarrow$ $\Delta \text{VO}_{2\text{max}}$ | **PASS** |
| **M2** | Baseline Covariates + **Baseline Muscle** $\rightarrow$ $\Delta \text{Outcome}$ | **FAIL** | **Baseline muscle tissue does not exist.** Muscle was collected only post-mortem at sacrifice. | Baseline Covariates + **Post-Training Muscle Expression** $\rightarrow$ $\Delta \text{VO}_{2\text{max}}$ | **PASS** (Explicitly framed as concurrent association) |
| **M3** | Baseline Covariates + **Baseline Adipose** $\rightarrow$ $\Delta \text{Outcome}$ | **FAIL** | **Baseline adipose tissue does not exist.** Adipose was collected only post-mortem at sacrifice. | Baseline Covariates + **Post-Training Adipose Expression** $\rightarrow$ $\Delta \text{VO}_{2\text{max}}$ | **PASS** (Explicitly framed as concurrent association) |
| **M4** | Baseline Covariates + **Baseline Muscle + Adipose** $\rightarrow$ $\Delta \text{Outcome}$ | **FAIL** | **Baseline tissues do not exist.** Cannot claim prospective prediction using terminal tissues. | Baseline Covariates + **Post-Training Muscle + Adipose Expression** $\rightarrow$ $\Delta \text{VO}_{2\text{max}}$ | **PASS** (Explicitly framed as concurrent association) |

---

## 6. Deliverable E: Research-Question Recommendation

Because baseline biopsies cannot be obtained in a terminal rodent study, the original prospective framing must be revised to prevent severe scientific misrepresentation.

### Recommended Revisions:

* **Original Working Title:**
  * *“Evaluating the Incremental Predictive Value of Skeletal Muscle and Adipose Tissue Transcriptomics for Predicting Exercise Adaptation Using Public Multi-Tissue Data.”*
* **Revised Scientifically Defensible Title:**
  * **“Multi-Tissue Molecular Signatures of Endurance Exercise Adaptation: Evaluating the Incremental Associative Value of Muscle and Adipose Transcriptomics for Aerobic and Adiposity Changes in the MoTrPAC Rat Cohort.”**
* **Revised Primary Research Question:**
  * *“Does combining post-training skeletal-muscle and adipose-tissue transcriptomic profiles provide incremental explanatory value for individual variation in exercise-induced aerobic capacity ($\Delta \text{VO}_{2\text{max}}$) and adiposity loss ($\Delta \text{\% Body Fat}$) beyond training duration, sex, and baseline physiological parameters?”*
* **Alternative Classification Objective (Highly Powered across all $N=50$ animals):**
  * *“Can paired muscle and adipose gene-expression profiles classify training duration exposure (1w, 2w, 4w, 8w vs. sedentary control) and identify tissue-specific versus shared gene modules reflecting exercise dose?”*

---

## 7. Deliverable F: Final Decision

### Decision: **CONDITIONAL GO**

#### Justification:
* **Why not a pure GO?**
  The original proposal assumed *prospective* prediction using *baseline* paired tissues to forecast future changes in *insulin sensitivity*. In reality, baseline tissues do not exist (tissues are terminal), and insulin sensitivity was not measured. Proceeding without explicitly altering the design would constitute data leakage and scientific fabrication.
* **Why not a NO-GO?**
  Unlike human datasets (where individual outcomes were withheld), MoTrPAC has **fully public, downloadable, individual-level data for all 50 rats** with verified sample barcodes, RNA-seq matrices, training durations, and pre/post physiological tests ($\text{VO}_{2\text{max}}$ and body composition). A rigorous, highly defensible machine-learning study can be conducted provided the study is explicitly framed as **concurrent multi-tissue regularized regression** ($N=30$) or **multi-tissue exercise-dose classification** ($N=50$).

---

## 8. Deliverable G: Reproducibility Plan

### Step 1: Data Acquisition (Zero Access Barriers)
Download the following files directly from GitHub raw endpoints (or via R script):
1. `PHENO.rda` $\rightarrow$ `data/motrpac/PHENO.rda`
2. `TRNSCRPT_META.rda` $\rightarrow$ `data/motrpac/TRNSCRPT_META.rda`
3. `TRNSCRPT_SKMGN_NORM_DATA.rda` $\rightarrow$ `data/motrpac/TRNSCRPT_SKMGN_NORM_DATA.rda` (Gastrocnemius)
4. `TRNSCRPT_SKMVL_NORM_DATA.rda` $\rightarrow$ `data/motrpac/TRNSCRPT_SKMVL_NORM_DATA.rda` (Vastus Lateralis)
5. `TRNSCRPT_WATSC_NORM_DATA.rda` $\rightarrow$ `data/motrpac/TRNSCRPT_WATSC_NORM_DATA.rda` (Subcutaneous White Adipose)

### Step 2: Cohort Filtering & Leakage-Safe Stratification
* Filter the dataset to the $N = 30$ animals with complete physiological change scores (`calculated.variables.vo2_max_change` and `calculated.variables.pct_body_fat_change`).
* Keep all tissue samples from the same animal strictly grouped together. The unit of splitting must be the animal (`BID` / `PID`), not the tissue vial.
* Use nested cross-validation (e.g., 5-fold outer cross-validation, 4-fold inner cross-validation) stratified by `sex` and `group` (`4w`, `8w`, `control`).

### Step 3: Within-Fold Feature Selection & Preprocessing
* Expression filtering: Retain top 1,000 variable genes within each tissue based strictly on the training fold.
* Standardize features (z-score) using parameters learned only on the training fold.
* Fit four regularized regression models (Elastic Net / Ridge / Lasso) on identical outer splits:
  * **M1:** Sex, Baseline Weight, Baseline $\text{VO}_{2\text{max}}$, Training Weeks ($N=30$).
  * **M2:** M1 + Gastrocnemius or Vastus Lateralis muscle expression.
  * **M3:** M1 + Subcutaneous White Adipose expression.
  * **M4:** M1 + Muscle expression + Adipose expression.

### Step 4: Rigorous Statistical Benchmarking & Negative Controls
* Assess held-out predictive accuracy using MAE, RMSE, and $R^2$.
* Perform permutation testing (1,000 label permutations) to establish empirical $p$-values and prevent false-positive claims in small-$N$ settings.
* Calculate gene-selection stability across folds to identify robust multi-tissue biomarkers of exercise response.
