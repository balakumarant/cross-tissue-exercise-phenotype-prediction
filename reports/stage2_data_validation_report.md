# Master Quality Control & Data Validation Report (Stage 2)

**Study Title:** Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Consortium & Study Accession:** MoTrPAC Adult Rat 6-Month Endurance Training Study (`MotrpacRatTraining6mo`)  
**Stage:** Stage 2 — Data Preparation, Validation and Quality Control  
**Date:** October 2026  
**Final Decision Gate:** **PASS (Approved for Exploratory Association Modeling)**  

---

## 1. Executive Summary

This report delivers the comprehensive Stage 2 data preparation, audit, and quality-control validation for the Molecular Transducers of Physical Activity Consortium (MoTrPAC) adult rat endurance-training cohort.

In accordance with strict computational biology standards:
1. **Zero Machine Learning Execution:** No machine-learning models were trained, no outcome-driven feature selection was conducted, and no predictive performance claims are made in this stage.
2. **Raw Data Provenance & Integrity:** All raw `.rda` data files (phenotype registry, transcriptomics metadata, and raw/normalized expression matrices for 4 primary tissues) were downloaded directly from official MoTrPAC repositories, verified against SHA-256 cryptographic checksums, and preserved unedited in `data/raw/`.
3. **Flawless Animal & Specimen Tracking:**
   - 899 biospecimen vials in `TRNSCRPT_META` were audited. Exactly 0 duplicate vials and 0 duplicate animal-tissue profiles were found.
   - All 50 RNA-sequenced rats (25 females, 25 males) were mapped to stable animal Biobank IDs (`bid`).
   - Multi-tissue completeness across the 4 primary tissues (`SKMGN`, `SKMVL`, `WATSC`, `BAT`) is **100% (50/50 rats)**.
4. **Outcome Mathematical Validation:**
   - Primary outcome: $\Delta \text{VO}_{2\text{max}}$ (Change in peak oxygen consumption, $mL \cdot kg^{-1} \cdot min^{-1}$).
   - Secondary outcome: $\Delta \text{\% Body Fat}$ (Change in percentage body fat via EchoMRI).
   - Independent re-calculations against raw pre- and post-intervention measurements yielded **exact mathematical identity** with consortium-reported change scores (maximum absolute discrepancy $< 10^{-14}$).
5. **Final Analysis Cohort ($N=30$):**
   - Exactly 30 rats (15 females, 15 males) completed both baseline and follow-up physiological testing (10 in 4-week training, 10 in 8-week training, 10 in sedentary controls).
   - Exactly 20 rats (1-week and 2-week cohorts) were sacrificed at days 7 and 14 before follow-up exercise tests were scheduled, and are strictly excluded from outcome modeling.
6. **Delivery of Validated Processed Assets:**
   - Validated sample mapping: `data/processed/sample_mapping_validated.csv` (899 rows)
   - Validated animal phenotypes: `data/processed/phenotype_validated.csv` (50 rows)
   - Cohort eligibility flags: `data/processed/analysis_cohort.csv` (50 rows)
   - Expression manifest: `data/processed/expression_sample_manifest.csv`
   - Animal-indexed expression matrices in Parquet and `.csv.gz` for all 4 tissues.

---

## 2. Raw File Inventory and Cryptographic Provenance

All files were retrieved from the official MoTrPAC Data Hub repository (`https://motrpac-data.org/` / Google Cloud Storage repository `gs://motrpac-rat-training-6mo/`):

| File Name | Assay / Purpose | Format | Size (Bytes) | SHA-256 Checksum |
| :--- | :--- | :---: | :---: | :--- |
| `PHENO.rda` | Animal phenotype, physiological outcomes, timestamps | R Data | 177,157 | `5bf5f00e442aec6950dce8ba5ba35cb3d3ef3e2713e96cb997227e7493022925` |
| `TRNSCRPT_META.rda` | Transcriptomics biospecimen metadata | R Data | 96,976 | `cdf6782ceeff18fe3d9761e1a725aa80965e553c3a55ead08c5bbdae52c300d1` |
| `TRNSCRPT_SKMGN_NORM_DATA.rda`| Gastrocnemius normalized $\log_2(\text{CPM})$ | R Data | 1,486,436 | `3bf8274d47101c51aaae928923a1a5b4f650170a442750e32aa784fdb76bdf20` |
| `TRNSCRPT_SKMGN_RAW_COUNTS.rda`| Gastrocnemius raw integer read counts | R Data | 1,037,648 | `3f237efae9df200028e3b39ea3ba07c0879667ea64be10e14db83556ae5bbf7b` |
| `TRNSCRPT_SKMVL_NORM_DATA.rda`| Vastus Lateralis normalized $\log_2(\text{CPM})$ | R Data | 1,493,136 | `a45c71a33719b48c69eeef1f9f257a027961b9bf927b9525e94fbf2a0b16260c` |
| `TRNSCRPT_SKMVL_RAW_COUNTS.rda`| Vastus Lateralis raw integer read counts | R Data | 1,048,812 | `d1b7d5bead600570ddb299e195ecff877f6b986cf33c7069796035a78c1ef9e3` |
| `TRNSCRPT_WATSC_NORM_DATA.rda`| Subcutaneous White Adipose normalized $\log_2(\text{CPM})$ | R Data | 1,867,756 | `2467d5ce82fe7a6839352e6981cfab08eb76e55c0c978915b4972ff0a3a7c645` |
| `TRNSCRPT_WATSC_RAW_COUNTS.rda`| Subcutaneous White Adipose raw read counts | R Data | 1,319,644 | `9622d1b82d43cb8d2c0ba2045ab52445cbfcb892d242634d0b17b2b800632b35` |
| `TRNSCRPT_BAT_NORM_DATA.rda`| Brown Adipose normalized $\log_2(\text{CPM})$ | R Data | 1,699,356 | `863f6834b6e568f547c162cf065f4c4146a7dd19616c7cb6c8c4df2768565b90` |
| `TRNSCRPT_BAT_RAW_COUNTS.rda`| Brown Adipose raw read counts | R Data | 1,276,260 | `04bfcfc39a8c7921c5b8b93557e4e16d47b5ae17a8efdb24e3dbff061dfc7dd8` |

All raw files are archived without alteration in `data/raw/` and recorded in `logs/raw_file_checksums.txt`.

---

## 3. Animal and Sample Mapping Verification

Cross-table linkage between `TRNSCRPT_META` and `PHENO` was verified at both biospecimen aliquot and animal levels:
- **Total Aliquots Audited:** 899 vials spanning 19 tissue types.
- **Unique Vial Check:** 899 unique vial labels; exactly 0 duplicates.
- **Animal Linkage:** 50 unique rats identified by Biobank ID (`bid`). All 50 match unambiguously between phenotype records and transcriptomics metadata.
- **Primary Target Tissue Completeness:**
  - Gastrocnemius (`SKMGN`): 50 / 50 (100%)
  - Vastus Lateralis (`SKMVL`): 50 / 50 (100%)
  - Subcutaneous White Adipose (`WATSC`): 50 / 50 (100%)
  - Brown Adipose (`BAT`): 50 / 50 (100%)
- **Cross-Tissue Matrix:** Pairwise overlap is exactly 50 for every combination of these four tissues. Zero animals have missing tissue data.

---

## 4. Phenotypic and Outcome Verification

### Mathematical Audit of Outcome Derivations
Independent recalculation of change scores from raw test metrics across all follow-up animals:
- $\Delta \text{VO}_{2\text{max}} = \text{vo2\_max\_2} - \text{vo2\_max\_1}$  
  $\max |\Delta_{\text{calc}} - \Delta_{\text{rep}}| = 9.77 \times 10^{-15} \, mL/kg/min$ (**PASS**)
- $\Delta \text{\% Body Fat} = \text{nmr\_fat\_2} - \text{nmr\_fat\_1}$  
  $\max |\Delta_{\text{calc}} - \Delta_{\text{rep}}| = 1.11 \times 10^{-15} \, \%$ (**PASS**)
- $\Delta \text{\% Lean Mass} = \text{nmr\_lean\_2} - \text{nmr\_lean\_1}$  
  $\max |\Delta_{\text{calc}} - \Delta_{\text{rep}}| = 5.77 \times 10^{-15} \, \%$ (**PASS**)
- $\Delta \text{Blood Lactate} = \text{blactate\_end\_2}_{\text{post}} - \text{blactate\_end\_2}_{\text{pre}}$  
  $\max |\Delta_{\text{calc}} - \Delta_{\text{rep}}| = 1.78 \times 10^{-15} \, mmol/L$ (**PASS**)

### Physiological Trends in the $N=30$ Analysis Cohort
- **Sedentary Controls ($N=10$):** Displayed a deconditioning response over the 8-week period: $\Delta \text{VO}_{2\text{max}} = -4.90 \pm 7.14 \, mL/kg/min$; $\Delta \text{\% Fat} = +1.89 \pm 1.62\%$.
- **4-Week Trained ($N=10$):** Moderate adaptation: $\Delta \text{VO}_{2\text{max}} = +2.56 \pm 2.15 \, mL/kg/min$; $\Delta \text{\% Fat} = -0.96 \pm 1.73\%$.
- **8-Week Trained ($N=10$):** Strong adaptation: $\Delta \text{VO}_{2\text{max}} = +10.58 \pm 5.11 \, mL/kg/min$; $\Delta \text{\% Fat} = -2.51 \pm 3.00\%$.
- **Biological Sex Differences:** Males are heavier ($320.91 \pm 24.25\,g$ vs $174.31 \pm 9.78\,g$) and exhibit lower mass-normalized baseline VO₂max ($63.16 \pm 4.70$ vs $73.92 \pm 4.69 \, mL/kg/min$). Sex and baseline weight must be included as mandatory baseline covariates.

---

## 5. Expression Data Processing & Quality Control

| Parameter | SKMGN | SKMVL | WATSC | BAT |
| :--- | :---: | :---: | :---: | :---: |
| Tissue Name | Gastrocnemius Muscle | Vastus Lateralis Muscle | Subcutaneous White Adipose | Brown Adipose |
| Raw Genes Annotated | 32,883 | 32,883 | 32,883 | 32,883 |
| Filtered Expressed Genes | 13,774 | 13,973 | 16,764 | 16,154 |
| Zero-Count Proportion | 51.05% | 52.17% | 46.09% | 53.35% |
| Mean Raw Sequencing Depth | 24.67M reads | 23.52M reads | 25.39M reads | 28.80M reads |
| Expression Metric | $\log_2(\text{CPM})$ | $\log_2(\text{CPM})$ | $\log_2(\text{CPM})$ | $\log_2(\text{CPM})$ |
| Expression Min / Max | -3.623 / 16.748 | -3.555 / 16.749 | -3.677 / 17.693 | -3.860 / 17.363 |
| Missing Expression Values | 0 | 0 | 0 | 0 |
| Separation Policy | Strictly isolated | Strictly isolated | Strictly isolated | Strictly isolated |

---

## 6. Model Eligibility and Cohort Allocation

Eligibility for the planned four-tier modeling framework is evaluated as follows:

| Model Tier | Predictors | Eligible Animals | Rationale / Exclusions |
| :--- | :--- | :---: | :--- |
| **Model 1 (M1)** | Clinical/Phenotypic Covariates Only (`sex`, `baseline_weight`, `training_group`) | **30** | Exactly 30 animals have complete follow-up outcomes ($\Delta \text{VO}_{2\text{max}}$ and $\Delta \text{\% Fat}$). 20 early sacrifice animals excluded. |
| **Model 2 (M2)** | M1 + Skeletal Muscle (`SKMGN` or `SKMVL`) | **30** | All 30 outcome animals have complete muscle RNA-seq. |
| **Model 3 (M3)** | M1 + Adipose Tissue (`WATSC` or `BAT`) | **30** | All 30 outcome animals have complete adipose RNA-seq. |
| **Model 4 (M4)** | M1 + Paired Muscle + Adipose | **30** | All 30 outcome animals have complete paired multi-tissue RNA-seq across both muscle and adipose depots. |

---

## 7. Risk Assessment and Study Limitations

1. **Terminal Tissue Collection (Absence of Baseline Biopsies):**
   - *Risk:* In small animal studies with terminal sacrifice protocols, internal organs cannot be biopsied prior to training. Therefore, gene expression reflects the terminal molecular state (48 hours after last exercise bout) rather than pre-intervention baseline potential.
   - *Mitigation:* The study is strictly designated as an **exploratory concurrent association study**, investigating how post-training multi-tissue states reflect physiological adaptation.
2. **Small Cohort Size ($N=30$):**
   - *Risk:* $P \gg N$ leads to extreme risk of overfitting and unstable feature selection.
   - *Mitigation:* Strict use of regularized regression (ElasticNet, Lasso), latent projection (PLSR), repeated stratified K-fold cross-validation (50 repeats of 5-fold CV), permutation testing (1,000 iterations), and feature selection stability metrics (Jaccard / Kuncheva index).
3. **Absence of 4-Week Sedentary Controls:**
   - *Risk:* Control animals were sacrificed at week 8; no 4-week sedentary control subgroup exists.
   - *Mitigation:* Training group and duration are explicitly controlled in covariate blocks.

---

## 8. Final Decision Gate Recommendation

### **Decision: PASS**

### Justification:
1. **Public Availability Verified:** All required phenotype records, metadata tables, raw count matrices, and normalized expression files are publicly accessible and downloaded without restriction.
2. **Specimen-to-Animal Linkage Verified:** Flawless 1:1 mapping across 50 sequenced rats and 899 biospecimen aliquots, with 0 duplicates and 100% complete overlap across all 4 primary tissues.
3. **Outcome Integrity Verified:** 100% mathematical match between raw test values and reported physiological changes across all 30 follow-up animals.
4. **Analysis Cohort Established:** Exactly 30 animals are fully eligible for all four model tiers (M1, M2, M3, M4), with balanced representation across sex (15 female, 15 male) and training group (10 control, 10 4w, 10 8w).
5. **No ML Prematurely Executed:** Modeling protocol is fully articulated in `reports/future_analysis_plan.md` while adhering strictly to Stage 2 boundaries.

The pipeline is fully approved to proceed to downstream statistical modeling in subsequent stages.
