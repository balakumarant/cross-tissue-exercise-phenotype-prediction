# Materials and Methods & Reproducibility Protocol

**Manuscript Title**: Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Section**: Comprehensive Materials, Methods, and Algorithmic Specifications  
**Status**: Stage 8.1 Model Lock Compliant & Methodologically Verified  

---

## 1. Study Design and Consortium Provenance

Data for this investigation were generated under the auspices of the Molecular Transducers of Physical Activity Consortium (MoTrPAC), an extensive multi-institutional project supported by the National Institutes of Health Common Fund to characterize the molecular landscape of physical activity. 

The primary study population comprises young adult Fischer 344 inbred rats (*Rattus norvegicus*, strain F344/CDF, obtained from the National Institute on Aging colony). A total of 147 animals were enrolled and registered in the consortium phenotyping database at the primary experimental testing site (University of Iowa). Following standardized quarantine and environmental acclimation, rats were assigned to either sedentary control housing or progressive treadmill endurance exercise training regimens extending over 1, 2, 4, or 8 weeks.

Of the total consortium cohort, an official subset of $N=50$ animals was designated for comprehensive multi-tissue transcriptomic profiling via bulk RNA sequencing. This molecular cohort consisted of exactly 25 females and 25 males equally distributed across five experimental arms ($n=10$ animals per group; 5 females and 5 males per group):
1. Sedentary Control ($n=10$)
2. 1-Week Endurance Trained ($n=10$)
3. 2-Week Endurance Trained ($n=10$)
4. 4-Week Endurance Trained ($n=10$)
5. 8-Week Endurance Trained ($n=10$)

---

## 2. Animal Cohort Selection and Inclusion/Exclusion Criteria

To establish valid predictive relationships between baseline phenotypes, molecular profiles, and functional adaptation, unambiguous cohort eligibility criteria were enforced:

### Inclusion Criteria:
1. Adult Fischer 344 inbred strain with complete registration records in the MoTrPAC phenotypic database (`PHENO.rda`).
2. Enrollment in the endurance exercise training intervention.
3. Availability of complete, verified baseline (pre-intervention, Week 0) physiological measurements for both maximal oxygen uptake ($\text{VO}_{2\text{max}}$) and whole-body adiposity (% Body Fat).
4. Availability of complete, verified terminal (post-intervention) physiological measurements for the identical testing batteries.
5. Concurrent availability of high-quality bulk RNA-sequencing data across all four primary target tissue depots: gastrocnemius muscle, vastus lateralis muscle, subcutaneous white adipose tissue, and brown adipose tissue.

### Exclusion Criteria:
1. Animals sacrificed at early intermediate timepoints (1-week and 2-week endurance cohorts, $N=20$; 10 animals in 1-week, 10 animals in 2-week; 5 females and 5 males each). Under the MoTrPAC experimental protocol, these cohorts were programmed for early sacrifice on post-intervention days 7 and 14 to capture acute and subacute molecular signaling transients. Consequently, formal post-training maximal treadmill testing and body composition scans were not administered to these animals. Inclusion of these animals in predictive outcome modeling is mathematically precluded by the complete structural absence of follow-up physiological outcomes.
2. Technical library failure or missing expression data in any of the four designated tissue profiles (0 animals excluded; 100% paired tissue completeness was maintained).

Applying these rigorous criteria yielded an outcome-complete analytical modeling cohort of **$N=30$ animals** (10 Sedentary Controls, 10 4-Week Trained, and 10 8-Week Trained). This cohort represents a perfectly balanced $3 \times 2$ factorial block design comprising 15 females and 15 males, with exactly 5 animals per training-group $\times$ sex stratum.

---

## 3. Physiological Outcome Measurements and Testing Protocols

### 3.1 Maximal Oxygen Consumption ($\text{VO}_{2\text{max}}$)
Cardiorespiratory fitness was evaluated via indirect open-circuit calorimetry during an incremental graded treadmill exercise protocol to exhaustion. Acclimated animals ran on a motorized rodent treadmill enclosed within an airtight metabolic chamber. Oxygen consumption ($\text{VO}_2$) and carbon dioxide production ($\text{VCO}_2$) were continuously monitored using calibrated electrochemical gas analyzers. 

The testing protocol initiated at an initial treadmill velocity of $10$ m/min at a $0^\circ$ incline, with incremental speed advances of $2$ m/min every 2 minutes until reaching the maximal aerobic speed, followed by gradual incline increments ($2^\circ$ every 2 minutes) until volitional exhaustion. Exhaustion was defined as the point at which the animal spent greater than 5 consecutive seconds on the shock grid despite gentle mechanical prodding. $\text{VO}_{2\text{max}}$ was defined as the highest oxygen consumption plateau achieved, normalized to total body mass in milliliters per kilogram per minute (mL·kg⁻¹·min⁻¹). The primary aerobic outcome was defined as the absolute change:
$$\Delta\text{VO}_{2\text{max}} = \text{VO}_{2\text{max, post}} - \text{VO}_{2\text{max, pre}} \quad (\text{mL}\cdot\text{kg}^{-1}\cdot\text{min}^{-1})$$

### 3.2 Whole-Body Adiposity (% Body Fat)
Body composition was quantified non-invasively in unanesthetized rats using whole-body quantitative nuclear magnetic resonance (EchoMRI/NMR Whole Body Composition Analyzer). Total fat mass, lean mass, free water, and total water were determined in duplicate and averaged. Percentage body fat was computed as:
$$\text{Body Fat } (\%) = \left( \frac{\text{Fat Mass (g)}}{\text{Total Body Weight (g)}} \right) \times 100$$
The secondary adiposity outcome was defined as the absolute change in percentage points (% pts):
$$\Delta\%\text{ Body Fat} = \text{Body Fat}_{\text{post}} (\%) - \text{Body Fat}_{\text{pre}} (\%)$$

---

## 4. Tissue Harvesting and RNA-Sequencing Preprocessing

Terminal tissue biospecimens were harvested approximately 24 hours following the final exercise bout or sedentary control period to minimize acute exercise-induced transcription transients and capture sustained adaptations. Four primary metabolic and locomotor depots were isolated:
1. **SKMGN**: Gastrocnemius skeletal muscle (mixed fiber-type locomotor muscle).
2. **SKMVL**: Vastus lateralis skeletal muscle (predominantly fast-twitch glycolytic/oxidative muscle).
3. **WATSC**: Subcutaneous white adipose tissue (inguinal depot; energy storage and adipokine secretion).
4. **BAT**: Interscapular brown adipose tissue (thermogenic and non-shivering metabolic regulator).

Total RNA was extracted using standardized robotic column protocols, followed by library preparation using Illumina TruSeq Stranded mRNA protocols. Paired-end high-throughput sequencing ($2 \times 100$ bp or $2 \times 150$ bp) was executed on Illumina NovaSeq 6000 instruments to a target depth of $>30$ million paired reads per library.

Sequence reads were aligned to the *Rattus norvegicus* reference genome (mRatBN7.2 / Ensembl release) using STAR. Gene-level read counts were quantified from uniquely mapped alignments. Raw count matrices across all 120 biospecimens ($30 \text{ animals} \times 4 \text{ tissues}$) were filtered to retain protein-coding genes with detectable expression (defined as counts per million [CPM] $> 1.0$ in at least $20\%$ of samples within each tissue depot), yielding 13,774 robustly expressed genes per depot. Normalization factors were computed using the Trimmed Mean of M-values (TMM) method, and counts were converted to $\log_2$-transformed counts per million ($\log_2$-CPM) with an observational offset of $0.5$.

---

## 5. Predictive Modeling Architecture and Leakage Prevention

### 5.1 The Primary Physiological Benchmark (Model M1)
To rigorously evaluate whether high-dimensional molecular profiles contain predictive utility, a parsimonious physiological benchmark (Model M1) was formulated based exclusively on standard design and phenotypic factors:
- Training Group 4-Week indicator ($g_{\text{4w}} \in \{0, 1\}$)
- Training Group 8-Week indicator ($g_{\text{8w}} \in \{0, 1\}$; Sedentary Control serves as the reference class $g_{\text{4w}}=0, g_{\text{8w}}=0$)
- Biological Sex indicator ($s_{\text{male}} \in \{0, 1\}$; Female serves as the reference class $s_{\text{male}}=0$)
- Standardized Baseline Outcome ($b_{\text{baseline}}$: pre-training $\text{VO}_{2\text{max}}$ for $\Delta\text{VO}_{2\text{max}}$ modeling; pre-training % body fat for $\Delta\%$ body fat modeling).

The baseline physiological outcome was standardized to mean zero and unit variance strictly within each training fold:
$$\tilde{b}_{i} = \frac{b_i - \bar{b}_{\text{train}}}{s_{\text{train}}}$$
Dummy variables ($g_{\text{4w}}, g_{\text{8w}}, s_{\text{male}}$) were preserved as unstandardized binary indicators ($0/1$).

Model M1 was estimated via regularized $\ell_2$ regression (Ridge regression):
$$\min_{\boldsymbol{\beta}} \sum_{i \in \text{Train}} \left( y_i - \beta_0 - \sum_{j=1}^p x_{ij} \beta_j \right)^2 + \alpha \sum_{j=1}^p \beta_j^2$$
Under the authoritative Stage 8.1 Model Lock, Model M1 uses a fixed regularization parameter of $\alpha = 1.0$ with a fitted intercept (`fit_intercept=True`).

### 5.2 Strict Leakage-Free Repeated Cross-Validation Scheme
Model generalization was evaluated using 20 repeated runs of 5-fold stratified cross-validation (yielding exactly 100 outer test folds). 
- In each fold, 24 animals ($80\%$) were utilized for model training, and 6 holdout animals ($20\%$) were reserved strictly for out-of-fold testing.
- Stratification was enforced across the joint Cartesian product of training group and sex (`stratum = training_group + '_' + sex`), ensuring that each test fold contained exactly 1 animal from each of the 6 mutually exclusive experimental cells (1 Control Female, 1 Control Male, 1 4w Female, 1 4w Male, 1 8w Female, 1 8w Male).
- All data preprocessing—including continuous covariate standardization, principal component analysis (PCA), singular value decomposition, and feature selection—was computed strictly on the 24 training animals in each fold and subsequently applied out-of-sample to the 6 test animals. At no point was holdout test information accessible during feature extraction, scaling, or parameter estimation.
- Identical cross-validation fold partitions were utilized across all candidate model comparisons using 20 canonical random seeds: `[42, 101, 202, 303, 404, 505, 606, 707, 808, 909, 111, 222, 333, 444, 555, 666, 777, 888, 999, 1234]`.

---

## 6. Transcriptomic Model Formulations and Dimensionality Reduction

To test whether terminal transcriptomic profiles provide incremental predictive value beyond the physiological benchmark, transcriptomic feature representations were engineered and added to Model M1:

### 6.1 Single-Tissue PCA Models (Models M2a, M2b, M3a, M3b)
For each tissue depot, principal component analysis was performed on the training fold expression matrix $\mathbf{Z}_{\text{train}} \in \mathbb{R}^{24 \times 13,774}$. The top two principal components (explaining the largest fractions of transcriptional variance) were extracted:
$$\mathbf{PC}_{\text{train}} = \mathbf{Z}_{\text{train}} \mathbf{V}_2$$
Holdout test samples were projected using the training loading matrix: $\mathbf{PC}_{\text{test}} = \mathbf{Z}_{\text{test}} \mathbf{V}_2$.
- **Model M2a (SKMGN)**: M1 covariates + Gastrocnemius PC1 and PC2 (6 total features).
- **Model M2b (SKMVL)**: M1 covariates + Vastus lateralis PC1 and PC2 (6 total features).
- **Model M3a (WATSC)**: M1 covariates + Subcutaneous white fat PC1 and PC2 (6 total features).
- **Model M3b (BAT)**: M1 covariates + Brown adipose PC1 and PC2 (6 total features).

### 6.2 Paired Multi-Tissue Models (Models M4a–M4d)
Paired multi-tissue models concatenated the top two principal components from two complementary depots:
- **Model M4a (SKMGN + WATSC)**: M1 + Gastrocnemius (2 PCs) + White Fat (2 PCs) (8 total features).
- **Model M4b (SKMVL + WATSC)**: M1 + Vastus lateralis (2 PCs) + White Fat (2 PCs) (8 total features).
- **Model M4c (SKMGN + BAT)**: M1 + Gastrocnemius (2 PCs) + Brown Fat (2 PCs) (8 total features).
- **Model M4d (SKMVL + BAT)**: M1 + Vastus lateralis (2 PCs) + Brown Fat (2 PCs) (8 total features).

### 6.3 High-Dimensional Sparse Penalization and Latent Factor Alternatives
To ensure negative predictive findings were not an artifact of PCA projection, alternative feature reduction approaches were systematically evaluated:
1. **Direct ElasticNet Regression**: Simultaneous estimation of all 13,774 gene features alongside M1 covariates with $\ell_1/\ell_2$ penalties ($\alpha = 0.5, \ell_1 \text{ ratio} = 0.7$).
2. **Partial Least Squares (PLS) Regression**: Supervised latent component extraction (`Tx_PLS_Tuned`), where components were derived from the covariance between training gene expression matrices and the training outcome vector.

---

## 7. Statistical Performance Evaluation and Hypothesis Testing

### 7.1 Cross-Validation Performance Metrics
Performance was evaluated using root mean squared error ($\text{RMSE}$), coefficient of determination ($R^2$), and Pearson correlation ($r$):
$$\text{RMSE} = \sqrt{ \frac{1}{N} \sum_{i=1}^N (y_i - \hat{y}_i)^2 }$$
$$R^2 = 1 - \frac{\sum_{i=1}^N (y_i - \hat{y}_i)^2}{\sum_{i=1}^N (y_i - \bar{y})^2}$$
Metrics were computed via two rigorous reporting protocols:
1. **Repeat-Mean Protocol**: Metrics were computed separately within each of the 20 CV repetitions (over $N=30$ pooled test predictions) and reported as mean $\pm$ standard deviation across the 20 repeats.
2. **Pooled Consensus Protocol**: For each animal $i$, predictions were averaged across the 20 repetitions ($\bar{\hat{y}}_i = \frac{1}{20} \sum_{r=1}^{20} \hat{y}_{i, r}$), and final metrics were calculated on the resulting $N=30$ consensus vector.

### 7.2 Animal-Level Paired Hypothesis Tests
To determine whether candidate models statistically outperformed Model M1, animal-level paired Student's $t$-tests ($N=30$ pairs, $\text{df}=29$) were executed on both Mean Squared Error (MSE) and Mean Absolute Error (MAE):
$$d_{\text{MSE}, i} = \frac{1}{20} \sum_{r=1}^{20} (y_i - \hat{y}_{i, r}^{(\text{M1})})^2 - \frac{1}{20} \sum_{r=1}^{20} (y_i - \hat{y}_{i, r}^{(\text{cand})})^2$$
$$d_{\text{MAE}, i} = \frac{1}{20} \sum_{r=1}^{20} |y_i - \hat{y}_{i, r}^{(\text{M1})}| - \frac{1}{20} \sum_{r=1}^{20} |y_i - \hat{y}_{i, r}^{(\text{cand})}|$$
To avoid distribution assumptions, two-tailed non-parametric Wilcoxon signed-rank tests were performed on the paired animal error differences.

### 7.3 Nadeau–Bengio Corrected Resampled $t$-Test
Because cross-validation test folds share training data and violate the independence assumption of standard $t$-tests, the corrected resampled $t$-test formulated by Nadeau and Bengio was applied across the 100 outer folds:
$$t_{\text{corrected}} = \frac{\frac{1}{K} \sum_{k=1}^K e_k}{\sqrt{ \left( \frac{1}{K} + \frac{n_{\text{test}}}{n_{\text{train}}} \right) S_e^2 }}$$
where $K=100$ folds, $n_{\text{test}}=6$, $n_{\text{train}}=24$, and $S_e^2$ is the sample variance of the fold error differences $e_k$.

---

## 8. Model Conditioning and Numerical Diagnostics

To verify numerical stability in small-sample linear models, the conditioning of the Model M1 design matrix $\mathbf{X} \in \mathbb{R}^{30 \times 5}$ was audited via Singular Value Decomposition:
$$\mathbf{X} = \mathbf{U} \boldsymbol{\Sigma} \mathbf{V}^T$$
The matrix condition number was calculated as the ratio of maximal to minimal singular values: $\kappa = \sigma_{\max} / \sigma_{\min}$. Collinearity was assessed by computing Variance Inflation Factors (VIF) for all predictors:
$$\text{VIF}_j = \frac{1}{1 - R_j^2}$$
where $R_j^2$ is the coefficient of determination from regressing predictor $j$ on the remaining covariates.

---

## 9. Computational Environment and Software Reproducibility

All analyses were executed in a fully controlled, version-locked Python environment (Python 3.13.1) utilizing open-source scientific packages: `numpy` (v2.2.1), `scipy` (v1.14.1), `pandas` (v2.2.3), and `scikit-learn` (v1.6.0). The complete software environment, random seed sequences, and execution manifests are recorded in machine-readable JSON format (`execution_manifest.json`, `software_environment.json`) to guarantee 100% deterministic bit-level reproducibility.
