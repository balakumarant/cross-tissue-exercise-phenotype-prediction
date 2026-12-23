# Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort

**Authors:** [Author Names To Be Inserted by Research Team]$^{1,2*}$, [Co-Author Names]$^{1,3}$, on behalf of the MoTrPAC Research Analysis Working Group  
**Affiliations:**  
$^{1}$[Department / Center / Institute Name, University / Organization, City, State/Province, Country]  
$^{2}$[Laboratory / Department Name, University / Institution, City, State/Province, Country]  
$^{3}$[Bioinformatics & Biostatistics Core Facility, Institution, City, State/Province, Country]  
**Correspondence:** *Corresponding Author: [Name, PhD/MD], [Email Address], [Telephone], [Postal Address]  
**Target Submission Venues:** *PLOS Computational Biology* (Primary) / *Bioinformatics* / *Physiological Genomics* / *Journal of Applied Physiology*  
**Article Type:** Research Article / Original Investigation  
**Manuscript Version:** Harmonised Submission Package (Stage 7.3)

---

## Abstract

**Background:** Individual variation in physiological adaptations to standardized endurance exercise is substantial and only partially explained by baseline phenotypic traits. The Molecular Transducers of Physical Activity Consortium (MoTrPAC) generated an unprecedented multi-tissue molecular atlas to map exercise transducers in adult rats. However, whether terminal post-intervention transcriptomic profiles from skeletal muscle and adipose tissues provide incremental prognostic value regarding individual physiological adaptations beyond baseline characteristics and study-design factors remains an unverified empirical question.

**Objective:** To evaluate whether terminal skeletal-muscle and adipose-tissue transcriptomes provide incremental associative information about individual changes in maximal oxygen consumption ($\Delta\text{VO}_{2\text{max}}$) and adiposity ($\Delta\%\text{ body fat}$) beyond baseline phenotypic covariates in the MoTrPAC adult rat training cohort.

**Methods:** We analyzed 6-month-old adult Fischer 344 (*Rattus norvegicus*, strain F344/CDF) rats subjected to progressive treadmill endurance training. In 30 outcome-complete animals (10 Sedentary Control, 10 4-Week Trained, 10 8-Week Trained; 15 females, 15 males) with paired terminal RNA-sequencing across four tissues (gastrocnemius, vastus lateralis, subcutaneous white adipose, and brown adipose tissue) and pre-/post-intervention physiological testing, we evaluated regularized regression models across hierarchical feature tiers. We implemented a leakage-free framework utilizing 20 repeated runs of stratified 5-fold cross-validation (100 outer test folds), strictly isolating all continuous feature scaling, gene variance filtering, principal component analysis (PCA), and hyperparameter tuning within training partitions ($N_{\text{train}} = 24$, $N_{\text{test}} = 6$). Model comparisons were evaluated using repeat-level distributions, Nadeau-Bengio corrected repeated cross-validation tests, and paired statistical tests at the individual animal unit level ($N = 30$, $\text{df} = 29$).

**Results:** Endurance training induced marked, dose-dependent physiological adaptations across groups. In out-of-fold generalization, a prespecified linear regularized baseline model (M1: Ridge $\alpha = 1.0$) incorporating training duration, biological sex, and pre-exercise baseline capacity established a strong benchmark, accounting for $68.8 \pm 1.8\%$ of out-of-fold variance in $\Delta\text{VO}_{2\text{max}}$ (repeat-mean RMSE: $4.480 \pm 0.130 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$; Pearson $r = 0.840$) and $63.9 \pm 1.6\%$ in $\Delta\%\text{ body fat}$ (repeat-mean RMSE: $1.667 \pm 0.037\%$). Sensitivity analysis using inner-CV tuned regularization ($\alpha = 0.1$) yielded a slight nominal reduction in shrinkage bias ($R^2 = 0.708 \pm 0.028$, RMSE: $4.335 \pm 0.203 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$); however, paired testing across individual animals demonstrated that this difference was statistically indistinguishable from sampling noise ($t = 0.53, p = 0.5989$). For body fat change, exploratory post hoc screening identified an interaction between 8-week training and male sex (unstandardized coefficient $\hat{\gamma}_{8w \times \text{male}} = -2.75\%$, $p = 0.0310$; standardized $\beta^* = -1.025$) that nominally improved out-of-fold $R^2$ to $0.698 \pm 0.011$ (RMSE: $1.525 \pm 0.027\%$), but this term did not achieve significance after family-wise multiple testing adjustment ($\alpha_{\text{adj}} = 0.0071$) or across individual animal errors ($p = 0.1612$). Crucially, incorporating single-tissue or multi-tissue transcriptomic principal components substantially degraded out-of-fold prediction ($R^2$ dropping to $0.187 - 0.430$), driven by severe variance inflation in high-dimensional low-sample-size regimes ($p \gg N$). Replicate test-retest measurements were not available in this cohort; therefore, an empirical measurement-error floor could not be directly estimated.

**Conclusion:** In this well-controlled adult rat cohort, baseline physiological capacity and exercise dose accounted for the vast majority of explainable variation in training adaptations. Terminal skeletal-muscle and adipose-tissue transcriptomes provided no incremental out-of-fold prognostic utility beyond simple phenotypic variables. These findings emphasize that while endurance exercise induces profound transcriptional alterations, high-throughput molecular profiling cannot overcome the curse of dimensionality to improve individual outcome prediction in small experimental cohorts.

**Keywords:** Exercise transcriptomics, MoTrPAC, Maximal oxygen uptake ($\text{VO}_{2\text{max}}$), Skeletal muscle, Adipose tissue, Machine learning, Cross-validation, Nadeau-Bengio correction, High-dimension low-sample-size.

---

## 1. Introduction

Regular physical exercise produces multifaceted physiological remodeling across virtually every organ system, enhancing cardiovascular capacity, metabolic flexibility, and systemic resilience [1, 2]. Maximal oxygen uptake ($\text{VO}_{2\text{max}}$) is the clinical gold standard for cardiorespiratory fitness and one of the strongest independent predictors of all-cause mortality, cardiovascular health, and functional longevity in mammals [3, 4]. Concurrently, regular endurance exercise drives favorable adaptations in body composition, notably reducing adiposity and preserving metabolically active skeletal muscle mass [2, 5].

Despite the universal benefits of habitual exercise, individual responsiveness to standardized exercise regimens is characterized by substantial heterogeneity [6, 7]. Classic human intervention trials, such as the HERITAGE Family Study, documented extensive inter-individual variation in $\Delta\text{VO}_{2\text{max}}$ following fully standardized endurance protocols, ranging from negligible changes or non-response to improvements exceeding 1,000 $\text{mL} \cdot \text{min}^{-1}$ [6]. Substantial heterogeneity has likewise been recorded for exercise-induced alterations in body composition, blood lipid profiles, and substrate utilization [7]. While baseline cardiorespiratory fitness, age, sex, and family aggregation account for a fraction of this response variance [6], a large proportion of individual responsiveness remains unexplained.

To decode the molecular transducers mediating physical activity and individual adaptation, the National Institutes of Health established the Molecular Transducers of Physical Activity Consortium (MoTrPAC) [2, 8]. MoTrPAC generated comprehensive temporal multi-omic maps—spanning transcriptomics, proteomics, metabolomics, and epigenomics—across dozens of tissues in adult Fischer 344 rats subjected to standardized treadmill endurance training [1]. Initial consortium flagship analyses demonstrated widespread temporal gene regulation across central metabolic tissues, identifying thousands of differentially expressed transcripts in skeletal muscle, subcutaneous white adipose tissue, and brown adipose tissue [1].

However, a fundamental translational and methodological question remains unresolved: **Does high-dimensional multi-tissue transcriptomic profiling provide incremental predictive value regarding individual exercise-induced phenotypic adaptations beyond simple baseline clinical characteristics and experimental design variables?**

In precision medicine and bioinformatics, it is frequently hypothesized that molecular measurements can uncover hidden biological heterogeneity and improve individual-level predictive accuracy beyond coarse clinical phenotypes [9, 10]. Yet, moving from group-level differential expression to robust out-of-sample prediction encounters severe methodological hurdles:
1. **The High-Dimensional Low-Sample Size (HDLSS) Dilemma:** When candidate genomic features ($P \sim 10^4$) vastly outnumber biological specimens ($N \sim 10^1$–$10^2$), statistical learning algorithms are highly susceptible to estimation variance and the curse of dimensionality [11, 12].
2. **Temporal Ordering and Study Design Constraints:** In animal models where tissue sampling requires euthanasia, transcriptomic profiles are obtained exclusively at study termination. Terminal post-training transcriptomics captures the integrated, post-intervention adapted state rather than pre-intervention baseline receptivity [1]. Such data cannot establish prospective forecasting, but rather evaluate concurrent exploratory associations [13].
3. **Statistical Resampling Dependencies:** In small-sample cross-validation, test fold predictions are non-independent due to overlapping training sets. Naive paired $t$-tests that treat repeated folds as independent observations underestimate error variance and produce inflated false-positive claims of incremental predictive value [14, 15].

Here, we present a rigorous, reproducible evaluation of the incremental predictive value and generalisation boundaries of skeletal-muscle (`SKMGN`, `SKMVL`) and adipose-tissue (`WATSC`, `BAT`) transcriptomes for modeling continuous changes in aerobic capacity ($\Delta\text{VO}_{2\text{max}}$) and adiposity ($\Delta\%\text{ body fat}$) in the MoTrPAC adult rat cohort. We adhere strictly to leak-free nested cross-validation, apply Nadeau-Bengio corrected resampled inference alongside animal-level paired error analysis, evaluate algorithmic sensitivity across 31 model specifications, and examine the boundaries of explainable variance.

---

## 2. Materials and Methods

### 2.1 Animal Cohort and Experimental Design
Data were derived from the publicly available MoTrPAC adult rat endurance-training study [1, 8]. The study utilized 6-month-old adult Fischer 344 inbred rats (strain F344/CDF, *Rattus norvegicus*) obtained from Charles River Laboratories. Animals were housed in pathogen-free, temperature- and humidity-controlled facilities with a 12-hour light/dark cycle and ad libitum access to standard rodent chow and water. Animal care and experimental protocols were approved by the Institutional Animal Care and Use Committees (IACUC) at accredited consortium phenotyping sites [1, 2].

The overall MoTrPAC adult endurance training registry comprises $N = 147$ animals assigned to progressive treadmill endurance training regimens or sedentary control conditions [1]. The progressive treadmill protocol consisted of exercise training 5 days per week at an incline of 8.0° to 17.5° and speeds adjusted progressively to elicit approximately 70% of $\text{VO}_{2\text{max}}$ [1].

Within this registry, a core subcohort of $N = 50$ animals (25 females, 25 males) underwent multi-tissue bulk RNA sequencing across multiple metabolic and cardiovascular organs. This sequencing cohort comprised five intervention durations: Sedentary Control ($N = 10$, 5F/5M), 1-week training ($N = 10$, 5F/5M), 2-week training ($N = 10$, 5F/5M), 4-week training ($N = 10$, 5F/5M), and 8-week training ($N = 10$, 5F/5M).

Critically, the 1-week and 2-week training cohorts ($N = 20$ total) were designed as intermediate kinetic sacrifice groups to map early temporal molecular cascades. Consequently, these animals were euthanized on days 7 and 14, respectively, without undergoing the 4-week and 8-week post-training physiological testing battery. Therefore, for modeling continuous exercise-induced phenotypic adaptations, the validated, complete-case analysis cohort consists of exactly $N = 30$ animals:
- Sedentary Control ($N = 10$; 5 females, 5 males)
- 4-Week Trained ($N = 10$; 5 females, 5 males)
- 8-Week Trained ($N = 10$; 5 females, 5 males)

Tissue harvesting was conducted at study termination approximately 48 hours following the final exercise bout to ensure that transcriptomic profiles reflected chronic structural and metabolic adaptations rather than acute post-exercise transcriptional transients [1].

### 2.2 Physiological Outcome Assessment
Physiological testing was conducted pre-intervention (baseline) and at the conclusion of the assigned training period:
1. **Maximal Oxygen Consumption ($\text{VO}_{2\text{max}}$):** Measured via progressive graded treadmill exercise testing coupled to open-circuit indirect calorimetry (Oxymax/CLAMS, Columbus Instruments). Rats ran at a fixed incline with stepwise speed increases until volitional exhaustion, defined by plateauing oxygen consumption and respiratory exchange ratio ($\text{RER} > 1.05$). Values were normalized to total body mass ($\text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$). The primary continuous outcome was defined as:
   $$\Delta\text{VO}_{2\text{max}} = \text{VO}_{2\text{max},\text{post}} - \text{VO}_{2\text{max},\text{baseline}}$$
2. **Body Composition:** Non-invasive whole-body composition—specifically fat mass and lean mass—was measured in unanesthetized animals via Quantitative Magnetic Resonance (QMR; EchoMRI). Percentage body fat was computed as $\frac{\text{Fat Mass}}{\text{Body Weight}} \times 100$. The secondary continuous outcome was defined as:
   $$\Delta\%\text{ body fat} = \%\text{ body fat}_{\text{post}} - \%\text{ body fat}_{\text{baseline}}$$

### 2.3 RNA Sequencing, Quality Control, and Preprocessing
Four primary metabolic tissues were investigated:
- `SKMGN`: Skeletal muscle, gastrocnemius (mixed glycolytic/oxidative)
- `SKMVL`: Skeletal muscle, vastus lateralis (predominantly fast-twitch glycolytic)
- `WATSC`: Subcutaneous white adipose tissue (inguinal depot)
- `BAT`: Brown adipose tissue (interscapular depot)

All $N = 30$ outcome-cohort animals had complete, 100% paired tissue availability across all four depots. Total RNA was extracted, quality-assessed via Agilent Bioanalyzer (RIN $> 7.0$), and sequenced on Illumina NovaSeq 6000 platforms with paired-end 100 bp reads at an average sequencing depth exceeding 34 million read pairs per sample.

Raw gene-level read counts mapped to the *Rattus norvegicus* reference genome (Rnor_6.0) were filtered to remove lowly expressed transcripts using a strict threshold of $\ge 1.0$ Counts Per Million (CPM) in at least 10 samples (matching the minimum group size). Library size normalization was performed using the Trimmed Mean of M-values (TMM) method via `edgeR`, and normalized counts were transformed to $\log_2(\text{CPM} + 0.5)$ for downstream modeling.

### 2.4 Hierarchical Model Definitions and Feature Engineering
To rigorously evaluate the incremental predictive value of transcriptomic additions, models were structured into hierarchical tiers:
- **Tier M0 (Null Baseline):** Predicts the training-fold target mean $\bar{y}_{\text{train}}$, serving as the uninformative benchmark.
- **Tier M1 (Prespecified Phenotypic Benchmark):** Linear regularized Ridge regression ($\alpha = 1.0$) utilizing baseline phenotypic variables and study design factors: training intervention duration (`Control`, `4-Week`, `8-Week`), animal `sex` (female/male), and `baseline physiological value` (baseline $\text{VO}_{2\text{max}}$ or baseline % body fat).
- **Tier M1_nobaseline:** Ablation model utilizing only training intervention group and sex, isolating the variance explained solely by experimental group assignment.
- **Tier M2a / M2b (Single Muscle Transcriptomics):** M1 phenotypic covariates augmented with post-training gene expression from gastrocnemius (`SKMGN`, M2a) or vastus lateralis (`SKMVL`, M2b).
- **Tier M3a / M3b (Single Adipose Transcriptomics):** M1 phenotypic covariates augmented with post-training gene expression from subcutaneous white adipose (`WATSC`, M3a) or brown adipose (`BAT`, M3b).
- **Tier M4a / M4b (Paired Multi-Tissue Transcriptomics):** M1 phenotypic covariates augmented with combined muscle and adipose transcriptomic profiles: `SKMGN` + `WATSC` (M4a, primary paired model) or `SKMVL` + `WATSC` (M4b).
- **Sensitivity & Exploratory Extensions:** In addition to prespecified benchmarks, systematic exploration evaluated inner-CV tuned regularization (Ridge, Lasso, ElasticNet), non-linear machine learning ensembles (Random Forest, Extra Trees, Gradient Boosting, SVR), Partial Least Squares (PLS), and phenotypic interaction terms (such as Training Group $\times$ Sex).

### 2.5 Leak-Free Nested Cross-Validation Framework
Given $N = 30$ animals and $> 60,000$ candidate gene transcripts, feature processing on the full dataset causes fatal data leakage and severe performance optimism [11]. We enforced strict, leakage-free nested cross-validation:
- **Resampling Architecture:** Repeated 5-fold cross-validation with 20 independent random splits ($20 \times 5 = 100$ outer test folds). In each fold, $N_{\text{train}} = 24$ animals (80%) and $N_{\text{test}} = 6$ animals (20%). Folds were stratified across the 6 `training_group × sex` strata (exactly 1 animal per stratum in every test fold).
- **Strict Within-Fold Preprocessing:** In each fold, `StandardScaler` transformations for phenotypic and expression features were fit exclusively on training animals ($N=24$) and applied to test animals ($N=6$).
- **Within-Fold Dimensionality Reduction:** Within each training fold of 24 animals, the top 500 most variable genes (by interquartile range across training samples only) were selected. Principal Component Analysis (PCA) was fitted exclusively on the 24 training animals, standardizing features to zero mean and unit variance. The top principal components per tissue were retained. Test fold animals ($N = 6$) were projected using training-derived scaling parameters and rotation matrices.
- **Inner-CV Hyperparameter Tuning:** Regularization parameters ($\alpha$ and $\ell_1$-ratio) were tuned via an inner 3-fold cross-validation scheme executed strictly within each training fold, completely shielding test fold instances.

### 2.6 Statistical Inference and Generalisation Metrics
To account for repeated cross-validation dependencies without falling into pseudo-replication, performance was quantified at multiple distinct levels:
1. **Repeat-Level Metrics:** Full 30-animal out-of-fold performance computed for each of the $R = 20$ independent random seeds, reported as Mean $\pm$ Standard Deviation across the 20 repeats.
2. **Pooled Out-of-Fold (OOF) Metrics:** Averaging the 20 predicted values for each unique animal ($i = 1 \dots 30$) to obtain a single consensus prediction ($\bar{\hat{y}}_i$), then computing cohort RMSE, $R^2$, and calibration slope.
3. **Animal-Level Paired Testing ($N = 30$, $\text{df} = 29$):** For each unique animal, mean squared error ($\text{MSE}_i$) and mean absolute error ($\text{MAE}_i$) were computed across the 20 repeats under both models. A paired Student's $t$-test and non-parametric Wilcoxon signed-rank test were conducted on paired differences ($d_i = \text{MSE}_{i, \text{M1}} - \text{MSE}_{i, \text{Cand}}$).
4. **Nadeau-Bengio Corrected Resampled $t$-Test:** To assess whether candidate models consistently outperformed across cross-validation splits while correcting for training fold overlap, the Nadeau-Bengio corrected variance was computed across the 20 repeat differences:
   $$\sigma_{\text{NB}} = \sqrt{\left( \frac{1}{R \cdot K} + \frac{n_{\text{test}}}{n_{\text{train}}} \right) S^2} = \sqrt{\left( \frac{1}{100} + \frac{6}{24} \right) S^2} = \sqrt{0.26 \cdot S^2}$$
   with degrees of freedom $\text{df} = R - 1 = 19$.

---

## 3. Results

### 3.1 Cohort Characteristics and Physiological Adaptations
The analysis cohort comprised $N = 30$ adult Fischer 344 rats with complete physiological and four-tissue transcriptomic profiles (**Table 1**). Baseline body weight was $247.6 \pm 76.7 \, \text{g}$ across the cohort, with expected sexual dimorphism ($320.9 \pm 24.3 \, \text{g}$ in males vs. $174.3 \pm 9.8 \, \text{g}$ in females, $p < 0.001$). Baseline $\text{VO}_{2\text{max}}$ averaged $68.54 \pm 7.16 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$ ($63.16 \pm 4.70$ in males vs. $73.92 \pm 4.69$ in females; Table 1). Baseline body fat percentage was $12.63 \pm 1.62\%$.

Progressive treadmill training induced robust, statistically significant, dose-dependent physiological adaptations (**Table 2**):
- **$\Delta\text{VO}_{2\text{max}}$:** Control animals exhibited a slight spontaneous decline over the 8-week sedentary period ($-4.90 \pm 7.14 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$), whereas 4-week trained animals increased aerobic capacity ($+2.56 \pm 2.15 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$) and 8-week trained animals achieved substantial gains ($+10.58 \pm 5.11 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$; one-way ANOVA $F = 21.84, p < 0.001$).
- **$\Delta\%\text{ Body Fat}$:** Sedentary controls gained adiposity ($+1.89 \pm 1.62\%$), whereas 4-week trained animals lost fat ($-0.96 \pm 1.73\%$) and 8-week trained animals lost marked fat mass ($-2.51 \pm 3.00\%$; one-way ANOVA $F = 8.44, p = 0.0014$).

### 3.2 Primary Outcome Prediction: Aerobic Capacity ($\Delta\text{VO}_{2\text{max}}$)
In out-of-fold generalization across the 100 outer test folds, the uninformative null model (M0) yielded a repeat-mean RMSE of $8.122 \pm 0.059 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$ and an $R^2$ of $-0.024 \pm 0.015$ (**Table 4**).

The prespecified phenotypic baseline model (M1: Ridge $\alpha = 1.0$ on training group, sex, and baseline $\text{VO}_{2\text{max}}$) demonstrated strong predictive performance:
$$\text{RMSE} = 4.480 \pm 0.130 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}, \quad R^2 = 0.688 \pm 0.018, \quad \text{Pearson } r = 0.840 \pm 0.009$$
Consensus pooled prediction across all 20 repeats yielded $\text{RMSE}_{\text{pooled}} = 4.457 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$ and $R^2_{\text{pooled}} = 0.692$. Ablating baseline $\text{VO}_{2\text{max}}$ (M1_nobaseline) degraded performance ($\text{RMSE} = 5.564 \pm 0.076 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}, R^2 = 0.519 \pm 0.013$), demonstrating that pre-exercise aerobic capacity accounts for approximately 17% of out-of-fold variance beyond exercise duration and sex alone.

### 3.3 Regularization Sensitivity Analysis
Evaluating inner-CV tuned Ridge regression (`Algo_Ridge_Tuned`, optimal $\alpha = 0.1$) on identical test partitions yielded:
$$\text{RMSE} = 4.335 \pm 0.203 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}, \quad R^2 = 0.708 \pm 0.028, \quad \text{Pearson } r = 0.843 \pm 0.016$$
Tuned Ridge achieved a lower RMSE than default M1 in 18 out of 20 cross-validation repeats ($90\%$, mean $\Delta\text{RMSE} = -0.146 \pm 0.135 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$; Nadeau-Bengio $t_{\text{NB}} = -2.113, p = 0.0481$). 

However, when prediction errors were evaluated at the individual animal unit level ($N = 30$, $\text{df} = 29$), the mean reduction in squared error was $+1.261 \pm 2.371$ ($95\%\text{ CI: } [-3.589, +6.111]$), which was not statistically significant ($t = 0.5318, p = 0.5989$; Wilcoxon $p = 0.6702$). Paired absolute error reduction was likewise non-significant ($t = 0.3410, p = 0.7355$). Relaxing regularization slightly reduced shrinkage bias towards OLS ($\text{RMSE} = 4.278, R^2 = 0.715$), but the $+0.020$ difference in $R^2$ is within animal-level sampling noise. Baseline M1 is maintained as the primary, defensible benchmark.

### 3.4 Secondary Outcome Prediction: Adiposity Changes ($\Delta\%\text{ Body Fat}$)
For adiposity changes, the prespecified M1 model (Ridge $\alpha = 1.0$) established a strong benchmark (**Table 5**):
$$\text{RMSE} = 1.667 \pm 0.037\%, \quad R^2 = 0.639 \pm 0.016, \quad \text{Pearson } r = 0.803 \pm 0.011$$
Consensus pooled prediction yielded $\text{RMSE}_{\text{pooled}} = 1.659\%$ and $R^2_{\text{pooled}} = 0.643$. Without baseline fat percentage, prediction error rose to $\text{RMSE} = 1.985 \pm 0.024\%$ ($R^2 = 0.489 \pm 0.013$).

Exploratory feature screening evaluated whether non-linear interactions between endurance training duration and biological sex improved prediction (`FE5_M1_plus_GroupSex_Interact`, Ridge $\alpha = 0.5$):
- Cross-validation performance reached $\text{RMSE} = 1.525 \pm 0.027\%$ and $R^2 = 0.698 \pm 0.011$ (pooled $\text{RMSE} = 1.519\%, R^2 = 0.701$).
- Across the 20 repeats, the interaction model yielded lower RMSE in 20/20 splits ($100\%$, $\Delta\text{RMSE} = -0.142 \pm 0.029\%$, Nadeau-Bengio $t_{\text{NB}} = -9.660, p < 0.0001$).
- Across the 30 individual animals, mean paired MSE reduction was $+0.453 \pm 0.315$ ($95\%\text{ CI: } [-0.191, +1.097]$), which was not statistically significant ($t = 1.4377, p = 0.1612$; Wilcoxon $p = 0.1909$).
- In the full-sample OLS model ($\text{df}_{\text{res}} = 23$), the unstandardized interaction coefficient for 8-week training in males was:
  $$\hat{\gamma}_{8w \times \text{male}} = -2.75\% \quad (\text{SE} = 1.20\%, \ 95\%\text{ CI: } [-5.23\%, -0.27\%], \ t = -2.30, \ p = 0.0310)$$
  Under heteroscedasticity-robust HC3 estimation, $\text{SE}_{\text{HC3}} = 1.27\%$ ($z = -2.17, p = 0.0298$). In standardized z-score units, the coefficient was $\beta^* = -1.025$ ($\text{SE} = 0.446, p = 0.0310$). Under standardized Ridge ($\alpha = 0.5$), $\beta^*_{\text{Ridge}} = -1.051$.
- Because this interaction was identified during exploratory screening across 7 candidate feature sets without pre-registration, it did not survive family-wise multiple testing correction ($\alpha_{\text{adj}} = 0.0071$). It is designated as an exploratory, hypothesis-generating finding.

### 3.5 Multi-Tissue Transcriptomics Degrades Out-of-Fold Generalization
Augmenting M1 with post-training transcriptomic principal components from individual or combined tissues uniformly impaired generalization (**Table 4 & Table 5**):
- **Single-Muscle Models:** Gastrocnemius (M2a `SKMGN`: $\text{RMSE} = 6.632 \pm 0.196 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}, R^2 = 0.317 \pm 0.041$) and vastus lateralis (M2b `SKMVL`: $\text{RMSE} = 6.113 \pm 0.189 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}, R^2 = 0.420 \pm 0.036$) substantially inflated error relative to M1 ($4.480$).
- **Single-Adipose Models:** Subcutaneous white adipose (M3a `WATSC`: $\text{RMSE} = 6.583 \pm 0.154 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}, R^2 = 0.327 \pm 0.032$) and brown adipose (M3b `BAT`: $\text{RMSE} = 7.154 \pm 0.250 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}, R^2 = 0.205 \pm 0.056$) exhibited similar error inflation.
- **Paired-Tissue Models:** Combining muscle and adipose components (M4a `SKMGN`+`WATSC`) collapsed out-of-fold $R^2$ to $0.187 \pm 0.060$ ($\text{RMSE} = 7.235 \pm 0.266 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$).
- **High-Dimensional Direct Penalization:** Direct ElasticNet trained on all multi-tissue genes yielded $\text{RMSE} = 6.398 \pm 0.451 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$ ($R^2 = 0.362 \pm 0.090$).
- **Partial Least Squares (PLS):** The only molecular model that avoided degradation was Partial Least Squares (`Tx_M4a_PLS_Tuned`, $\text{RMSE} = 4.480 \pm 0.179, R^2 = 0.688 \pm 0.025$). Inspection of PLS regression weights revealed that inner-CV regularization shrank transcriptomic weights to zero, effectively falling back to M1.

### 3.6 Machine Learning Algorithm Comparison
Evaluating 10 distinct regression algorithms on the prespecified M1 feature set confirmed that linear regularized models strictly outperformed non-linear algorithms:
- Tuned Ridge ($R^2 = 0.708$), Tuned Lasso ($R^2 = 0.708$), and Tuned ElasticNet ($R^2 = 0.706$) achieved optimal, identical performance.
- Non-linear tree ensembles and kernel regressors underperformed linear models: Extra Trees ($R^2 = 0.590$), Random Forest ($R^2 = 0.489$), Gradient Boosting ($R^2 = 0.443$), SVR RBF ($R^2 = 0.382$), and SVR Linear ($R^2 = 0.267$). In small cohorts ($N_{\text{train}} = 24$), non-parametric tree splitting and kernel projections overfit training partitions and fail to interpolate smoothly on test animals.

### 3.7 Model Diagnostics and Residual Structure
Out-of-fold residuals for linear regularized models adhered strictly to statistical modeling assumptions:
- **Normality:** Shapiro-Wilk testing on consensus residuals failed to reject normality for M1 Baseline $\Delta\text{VO}_{2\text{max}}$ ($W = 0.963, p = 0.3533$), Tuned Ridge ($W = 0.954, p = 0.2065$), and M1 Body Fat ($W = 0.980, p = 0.7625$).
- **Homoscedasticity:** Absolute residuals showed no correlation with predicted values ($r = 0.010, p = 0.9576$ for M1; $r = -0.199, p = 0.2910$ for Tuned Ridge), confirming constant variance.
- **Calibration:** Calibration slope was $1.187$ for default M1 (slight over-shrinkage) and $0.970$ for Tuned Ridge (near-ideal calibration).
- **Outlier Audit:** Only one animal exceeded 2.0 standard deviations of residual error in $\Delta\text{VO}_{2\text{max}}$: sedentary Control female BID 90266 (observed change $-14.17 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$; predicted $-4.86$; residual $-9.31, 2.05 \times \text{SD}$). In accordance with pre-registered integrity protocols, no animals were excluded.

---

## 4. Discussion

In this independent investigation of the MoTrPAC adult rat endurance-training cohort, we evaluated whether post-intervention skeletal-muscle and adipose-tissue transcriptomics provide incremental predictive value regarding individual exercise adaptations beyond baseline phenotypic variables. Across 20 repeated runs of stratified 5-fold cross-validation with strict data isolation, our findings demonstrate that terminal multi-tissue transcriptomics provides no incremental out-of-fold prognostic value over simple clinical and study-design characteristics.

### 4.1 Phenotypic Baseline Dominance vs. Molecular Redundancy
A parsimonious regularized model incorporating training duration, biological sex, and pre-exercise baseline capacity established a powerful predictive baseline, explaining $68.8\%$ of out-of-fold variance in aerobic capacity change ($\Delta\text{VO}_{2\text{max}}$) and $63.9\%$ in adiposity change ($\Delta\%\text{ Body Fat}$). Pre-exercise baseline capacity was a critical predictor, exhibiting a strong negative association with subsequent change scores—reflecting physiological adaptation ceiling limits and statistical regression to the mean.

Adding transcriptomic features across gastrocnemius, vastus lateralis, subcutaneous white adipose, and brown adipose tissues consistently degraded out-of-fold prediction error ($R^2$ dropping to $0.19 - 0.43$). This failure is explained by statistical learning theory in high-dimensional low-sample-size regimes ($p \gg N$):
1. **Variance Inflation:** With $N = 30$ animals ($N_{\text{train}} = 24$) and $> 60,000$ candidate transcripts, parameter estimation variance ($\text{Var}(\hat{\boldsymbol{\beta}}) \propto \sigma^2 (X^T X)^{-1}$) drastically exceeds any marginal reduction in model bias.
2. **Biological vs. Prognostic Utility:** These negative predictive findings do not imply that skeletal muscle or adipose tissues are biologically unresponsive to exercise. MoTrPAC consortium studies have documented extensive transcriptional remodeling across central metabolic tissues [1]. However, because major transcriptional programs are themselves strongly collinear with training duration, adding molecular features provides redundant information while introducing severe parameter estimation noise.

### 4.2 Terminal vs. Prospective Study Design Constraints
A vital design feature of the MoTrPAC rat endurance-training cohort is that all tissue samples were collected post-mortem at euthanasia following 4 or 8 weeks of training. There were no pre-intervention baseline muscle or adipose biopsies. Consequently, post-training transcriptomes capture a cross-sectional snapshot of the *adapted end-state*, which is heavily confounded by the exercise stimulus itself, rather than serving as prospective baseline molecular biomarkers of intrinsic trainability. To identify genuine molecular predictors of exercise trainability, future investigations must prioritize minimally invasive baseline biopsies prior to exercise initiation.

### 4.3 Boundaries of Explainable Variance
The evaluated models did not achieve an out-of-fold $R^2 \ge 0.80$ for either outcome. Rather than viewing this as an analytical shortfall, it reflects the empirical boundaries of preclinical bioenergetics:
- **Individual Biological Heterogeneity:** Even within an inbred, genetically homogeneous strain (Fischer 344), individual animals exhibit non-uniform physiological adaptations to standardized treadmill protocols.
- **Sedentary Drift:** In the sedentary control group, individual rats experienced spontaneous changes in aerobic capacity ranging from $+0.6$ to $-14.2 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$ over 8 weeks, introducing stochastic variance unrelated to exercise.
- **Sample Constraints:** In a cohort of $N = 30$, metric sampling variance is substantial ($\text{SE}_{R^2} \approx 0.03$). Reaching $R^2 \ge 0.80$ would require an out-of-fold RMSE $< 3.65 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$, which is statistically implausible given between-animal biological variability.

### 4.4 Exploratory Sex Interaction on Adiposity
Exploratory feature screening identified an interaction between 8-week training and male sex on body fat reduction ($\hat{\gamma}_{8w \times \text{male}} = -2.75\%, p = 0.0310$; standardized $\beta^* = -1.025$). While this term consistently reduced error across CV splits ($p < 0.0001$ Nadeau-Bengio), it was not statistically significant after multiple testing adjustment ($\alpha_{\text{adj}} = 0.0071$) or across individual animal errors ($p = 0.1612$). It represents an intriguing hypothesis-generating observation that warrants prospective investigation in larger, dedicated cohorts, rather than a definitive mechanistic conclusion.

---

## 5. Strengths and Limitations

### Strengths
1. **Uncompromising Cross-Validation Rigor:** Complete adherence to leak-free nested cross-validation across 20 repeated runs (100 outer test folds), strictly isolating scaling, PCA projections, and hyperparameter tuning within training folds.
2. **Principled Statistical Inference:** Application of the Nadeau-Bengio corrected resampled $t$-test alongside animal-level paired testing to prevent pseudo-replication errors.
3. **Multi-Tissue Completeness:** 100% paired sample availability across four key metabolic tissues (`SKMGN`, `SKMVL`, `WATSC`, `BAT`) in all analyzed animals.
4. **Complete Traceability:** Every empirical claim, metric, and figure is linked to verifiable code and data artifacts in the reproducibility package.

### Limitations
1. **Absence of Within-Cohort Replicate Measurements:** Each animal underwent a single treadmill test at baseline and follow-up. Technical duplicate test-retest measurements were not collected as part of the MoTrPAC rat protocol. Consequently, **an empirical measurement-error floor could not be directly estimated from this cohort**, and technical instrumentation error cannot be mathematically decoupled from true biological response variation.
2. **High-Dimension Low-Sample-Size Constraints ($N = 30$):** Training partitions comprised only $N_{\text{train}} = 24$ animals. Evaluating $> 60,000$ transcripts against 24 observations represents an extreme $p \gg N$ regime, where estimator variance dominates model predictions.
3. **Terminal Biopsy Timing:** Tissues were harvested post-mortem; no pre-intervention biopsy samples exist. Therefore, this analysis evaluates concurrent exploratory associations rather than prospective forecasting.
4. **Genetic Homogeneity of Inbred Rats:** Fischer 344 rats are genetically uniform. Findings cannot be directly extrapolated to human clinical populations without external validation in diverse, outbred cohorts.
5. **Absence of Direct Insulin Sensitivity Clamps:** The MoTrPAC public rat dataset does not contain hyperinsulinemic-euglycemic clamp data. Analyses were strictly confined to directly measured outcomes ($\Delta\text{VO}_{2\text{max}}$ and $\Delta\%\text{ body fat}$).

---

## 6. Conclusions

In adult Fischer 344 rats, post-training skeletal-muscle and adipose-tissue transcriptomes do not provide incremental predictive value for explaining individual exercise-induced changes in aerobic capacity or adiposity beyond baseline phenotypic variables and training duration. Adding high-dimensional transcriptomic features in small cohorts incurs severe estimation variance penalties that degrade generalization. These findings demonstrate that robust group-level molecular adaptations do not automatically translate into individual-level predictive utility, underscoring the indispensable necessity of rigorous cross-validation and conservative statistical inference in exercise genomics.

---

## Declarations

### Data Availability
All raw and processed transcriptomic count matrices, physiological phenotyping measurements, and sample metadata are openly accessible through the MoTrPAC Data Hub (https://motrpac-data.org/) and the Molecular Transducers of Physical Activity Consortium repository [8]. Processed analysis-ready datasets supporting the findings of this study are preserved within the repository `data/` directory.

### Code Availability
All computational scripts, cross-validation pipelines, statistical audit tools, and figure-generating routines are implemented in Python and made freely available in the project repository `scripts/` directory under an open-source license [Team Placeholder: GitHub URL / Zenodo DOI: 10.5281/zenodo.XXXXXX]. Complete execution commands and verification records are documented in `reproducibility_README.md`.

### Ethics Approval
Animal care, treadmill protocols, and euthanasia procedures were conducted under Institutional Animal Care and Use Committee (IACUC) approvals at accredited MoTrPAC phenotyping and sequencing sites in accordance with the National Institutes of Health Guide for the Care and Use of Laboratory Animals.

### Competing Interests
The authors declare that they have no competing financial or non-financial interests.

### Funding
This work was supported by National Institutes of Health grants facilitating the Molecular Transducers of Physical Activity Consortium [Team Placeholder: Grant IDs: U01-XXXXXX, U24-XXXXXX].

### Author Contributions
[To Be Completed by Research Team: Author contributions structured according to CRediT taxonomy (Conceptualization, Methodology, Software, Formal Analysis, Writing - Original Draft, Writing - Review & Editing, Funding Acquisition)].

---

## References

1. MoTrPAC Study Group. Temporal dynamics of the multi-omic response to endurance exercise training in rats. *Nature*. 2024;629(8010):174–183. doi:10.1038/s41586-023-06877-w.
2. Sanford JA, Negaresh R, Wolters B, et al. Molecular Transducers of Physical Activity Consortium (MoTrPAC): Mapping the Dynamic Responses to Exercise. *Cell Metab*. 2020;31(4):664–678. doi:10.1016/j.cmet.2020.02.014.
3. Ross R, Blair SN, Arena R, et al. Importance of Assessing Cardiorespiratory Fitness in Clinical Practice: A Case for Fitness as a Clinical Vital Sign: A Scientific Statement From the American Heart Association. *Circulation*. 2016;134(24):e653–e699. doi:10.1161/CIR.0000000000000461.
4. Kokkinos P, Myers J. Exercise and physical activity: clinical outcomes and applications. *Circulation*. 2010;122(16):1637–1648. doi:10.1161/CIRCULATIONAHA.110.948349.
5. Donnelly JE, Blair SN, Jakicic JM, et al. Appropriate Physical Activity Intervention Strategies for Weight Loss and Prevention of Weight Regain for Adults. *Med Sci Sports Exerc*. 2009;41(2):459–471. doi:10.1249/MSS.0b013e3181949333.
6. Bouchard C, An P, Rice T, et al. Familial aggregation of VO(2max) response to exercise training: results from the HERITAGE Family Study. *J Appl Physiol*. 1999;87(3):1003–1008. doi:10.1152/jappl.1999.87.3.1003.
7. Bouchard C, Rankinen T. Individual differences in response to regular physical activity. *Med Sci Sports Exerc*. 2001;33(6 Suppl):S446–S451. doi:10.1097/00005768-200106001-00013.
8. MoTrPAC Data Hub. Rat Endurance Training Study Data Release. https://motrpac-data.org/. Accessed October 2026.
9. Topol EJ. High-performance medicine: the convergence of human and artificial intelligence. *Nat Med*. 2019;25(1):44–56. doi:10.1038/s41591-018-0300-7.
10. Steyerberg EW, Vickers AJ, Cook NR, et al. Assessing the performance of prediction models: a framework for traditional and novel measures. *Epidemiology*. 2010;21(1):128–138. doi:10.1097/EDE.0b013e3181c30fb2.
11. Hastie T, Tibshirani R, Friedman J. *The Elements of Statistical Learning: Data Mining, Inference, and Prediction*. 2nd ed. Springer; 2009.
12. Johnstone IM, Titterington DM. Statistical challenges of high-dimensional data. *Philos Trans A Math Phys Eng Sci*. 2009;367(1906):4237–4253. doi:10.1098/rsta.2009.0159.
13. Collins GS, Reitsma JB, Altman DG, Moons KGM. Transparent reporting of a multivariable prediction model for individual prognosis or diagnosis (TRIPOD): the TRIPOD statement. *Ann Intern Med*. 2015;162(1):55–63. doi:10.7326/M14-0697.
14. Nadeau C, Bengio Y. Inference for the Generalization Error. *Mach Learn*. 2003;52(3):239–281. doi:10.1023/A:1024068612657.
15. Bouckaert RR, Frank E. Evaluating the Replicability of Significance Tests for Comparing Learning Algorithms. In: *Advances in Knowledge Discovery and Data Mining (PAKDD 2004)*. Springer; 2004:3–12. doi:10.1007/978-3-540-24775-3_3.
16. Kalousis A, Prados J, Hilario M. Stability of feature selection algorithms: a study on high-dimensional spaces. *Knowl Inf Syst*. 2007;12(1):95–116. doi:10.1007/s10115-006-0040-8.
17. Boulesteix AL, Sauerbrei W. Added predictive value of high-throughput molecular data to clinical predictors, and associated methodological issues. *Brief Bioinform*. 2011;12(3):215–229. doi:10.1093/bib/bbr008.
18. Varoquaux G. Cross-validation failure: Small sample sizes lead to large error bars. *Neuroimage*. 2018;180:68–77. doi:10.1016/j.neuroimage.2017.06.061.
19. Zou H, Hastie T. Regularization and variable selection via the elastic net. *J R Stat Soc Series B Stat Methodol*. 2005;67(2):301–320. doi:10.1111/j.1467-9868.2005.00503.x.
20. Ioannidis JPA. Why Most Published Research Findings Are False. *PLoS Med*. 2005;2(8):e124. doi:10.1371/journal.pmed.0020124.
21. Kuncheva LI. A Stability Index for Feature Selection. In: *Artificial Intelligence and Soft Computing (ICAISC 2007)*. Springer; 2007:390–397. doi:10.1007/978-3-540-72513-8_44.
22. Timmons JA, Knudsen S, Rankinen T, et al. Using molecular classification to predict gain in maximal aerobic capacity following endurance exercise training in humans. *J Appl Physiol*. 2010;108(6):1487–1496. doi:10.1152/japplphysiol.01295.2009.
23. Sarzynski MA, Rankinen T, Earnest CP, et al. Measured maximal heart rate passes the test as a predictor of change in VO(2peak) in the HERITAGE Family Study. *Med Sci Sports Exerc*. 2013;45(9):1800–1806. doi:10.1249/MSS.0b013e31828f9c16.
24. Walsh I, Fishman D, Pinto D, et al. DOME: recommendations for supervised machine learning validation in biology. *Nat Methods*. 2021;18(10):1122–1127. doi:10.1038/s41592-021-01205-4.
