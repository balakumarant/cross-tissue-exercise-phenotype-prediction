# MoTrPAC Rat Transcriptomics & Exercise Adaptation Pipeline (Stage 2)

## Overview

This repository directory contains reproducible bioinformatics and data preparation pipelines for Stage 2 of the project:  
**“Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort”**

The pipeline audits raw `.rda` data files from the Molecular Transducers of Physical Activity Consortium (MoTrPAC) adult rat 6-month endurance training study, validates animal and biospecimen aliquot tracking, independently recalculates physiological outcome changes, constructs a balanced analysis cohort ($N=30$), and outputs animal-indexed gene expression matrices for four primary tissues (`SKMGN`, `SKMVL`, `WATSC`, `BAT`).

---

## Directory Structure

```
├── data/
│   ├── raw/                             # Immutable raw RData files downloaded from MoTrPAC
│   │   ├── PHENO.rda                    # Animal physiological data & test batteries
│   │   ├── TRNSCRPT_META.rda            # RNA-seq biospecimen tracking metadata
│   │   ├── TRNSCRPT_SKMGN_NORM_DATA.rda # Gastrocnemius normalized log2(CPM)
│   │   ├── TRNSCRPT_SKMGN_RAW_COUNTS.rda# Gastrocnemius raw integer read counts
│   │   ├── TRNSCRPT_SKMVL_NORM_DATA.rda # Vastus lateralis normalized log2(CPM)
│   │   ├── TRNSCRPT_SKMVL_RAW_COUNTS.rda# Vastus lateralis raw integer read counts
│   │   ├── TRNSCRPT_WATSC_NORM_DATA.rda # Subcutaneous white adipose normalized log2(CPM)
│   │   ├── TRNSCRPT_WATSC_RAW_COUNTS.rda# Subcutaneous white adipose raw read counts
│   │   ├── TRNSCRPT_BAT_NORM_DATA.rda   # Brown adipose normalized log2(CPM)
│   │   └── TRNSCRPT_BAT_RAW_COUNTS.rda  # Brown adipose raw read counts
│   │
│   └── processed/                       # Curated, validated, analysis-ready tables & matrices
│       ├── sample_mapping_validated.csv # 899 vials mapped to 50 animals
│       ├── phenotype_validated.csv      # 50 animals with verified physiological variables
│       ├── analysis_cohort.csv          # 50 animals with eligibility & exclusion flags
│       ├── expression_sample_manifest.csv # Multi-tissue expression technical metadata
│       ├── SKMGN_normalized_expression.parquet (and .csv.gz)
│       ├── SKMGN_raw_counts.parquet
│       ├── SKMVL_normalized_expression.parquet (and .csv.gz)
│       ├── SKMVL_raw_counts.parquet
│       ├── WATSC_normalized_expression.parquet (and .csv.gz)
│       ├── WATSC_raw_counts.parquet
│       ├── BAT_normalized_expression.parquet (and .csv.gz)
│       └── BAT_raw_counts.parquet
│
├── reports/                             # Comprehensive audit and QC markdown reports
│   ├── stage2_data_validation_report.md # Master Stage 2 synthesis & Decision Gate (PASS)
│   ├── sample_mapping_qc.md             # Specimen aliquot & animal mapping QC
│   ├── phenotype_qc.md                  # Physiological outcome distributions & discrepancy audit
│   ├── cohort_flow.md                   # Flowchart and attrition tables (147 -> 50 -> 30)
│   ├── expression_qc.md                 # Multi-tissue RNA-seq QC, library sizes, zero fractions
│   └── future_analysis_plan.md          # Protocol for M1-M4 models, nested CV & stability
│
├── scripts/                             # Executable pipeline and validation scripts
│   ├── stage2_download_raw.py           # Automated retrieval of raw MoTrPAC data files
│   ├── stage2_validate_all.py           # Master Phase B-F parsing, validation & export pipeline
│   ├── install_rdata_pure.py            # Pure-Python extraction utility for rdata package
│   └── install_xarray.py                # Pure-Python extraction utility for xarray package
│
├── lib/                                 # Pure-Python dependency wheels (rdata, xarray)
└── logs/                                # Execution transcripts and SHA-256 checksum logs
    └── raw_file_checksums.txt           # Cryptographic integrity hashes
```

---

## Environment & Dependencies

- **Operating System:** Cross-platform (Windows, Linux, macOS)
- **Python Version:** 3.10+ (tested on Python 3.13)
- **Core Dependencies:**
  - `pandas` ($\ge 2.0.0$)
  - `numpy` ($\ge 1.24.0$)
  - `pyarrow` ($\ge 14.0.0$)
  - `rdata` ($\ge 1.1.0$)
  - `xarray` ($\ge 2026.0.0$)

*Note: In environments where terminal package managers (`pip.exe`) are constrained by administrative or application control policies, `rdata` and `xarray` can be extracted directly using the bundled pure-Python scripts `scripts/install_rdata_pure.py` and `scripts/install_xarray.py`.*

---

## Raw Input Files & Cryptographic SHA-256 Checksums

| File Path | Size (Bytes) | SHA-256 Checksum |
| :--- | :---: | :--- |
| `data/raw/PHENO.rda` | 177,157 | `5bf5f00e442aec6950dce8ba5ba35cb3d3ef3e2713e96cb997227e7493022925` |
| `data/raw/TRNSCRPT_META.rda` | 96,976 | `cdf6782ceeff18fe3d9761e1a725aa80965e553c3a55ead08c5bbdae52c300d1` |
| `data/raw/TRNSCRPT_SKMGN_NORM_DATA.rda` | 1,486,436 | `3bf8274d47101c51aaae928923a1a5b4f650170a442750e32aa784fdb76bdf20` |
| `data/raw/TRNSCRPT_SKMGN_RAW_COUNTS.rda` | 1,037,648 | `3f237efae9df200028e3b39ea3ba07c0879667ea64be10e14db83556ae5bbf7b` |
| `data/raw/TRNSCRPT_SKMVL_NORM_DATA.rda` | 1,493,136 | `a45c71a33719b48c69eeef1f9f257a027961b9bf927b9525e94fbf2a0b16260c` |
| `data/raw/TRNSCRPT_SKMVL_RAW_COUNTS.rda` | 1,048,812 | `d1b7d5bead600570ddb299e195ecff877f6b986cf33c7069796035a78c1ef9e3` |
| `data/raw/TRNSCRPT_WATSC_NORM_DATA.rda` | 1,867,756 | `2467d5ce82fe7a6839352e6981cfab08eb76e55c0c978915b4972ff0a3a7c645` |
| `data/raw/TRNSCRPT_WATSC_RAW_COUNTS.rda` | 1,319,644 | `9622d1b82d43cb8d2c0ba2045ab52445cbfcb892d242634d0b17b2b800632b35` |
| `data/raw/TRNSCRPT_BAT_NORM_DATA.rda` | 1,699,356 | `863f6834b6e568f547c162cf065f4c4146a7dd19616c7cb6c8c4df2768565b90` |
| `data/raw/TRNSCRPT_BAT_RAW_COUNTS.rda` | 1,276,260 | `04bfcfc39a8c7921c5b8b93557e4e16d47b5ae17a8efdb24e3dbff061dfc7dd8` |

---

## Reproduction Commands

To reproduce the complete Stage 2 data preparation and validation workflow:

### Step 1: Download Raw Consortium Files
```bash
python scripts/stage2_download_raw.py
```
*Retrieves all 10 raw `.rda` data files from official MoTrPAC repositories directly into `data/raw/` and verifies checksums.*

### Step 2: Validate Data & Generate Processed Matrices
```bash
python scripts/stage2_validate_all.py
```
*Parses all raw RData structures, audits specimen-to-animal links, verifies mathematical equivalence of calculated vs reported physiological outcomes, constructs the $N=30$ eligible cohort, and exports animal-indexed Parquet and CSV.GZ matrices for all four tissues.*

---

## Verification Summary

1. **Mapping:** 899 biospecimen vials $\rightarrow$ 50 unique animals $\rightarrow$ 0 duplicates.
2. **Multi-Tissue Overlap:** 50/50 rats have paired profiles across `SKMGN`, `SKMVL`, `WATSC`, and `BAT`.
3. **Outcome Discrepancy:** Maximum absolute difference between independently calculated change scores ($\text{Post} - \text{Pre}$) and consortium reported change scores is $< 10^{-14}$ (exact match).
4. **Analysis Cohort:** Exactly 30 rats (15 females, 15 males; 10 control, 10 4w, 10 8w) have complete follow-up physiology and are eligible for M1, M2, M3, and M4 exploratory association modeling.
