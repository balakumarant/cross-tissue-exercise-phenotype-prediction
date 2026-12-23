# Quality Control Report: Animal and Sample Mapping (Phase B)

**Project:** Multi-Tissue Transcriptomic Associations with Exercise Adaptation in the MoTrPAC Rat Cohort  
**Date:** October 2026  
**Status:** VALIDATED / COMPLETED  
**Input Files:** `data/raw/PHENO.rda`, `data/raw/TRNSCRPT_META.rda`  
**Output Files:** `data/processed/sample_mapping_validated.csv` (899 rows)  

---

## 1. Executive Summary

This report establishes the verified sample-to-animal mapping across the Molecular Transducers of Physical Activity Consortium (MoTrPAC) adult rat endurance training study. 

Key validation outcomes:
1. **0 Duplicate Vials:** Every one of the 899 biospecimen vials (`viallabel`) in `TRNSCRPT_META` is globally unique.
2. **0 Duplicate Tissue Profiles:** For any given animal and tissue code, exactly one biospecimen vial was sequenced (no technical duplicates or repeat sequencing vials).
3. **50 Sequenced Animals:** Exactly 50 unique rats (Biobank ID `bid`, Participant ID `pid`) underwent RNA sequencing.
4. **100% Multi-Tissue Overlap:** All 50 sequenced rats possess complete transcriptomic profiling across the four primary tissues of interest:
   - Gastrocnemius skeletal muscle (`SKMGN`): 50 / 50 animals (100%)
   - Vastus lateralis skeletal muscle (`SKMVL`): 50 / 50 animals (100%)
   - Subcutaneous white adipose tissue (`WATSC`): 50 / 50 animals (100%)
   - Brown adipose tissue (`BAT`): 50 / 50 animals (100%)
5. **Outcome Stratification:**
   - **539 vials** (30 animals $\times$ ~18 tissues) correspond to the $N=30$ physiological outcome cohort (4-week trained, 8-week trained, and sedentary controls).
   - **360 vials** (20 animals $\times$ 18 tissues) correspond to early sacrifice cohorts (1-week and 2-week trained) whose tissues were harvested before intermediate/post-training exercise tests were scheduled.

---

## 2. Identifier Architecture and Discrepancy Resolution

MoTrPAC tracks specimens using three hierarchical identifiers:

| Identifier | Level | Format in Raw PHENO | Format in Raw TRNSCRPT_META | Harmonized Format | Description |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `bid` / `BID` | Animal | String (`"90020015402"`) | String (`"90020015402"`) | String | Biobank ID. Stable, unique animal identifier across all MoTrPAC data releases. |
| `pid` / `PID` | Animal | Integer (`10023259`) | Float (`10023259.0`) | String (`"10023259"`) | Participant ID. Internal subject tracking number. |
| `viallabel` | Specimen | String (`"90414015402"`) | String (`"90414015402"`) | String | Unique biospecimen aliquot barcode identifying specific tissue powder. |

### Discrepancy Log & Resolution
- **Data Type Mismatch in PID:** In `TRNSCRPT_META`, the `PID` column was imported with missing values in some non-sequenced assay rows and stored as floating point (`10023259.0`), whereas `PHENO` stored `pid` as integer (`10023259`). Linking purely by raw string `pid` caused mismatch errors.
- **Resolution:** All animal joins were anchored on Biobank ID `bid` / `BID`, which showed a flawless 50/50 exact string match. The `pid` was standardized to integer string format across all tables.

---

## 3. Specimen Uniqueness and Integrity Checks

| Quality Check | Target | Observed Value | Status |
| :--- | :--- | :--- | :--- |
| Unique `viallabel` count | 899 | 899 | PASS |
| Duplicate `viallabel` instances | 0 | 0 | PASS |
| Unique `bid` in RNA-seq metadata | 50 | 50 | PASS |
| All RNA-seq `bid` present in `PHENO` | 50 / 50 | 50 / 50 (100%) | PASS |
| Duplicate (`bid`, `tissue_code`) pairs | 0 | 0 | PASS |
| Primary muscle tissue distinction | `SKMGN` $\ne$ `SKMVL` | Strictly segregated | PASS |
| Primary adipose tissue distinction | `WATSC` $\ne$ `BAT` | Strictly segregated | PASS |

---

## 4. Cross-Tissue Overlap Matrix

The table below depicts the pairwise animal overlap for the four primary tissues analyzed in this study across all 50 sequenced rats:

| Tissue | SKMGN | SKMVL | WATSC | BAT | Total Sequenced | Complete Outcome ($N=30$) | Incomplete Outcome ($N=20$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **SKMGN** (Gastrocnemius) | **50** | 50 | 50 | 50 | 50 | 30 | 20 |
| **SKMVL** (Vastus Lateralis) | 50 | **50** | 50 | 50 | 50 | 30 | 20 |
| **WATSC** (Subcutaneous White Adipose) | 50 | 50 | **50** | 50 | 50 | 30 | 20 |
| **BAT** (Brown Adipose) | 50 | 50 | 50 | **50** | 50 | 30 | 20 |

All 50 animals possess paired profiles across all four tissues. There is zero missingness across tissues for any sequenced animal.

---

## 5. Complete Tissue Breakdown Across MoTrPAC Transcriptomics

The 899 total RNA-seq vials in `TRNSCRPT_META` span 19 distinct tissue types:

| Tissue Code | Tissue Description | Vials | Unique Animals | Males | Females | Complete Outcome Vials |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **SKMGN** | Gastrocnemius skeletal muscle | 50 | 50 | 25 | 25 | 30 |
| **SKMVL** | Vastus lateralis skeletal muscle | 50 | 50 | 25 | 25 | 30 |
| **WATSC** | Subcutaneous white adipose | 50 | 50 | 25 | 25 | 30 |
| **BAT** | Brown adipose tissue | 50 | 50 | 25 | 25 | 30 |
| **HEART** | Heart ventricles | 50 | 50 | 25 | 25 | 30 |
| **AORTA** | Thoracic aorta | 50 | 50 | 25 | 25 | 30 |
| **LIVER** | Liver | 50 | 50 | 25 | 25 | 30 |
| **KIDNEY** | Kidney | 50 | 50 | 25 | 25 | 30 |
| **LUNG** | Lung | 50 | 50 | 25 | 25 | 30 |
| **SPLEEN** | Spleen | 50 | 50 | 25 | 25 | 30 |
| **ADRNL** | Adrenal gland | 50 | 50 | 25 | 25 | 30 |
| **COLON** | Colon | 50 | 50 | 25 | 25 | 30 |
| **SMLINT** | Small intestine | 50 | 50 | 25 | 25 | 30 |
| **BLOOD** | Whole blood | 50 | 50 | 25 | 25 | 30 |
| **CORTEX** | Cerebral cortex | 50 | 50 | 25 | 25 | 30 |
| **HIPPOC** | Hippocampus | 50 | 50 | 25 | 25 | 30 |
| **HYPOTH** | Hypothalamus | 50 | 50 | 25 | 25 | 30 |
| **TESTES** | Testes (male specific) | 25 | 25 | 25 | 0 | 15 |
| **OVARY** | Ovaries (female specific) | 24 | 24 | 0 | 24 | 14 |
| **Total** | | **899** | **50** | **25** | **25** | **539** |

*(Note: One female rat lacked an ovary sample due to dissection/collection yield, leaving 24 ovary samples).*

---

## 6. Output Table Specification

The validated mapping table is saved at `data/processed/sample_mapping_validated.csv` with the following schema:
- `viallabel`: Biospecimen vial aliquot ID (String).
- `animal_bid`: Stable Biobank animal identifier (String).
- `animal_pid`: Participant identifier (String).
- `tissue_code`: Standard MoTrPAC tissue abbreviation (`SKMGN`, `SKMVL`, `WATSC`, `BAT`, etc.).
- `tissue_name_reported`: Descriptive tissue name from consortium metadata.
- `sex`: Biological sex (`male`, `female`).
- `training_group`: Experimental training duration (`control`, `1w`, `2w`, `4w`, `8w`).
- `intervention`: Training protocol (`endurance_training`, `sedentary`).
- `matching_status`: Validation flag (`VERIFIED_MATCHED_COMPLETE_OUTCOME` or `VERIFIED_MATCHED_INCOMPLETE_OUTCOME`).
