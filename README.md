\# Multi-Tissue Transcriptomic Associations with Exercise Adaptation



An exploratory computational study investigating whether terminal multi-tissue gene-expression profiles provide incremental predictive information about exercise-associated changes in aerobic capacity and adiposity in the MoTrPAC Fischer 344 rat cohort.



\## Overview



This project evaluates the predictive contribution of skeletal muscle and adipose tissue transcriptomic data beyond a physiological benchmark.



The analysis focuses on two outcomes:



\- Change in maximal oxygen uptake (ΔVO₂max).

\- Change in body-fat percentage.



The central research question is whether terminal post-training transcriptomic measurements improve out-of-fold prediction beyond baseline physiological characteristics, sex, and exercise-training group.



\## Study design



The study uses a cohort of 30 Fischer 344 rats, distributed across three groups:



\- Control

\- 4-week exercise training

\- 8-week exercise training



Four tissue transcriptomic datasets are investigated:



| Tissue | Abbreviation |

|---|---|

| Gastrocnemius muscle | SKMGN |

| Vastus lateralis muscle | SKMVL |

| Subcutaneous white adipose tissue | WATSC |

| Brown adipose tissue | BAT |



The analysis combines physiological phenotypes, training-group information, sex, and terminal gene-expression measurements.



\## Computational methodology



The project includes:



1\. Cohort validation and phenotype preparation.

2\. Transcriptomic data preparation and tissue-level analysis.

3\. Physiological benchmark model development.

4\. Transcriptomic model comparisons.

5\. Repeated cross-validation and sensitivity analyses.

6\. Robustness assessment and independent result auditing.

7\. Manuscript preparation and scientific reporting.



The primary physiological benchmark uses Ridge regression with an alpha value of 1.0.



Model evaluation uses 20 repetitions of stratified five-fold cross-validation. Preprocessing and feature selection are performed within training folds to reduce information leakage.



\## Primary benchmark results



The locked physiological benchmark produced the following results:



| Outcome | RMSE (mean ± SD) | Cross-validated R² |

|---|---:|---:|

| ΔVO₂max | 4.4805 ± 0.1335 | 0.6882 |

| Change in body fat | 1.6668 ± 0.0381 | 0.6393 |



These results provide the reference against which transcriptomic models are evaluated.



\## Main research finding



The tested terminal post-training transcriptomic feature representations did not demonstrate incremental out-of-fold predictive value beyond the physiological benchmark in this N=30 cohort.



This finding concerns predictive performance under the evaluated study design. It does not establish that exercise-associated transcriptomic changes are biologically unimportant.



\## Repository structure



The repository contains the analysis stages, supporting scripts, validation outputs, figures, and manuscript materials.



Key directories include:



\- `data/` — study data and processed analysis inputs, subject to applicable data-access and redistribution conditions.

\- `scripts/` — data preparation and analysis scripts.

\- `figures/` — research figures.

\- `stage3\_1\_audit/` — early analytical audit materials.

\- `stage4\_manuscript/` to `stage7\_3\_final\_manuscript\_harmonisation/` — manuscript development and validation stages.

\- `stage8\_full\_model\_completion/` — transcriptomic comparisons and robustness analysis.

\- `stage8\_1\_final\_independent\_audit/` — independent methodological and statistical audits.

\- `stage9\_scientific\_manuscript/` — consolidated manuscript and supplementary materials.



\## Reproducibility



The repository retains analysis scripts, model outputs, validation records, and supplementary materials to support methodological transparency.



Reproduction may require access to the original study datasets and the appropriate software dependencies. Dataset access and redistribution are subject to the original data providers' terms.



The corrected robustness analysis is available at:



`stage8\_full

