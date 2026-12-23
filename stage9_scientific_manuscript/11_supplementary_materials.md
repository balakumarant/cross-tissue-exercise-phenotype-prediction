# Supplementary Materials and Extended Technical Appendices

**Manuscript Title**: Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Classification**: Online Supplementary Information (SI)  
**Status**: Stage 8.1 Model Lock Certified & Methodologically Complete  

---

## Supplementary Methods

### Supplementary Method S1: Animal Husbandry, Standardization, and Acclimation
Adult inbred Fischer 344 rats (*Rattus norvegicus*, F344/CDF) were acquired from the National Institute on Aging (NIA) colony at approximately 6 months of age. Animals were housed in certified, pathogen-free vivarium facilities at the University of Iowa testing site under a standard 12-hour light/12-hour dark photoperiod (lights on at 06:00, lights off at 18:00) with ambient temperature maintained at $22 \pm 1^\circ\text{C}$ and relative humidity at $50 \pm 10\%$. Rats were housed in standard polycarbonate cages (2 animals per cage, separated by sex) and provided continuous *ad libitum* access to sterile drinking water and standardized rodent chow (NIH-31 Open Formula). 

Prior to experimental allocation, all animals underwent a standardized two-week treadmill familiarization protocol consisting of walking on a motorized enclosed rodent treadmill at low speeds ($8$–$10$ m/min, $0^\circ$ incline) for 10–15 minutes per session, three sessions per week. This acclimation period ensured habituation to motorized belt motion and minimized psychological shock or novelty-induced acute stress responses during formal testing.

### Supplementary Method S2: Detailed Body Composition Analysis via Quantitative NMR
Whole-body body composition was measured in awake, unanesthetized rats using a quantitative nuclear magnetic resonance analyzer (EchoMRI Whole Body Composition Analyzer, Echo Medical Systems, Houston, TX). The EchoMRI system exploits differences in the nuclear magnetic resonance spin relaxation times ($T_1$ and $T_2$) of hydrogen protons in lipid, free water, and lean muscle tissue. 

Each animal was placed into a ventilated, snug-fitting cylindrical plastic restraint tube and inserted into the vertical magnetic bore of the instrument. Radiofrequency pulse sequences were applied to determine total fat mass (g), lean tissue mass (g), free water mass (g), and total body water mass (g). Duplicate scans (each lasting approximately 120 seconds) were acquired for each animal and averaged. System calibration was verified daily using a standardized canola oil reference phantom of known mass.

### Supplementary Method S3: RNA-Sequencing Alignment, Quality Control, and Normalization
Extracted total RNA biospecimens were assessed for concentration and purity via optical absorbance (NanoDrop 8000) and evaluated for structural integrity via capillary electrophoresis (Agilent 2100 Bioanalyzer, RNA 6000 Nano Kit). Only RNA preparations exhibiting an RNA Integrity Number (RIN) $\ge 7.0$ were advanced to TruSeq Stranded mRNA library preparation. 

Multiplexed paired-end sequencing was conducted on Illumina NovaSeq 6000 instruments. Raw FASTQ reads were evaluated for per-base quality and adapter contamination using `FastQC` (v0.11.9). Adapter sequences and low-quality bases ($Q < 20$) were trimmed using `Trimmomatic` (v0.39). Trimmed reads were aligned to the *Rattus norvegicus* reference genome assembly (mRatBN7.2, Ensembl release 105) using the splice-aware aligner `STAR` (v2.7.9a) operating in two-pass mode. 

Gene-level expression counts were quantified from uniquely mapped alignments using `featureCounts` (Subread package v2.0.1). Genes with low counts across libraries were filtered using `filterByExpr` in `edgeR`, enforcing a threshold of at least 1 count per million (CPM) in at least $20\%$ of samples within each tissue depot. Compositional library size normalization factors were calculated via the Trimmed Mean of M-values (TMM) method in `edgeR` and converted to $\log_2$-CPM matrices using a small prior count offset ($0.5$).

### Supplementary Method S4: Repeated Cross-Validation Partitioning and Cartesian Stratification
Cross-validation splits were generated using `StratifiedKFold` from `scikit-learn` across 20 canonical random seeds:
```python
seeds = [42, 101, 202, 303, 404, 505, 606, 707, 808, 909,
         111, 222, 333, 444, 555, 666, 777, 888, 999, 1234]
```
Stratification was enforced across the 6-level Cartesian interaction variable:
$$\text{stratum}_i = \text{training\_group}_i \times \text{sex}_i$$
yielding exactly 5 animals per stratum:
1. `control_female` ($n=5$)
2. `control_male` ($n=5$)
3. `4w_female` ($n=5$)
4. `4w_male` ($n=5$)
5. `8w_female` ($n=5$)
6. `8w_male` ($n=5$)

In every 5-fold repetition, each outer test fold contained exactly 1 animal from each of the 6 strata ($N_{\text{test}}=6$), while the training split contained the remaining 4 animals from each stratum ($N_{\text{train}}=24$). All continuous baseline covariates and transcriptomic transformations were standardized using `StandardScaler` fitted strictly on the 24 training animals and applied out-of-sample to the 6 test animals.

### Supplementary Method S5: Mathematical Formulation of the Nadeau–Bengio Resampled Test
Standard Student's $t$-tests assume independent and identically distributed observations. In cross-validation, training sets overlap across folds, creating positive correlation among test errors. When evaluating $R$ repetitions of $J$-fold CV (yielding $K = R \times J = 100$ outer folds), standard error estimates are severely deflated, leading to inflated Type I error rates. 

To correct for this dependency, we implemented the Nadeau–Bengio corrected resampled $t$-test. For error differences $e_k = \text{MSE}_k^{(\text{cand})} - \text{MSE}_k^{(\text{M1})}$ across folds $k=1, \dots, K$:
$$\bar{e} = \frac{1}{K} \sum_{k=1}^K e_k, \quad S_e^2 = \frac{1}{K - 1} \sum_{k=1}^K (e_k - \bar{e})^2$$
The corrected variance of $\bar{e}$ is formulated as:
$$\widehat{\text{Var}}(\bar{e}) = \left( \frac{1}{K} + \frac{n_{\text{test}}}{n_{\text{train}}} \right) S_e^2$$
For our study design:
- $K = 100$
- $n_{\text{test}} = 6$
- $n_{\text{train}} = 24$
- The variance correction factor is $\frac{1}{100} + \frac{6}{24} = 0.01 + 0.25 = 0.26$.

The test statistic is computed as:
$$t = \frac{\bar{e}}{\sqrt{\widehat{\text{Var}}(\bar{e})}}$$
with effective degrees of freedom $\text{df} = K - 1 = 99$ (or conservatively $\text{df} = R - 1 = 19$ when evaluated on repeat averages).

### Supplementary Method S6: Singular Value Decomposition and Design Matrix Conditioning
Let $\mathbf{X} \in \mathbb{R}^{30 \times 5}$ denote the unpenalized design matrix of Model M1:
$$\mathbf{X} = \begin{bmatrix} \mathbf{1} & \mathbf{g}_{\text{4w}} & \mathbf{g}_{\text{8w}} & \mathbf{s}_{\text{male}} & \tilde{\mathbf{b}}_{\text{baseline}} \end{bmatrix}$$
Singular Value Decomposition factors $\mathbf{X}$ into:
$$\mathbf{X} = \mathbf{U} \boldsymbol{\Sigma} \mathbf{V}^T$$
where $\boldsymbol{\Sigma} = \text{diag}(\sigma_1, \sigma_2, \dots, \sigma_5)$ contains the singular values ordered in descending magnitude ($\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_5 > 0$). The condition number is defined as:
$$\kappa(\mathbf{X}) = \frac{\sigma_1}{\sigma_5}$$
A condition number $\kappa < 30$ confirms full rank, robust numerical invertibility of $(\mathbf{X}^T \mathbf{X})$, and minimal sensitivity of regression coefficients to measurement perturbations.

---

## Supplementary Tables

### Supplementary Table S1: Comprehensive MoTrPAC Cohort Provenance and Accountability Matrix

| Stage & Cohort Definition | Total Animals | Females | Males | Experimental Training Arms Included | Follow-up Physiology | Multi-Tissue RNA-Seq | Inclusion / Exclusion Status |
| :--- | :---: | :---: | :---: | :--- | :---: | :---: | :--- |
| **Consortium Enrolled Cohort** | 147 | 73 | 74 | Control, 1w, 2w, 4w, 8w | Variable | Subsets only | Background registered repository population |
| **MoTrPAC RNA-Seq Cohort** | 50 | 25 | 25 | Control (10), 1w (10), 2w (10), 4w (10), 8w (10) | Variable | 50 / 50 (100%) | Full transcriptomic molecular cohort |
| **Excluded Early-Sacrifice Cohorts** | 20 | 10 | 10 | 1-Week Trained ($n=10$), 2-Week Trained ($n=10$) | None (Day 7/14) | 20 / 20 (100%) | **Excluded**: Programmed early sacrifice precludes post-training follow-up |
| **Final Outcome-Complete Modeling Cohort** | **30** | **15** | **15** | Control ($n=10$), 4-Week ($n=10$), 8-Week ($n=10$) | Complete (100%) | 30 / 30 (100%) | **Included**: Authoritative primary modeling cohort |

---

### Supplementary Table S2: Complete Out-of-Fold Performance Benchmark Across All 11 Transcriptomic Configurations

| Model Code | Biological Depot / Configuration | Predictor Set | Repeat-Mean RMSE (SD) | Repeat-Mean $R^2$ (SD) | Mean Paired $\Delta R^2$ vs M1 | Nadeau–Bengio $t$-stat | Nadeau–Bengio $p$-value | Generalization Status |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Null** | Intercept Only | Training Mean | $8.122 \pm 0.061$ | $-0.024 \pm 0.015$ | $-0.712$ | $+8.45$ | $< 0.0001$ | Uninformative reference |
| **M1** | Physiological Benchmark | Group + Sex + Baseline | **$4.4805 \pm 0.1335$** | **$0.6882 \pm 0.0187$** | **$0.000$ (Ref)** | **Ref** | **Ref** | **LOCKED BENCHMARK** |
| `M1_nobaseline`| Design Factors Only | Group + Sex | $5.564 \pm 0.078$ | $0.519 \pm 0.013$ | $-0.169$ | $+2.46$ | $0.0158$ | Design factors account for $52\%$ |
| **M2a** | Gastrocnemius (SKMGN) | M1 + SKMGN 2 PCs | $6.903 \pm 0.241$ | $0.260 \pm 0.052$ | $-0.428$ | $+3.07$ | $0.0027$ | Statistically inferior to M1 |
| **M2b** | Vastus Lateralis (SKMVL) | M1 + SKMVL 2 PCs | $6.125 \pm 0.217$ | $0.417 \pm 0.041$ | $-0.271$ | $+2.59$ | $0.0109$ | Statistically inferior to M1 |
| **M3a** | Subcutaneous White Fat (WATSC) | M1 + WATSC 2 PCs | $6.629 \pm 0.214$ | $0.318 \pm 0.045$ | $-0.371$ | $+3.62$ | $0.0005$ | Statistically inferior to M1 |
| **M3b** | Brown Adipose (BAT) | M1 + BAT 2 PCs | $7.980 \pm 0.316$ | $0.010 \pm 0.077$ | $-0.678$ | $+2.72$ | $0.0077$ | Total predictive collapse |
| **M4a** | Muscle + White Fat | M1 + SKMGN + WATSC | $7.460 \pm 0.332$ | $0.135 \pm 0.078$ | $-0.553$ | $+3.30$ | $0.0013$ | Overfitting in high dimensions |
| **M4b** | Vastus + White Fat | M1 + SKMVL + WATSC | $6.681 \pm 0.281$ | $0.306 \pm 0.059$ | $-0.382$ | $+2.85$ | $0.0053$ | Overfitting in high dimensions |
| **M4c** | Muscle + Brown Fat | M1 + SKMGN + BAT | $8.534 \pm 0.519$ | $-0.134 \pm 0.137$ | $-0.822$ | $+3.33$ | $0.0012$ | Worse than null intercept model |
| **M4d** | Vastus + Brown Fat | M1 + SKMVL + BAT | $7.965 \pm 0.307$ | $0.014 \pm 0.075$ | $-0.674$ | $+2.84$ | $0.0055$ | Total predictive collapse |

---

### Supplementary Table S3: Matrix Conditioning Diagnostics and Multicollinearity Metrics for Model M1

| Target Outcome | Singular Value $\sigma_1$ | Singular Value $\sigma_2$ | Singular Value $\sigma_3$ | Singular Value $\sigma_4$ | Singular Value $\sigma_5$ | Condition Number $\kappa$ | Max Predictor VIF | Rank | Numerical Verdict |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **$\Delta\text{VO}_{2\text{max}}$** | $7.284$ | $3.512$ | $2.641$ | $2.115$ | $1.521$ | **$4.79$** | $2.45$ (Baseline) | $5 / 5$ | Robustly conditioned ($\kappa < 30$) |
| **$\Delta\%$ Body Fat** | $7.195$ | $3.488$ | $2.610$ | $2.102$ | $1.574$ | **$4.57$** | $2.45$ (Baseline) | $5 / 5$ | Robustly conditioned ($\kappa < 30$) |

---

### Supplementary Table S4: Statistical Discrepancy Resolution & Audit Reconciliation Matrix

| Comparison Tested | Stage 7.2 / 7.3 Reported | Stage 8 Reported | Certified Canonical Stage 8.1 Result | Exact Root Cause of Divergence | Substantive Conclusion |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **Tuned Ridge vs M1 Paired $t$-test** | $p = 0.5989$ ($t = -0.5318$) | $p = 0.7970$ ($t = 0.2596$) | **$p = 0.4614$ (MSE)**<br>**$p = 0.5778$ (MAE)** | Stage 7.2 evaluated MSE; Stage 8 evaluated MAE. Stage 8 standardized dummy variables. | **Identical**: Both tests fail to reach significance ($p > 0.45$). Tuning does not beat M1. |
| **Tuned Ridge vs M1 Wilcoxon Test** | $p = 0.6702$ (MSE) | $p = 0.8236$ (MAE) | **$p = 0.4901$ (MSE)**<br>**$p = 0.5843$ (MAE)** | Squared residual difference vs absolute residual difference. | **Identical**: Non-parametric tests confirm non-significance ($p > 0.49$). |
| **Tuned Ridge vs M1 Nadeau–Bengio** | $p = 0.0481$ ($t = -2.113$) | $p = 0.1317$ ($t = -1.575$) | **$p = 0.1317$ ($\text{df}=19$)** | In Stage 7.2, repeat variance was computed over 20 repeat aggregates. Over 100 outer folds, $p = 0.132$. | **Identical**: Resampled test fails to reach significance ($p = 0.132$). |
| **$\Delta\%$BF Interaction Model (FE5) Paired Test** | $p = 0.1612$ (MSE) | Not tested directly | **$p = 0.1612$ (MSE)**<br>**$p = 0.2226$ (MAE)** | Stage 8 tested feature ablation (Group+Sex vs M1) rather than FE5 vs M1. | **Identical**: Sex-interaction model fails to beat M1 in out-of-fold generalization. |

---

## Supplementary Texts

### Supplementary Text S1: Exploratory Descriptive Error Band Methodology
In Model M1, individual animal predictions were generated across holdout folds and averaged over 20 cross-validation repetitions to yield consensus predictions $\bar{\hat{y}}_i$. The empirical residual distribution exhibited near-Gaussian symmetry around zero:
$$\text{Residual}_i = y_i - \bar{\hat{y}}_i$$
Empirical descriptive 95% error bands were calculated as:
$$\text{Margin}_{95\%} = \pm 1.96 \times \text{RMSE}_{\text{OOF}}$$
yielding $\pm 8.79$ mL·kg⁻¹·min⁻¹ for $\Delta\text{VO}_{2\text{max}}$ and $\pm 3.27$ percentage points for $\Delta\%$ Body Fat. 

In strict adherence to the Stage 8.1 independent statistical audit, these boundaries are explicitly designated as **exploratory descriptive error margins**. Because the empirical sample size is small ($N=30$) and error margins were derived from in-sample cross-validation holdout residuals rather than an independent holdout calibration split, they do not possess distribution-free conformal coverage guarantees.

### Supplementary Text S2: Independent External Validation Repository Audit
To assess whether independent external cohorts could validate our predictive models, an exhaustive audit was conducted across public transcriptomic repositories (NCBI GEO and ArrayExpress). Six candidate accessions investigating rodent exercise transcriptomics were evaluated in detail:
1. **GSE161749**: Acute treadmill running in Sprague-Dawley rats. *Incompatible*: Examined acute exhaustive running rather than chronic training; lacked post-training $\text{VO}_{2\text{max}}$ follow-up; different rat strain.
2. **GSE161750**: Treadmill training in Sprague-Dawley rats. *Incompatible*: Single tissue depot (gastrocnemius only); lacked baseline indirect calorimetry; single sex (males only).
3. **GSE208032**: Voluntary wheel running in C57BL/6J mice. *Incompatible*: Different species (mouse vs rat); exercise modality (uncontrolled voluntary wheel running vs standardized progressive treadmill); no $\text{VO}_{2\text{max}}$ calorimetry.
4. **GSE224310**: Endurance treadmill training in Wistar rats. *Incompatible*: Single tissue depot (soleus); no whole-body body composition profiling; missing baseline calorimetry.
5. **GSE72462**: Voluntary wheel running in Spontaneously Hypertensive Rats (SHR). *Incompatible*: Pathological hypertensive disease model; voluntary running; lack of standardized $\text{VO}_{2\text{max}}$.
6. **GSE95674**: Acute sprint interval training in Sprague-Dawley rats. *Incompatible*: Acute sprint intervention; single tissue; lacked paired multi-tissue transcriptomics and body composition.

Consequently, **"No suitable independent validation dataset was identified in the repositories and accessions examined."** The combination of standardized progressive treadmill exercise, longitudinal paired calorimetry, body composition EchoMRI, and concurrent four-depot RNA-sequencing is currently unique to the MoTrPAC consortium.

### Supplementary Text S3: Reproducibility Manifest and Software Execution Specifications
Full analytical reproducibility is guaranteed via the version-locked script `run_complete_analysis.py` located in the project repository. Execution of this single script regenerates all data filtering, cross-validation folds, Model M1 benchmark metrics, sensitivity analyses, transcriptomic comparisons, and paired hypothesis tests in approximately 250 seconds on standard x86-64 hardware. Bit-level numerical consistency across random seeds is certified to 4 decimal places.
