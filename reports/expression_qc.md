# Quality Control Report: RNA-Seq Expression Data (Phase E & F)

**Project:** Multi-Tissue Transcriptomic Associations with Exercise Adaptation in the MoTrPAC Rat Cohort  
**Date:** October 2026  
**Status:** VALIDATED / COMPLETED  
**Input Files:**  
- `data/raw/TRNSCRPT_SKMGN_NORM_DATA.rda`, `data/raw/TRNSCRPT_SKMGN_RAW_COUNTS.rda`  
- `data/raw/TRNSCRPT_SKMVL_NORM_DATA.rda`, `data/raw/TRNSCRPT_SKMVL_RAW_COUNTS.rda`  
- `data/raw/TRNSCRPT_WATSC_NORM_DATA.rda`, `data/raw/TRNSCRPT_WATSC_RAW_COUNTS.rda`  
- `data/raw/TRNSCRPT_BAT_NORM_DATA.rda`, `data/raw/TRNSCRPT_BAT_RAW_COUNTS.rda`  
**Output Files:** `data/processed/expression_sample_manifest.csv` and tissue-specific Parquet / compressed CSV matrices.  

---

## 1. Expression Processing Overview

The MoTrPAC adult rat training multi-tissue transcriptomics dataset provides both raw integer read counts and filtered, normalized expression matrices for each tissue. 

In this pipeline:
1. Every raw count matrix and normalized matrix was parsed and validated directly from official MoTrPAC `.rda` data objects.
2. Biospecimen vial labels (`viallabel`) were mapped to stable animal Biobank IDs (`bid`).
3. Animal-indexed gene expression matrices were formatted such that rows represent unique animals ($N=50$) and columns represent validated Ensembl gene IDs (`ENSRNOG...`).
4. Gastrocnemius (`SKMGN`) and Vastus Lateralis (`SKMVL`) skeletal muscles were strictly isolated and treated as separate biological tissues.
5. Subcutaneous White Adipose (`WATSC`) and Brown Adipose (`BAT`) were strictly isolated.

---

## 2. Multi-Tissue Quality Control Metrics

The table below summarizes the technical QC parameters across all four primary target tissues:

| Metric | SKMGN (Gastrocnemius) | SKMVL (Vastus Lateralis) | WATSC (Subcutaneous White Adipose) | BAT (Brown Adipose) |
| :--- | :---: | :---: | :---: | :---: |
| **Tissue Category** | Skeletal Muscle | Skeletal Muscle | White Adipose Tissue | Brown Adipose Tissue |
| **Specimen Description** | Gastrocnemius Powder | Vastus Lateralis Powder | Subcutaneous Adipose Powder | Brown Adipose Powder |
| **Total Animals Profiled** | 50 / 50 (100%) | 50 / 50 (100%) | 50 / 50 (100%) | 50 / 50 (100%) |
| **Eligible Animals ($N=30$)** | 30 / 30 (100%) | 30 / 30 (100%) | 30 / 30 (100%) | 30 / 30 (100%) |
| **Total Raw Genes** | 32,883 | 32,883 | 32,883 | 32,883 |
| **Raw Count Zero Fraction** | 51.05% | 52.17% | 46.09% | 53.35% |
| **Mean Raw Library Size** | 24,668,656 reads | 23,516,611 reads | 25,386,387 reads | 28,802,530 reads |
| **Filtered Expressed Genes** | 13,774 | 13,973 | 16,764 | 16,154 |
| **Consortium Filtering Loss** | 58.11% removed | 57.51% removed | 49.02% removed | 50.87% removed |
| **Normalized Expression Unit** | $\log_2(\text{CPM})$ | $\log_2(\text{CPM})$ | $\log_2(\text{CPM})$ | $\log_2(\text{CPM})$ |
| **Normalized Min Value** | -3.623 | -3.555 | -3.677 | -3.860 |
| **Normalized Max Value** | +16.748 | +16.749 | +17.693 | +17.363 |
| **Processed Parquet File** | `SKMGN_normalized_expression.parquet` | `SKMVL_normalized_expression.parquet` | `WATSC_normalized_expression.parquet` | `BAT_normalized_expression.parquet` |
| **Processed CSV.GZ File** | `SKMGN_normalized_expression.csv.gz` | `SKMVL_normalized_expression.csv.gz` | `WATSC_normalized_expression.csv.gz` | `BAT_normalized_expression.csv.gz` |

---

## 3. Methodological Details: Normalization & Filtering

### Filtering Methodology
Raw sequencing libraries contain 32,883 annotated rat genomic features (Rnor_6.0 / Ensembl). The MoTrPAC consortium applied a standardized quality and expression threshold:
- A gene was retained if and only if it exhibited $\ge 0.5$ counts per million (CPM) in at least the minimum number of samples corresponding to the smallest experimental group ($n=5$).
- Non-expressed transcripts, pseudogenes, and low-abundance read artifacts were filtered out before normalization.
- Adipose tissues (`WATSC`: 16,764; `BAT`: 16,154) express approximately 2,500 to 3,000 more distinct genes than skeletal muscles (`SKMGN`: 13,774; `SKMVL`: 13,973), which is biologically consistent with the complex cellular diversity (adipocytes, pre-adipocytes, endothelial cells, immune cells, stromavascular fraction) present in fat depots relative to mature myofibers.

### Normalization Methodology
- **TMM Normalization:** Trimmed Mean of M-values (TMM) scaling factors were computed using `edgeR` to correct for composition and library size differences.
- **Voom Transformation:** Precision weights and log-transformed counts per million ($\log_2(\text{CPM})$) were calculated via `limma::voom`.
- The resulting distributions are continuous, symmetric, variance-stabilized, and well-behaved for downstream linear, penalized, or multivariate modeling.

---

## 4. Preservation of Biological Distinctions

### SKMGN vs SKMVL Muscle Separation
Although both tissues are hindlimb skeletal muscles, they possess distinctly different fiber-type compositions, recruitment kinematics, and metabolic profiles:
- `SKMGN` (Gastrocnemius): Mixed fast-twitch glycolytic and oxidative fibers, primarily recruited during high-speed running.
- `SKMVL` (Vastus Lateralis): Predominantly deep mixed oxidative postural and propulsive knee extensor.
- In this pipeline, `SKMGN` and `SKMVL` are stored in separate matrices and will be evaluated both independently and in comparative model blocks. They are never merged or averaged together.

### WATSC vs BAT Adipose Separation
- `WATSC` (Subcutaneous White Adipose): Primary lipid storage depot with endocrine metabolic signaling (leptin, adiponectin).
- `BAT` (Interscapular Brown Adipose): Thermogenic, highly vascularized, UCP1-dense uncoupling tissue.
- Stored and evaluated as distinct adipose representations.

---

## 5. Expression Manifest Summary

The manifest file `data/processed/expression_sample_manifest.csv` provides complete audit traceability connecting raw `.rda` inputs to processed Parquet / CSV artifacts. All hashes and paths are cataloged in `logs/raw_file_checksums.txt`.
