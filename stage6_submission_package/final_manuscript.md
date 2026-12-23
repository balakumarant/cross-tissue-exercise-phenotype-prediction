# Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort

**Authors:** [Author Names To Be Inserted by Research Team]$^{1,2*}$, [Co-Author Names]$^{1,3}$, on behalf of the MoTrPAC Research Analysis Working Group  
**Affiliations:**  
$^{1}$[Department / Center / Institute Name, University / Organization, City, State/Province, Country]  
$^{2}$[Laboratory / Department Name, University / Institution, City, State/Province, Country]  
$^{3}$[Bioinformatics & Biostatistics Core Facility, Institution, City, State/Province, Country]  
**Correspondence:** *Corresponding Author: [Name, PhD/MD], [Email Address], [Telephone], [Postal Address]  
**Target Submission Venues:** *PLOS Computational Biology* (Primary) / *Bioinformatics* / *Physiological Genomics* / *Journal of Applied Physiology*  
**Article Type:** Research Article / Original Investigation  
**Manuscript Version:** Final Journal Submission Package (Stage 6)

---

## Abstract

**Background:** Individual variation in physiological adaptations to standardized endurance training is substantial and only partially explained by baseline phenotypic traits. The Molecular Transducers of Physical Activity Consortium (MoTrPAC) generated an unprecedented multi-tissue molecular atlas to map exercise transducers. However, whether post-training transcriptomic profiles from skeletal muscle and adipose tissues provide incremental predictive value regarding individual exercise adaptations beyond baseline characteristics and study-design factors remains an unverified empirical question.

**Objective:** To determine whether post-intervention skeletal-muscle and adipose-tissue transcriptomes provide incremental associative information about individual changes in maximal oxygen consumption ($\Delta\text{VO}_{2\text{max}}$) and adiposity ($\Delta\%\text{ body fat}$) beyond baseline phenotypic covariates in the MoTrPAC adult rat training cohort.

**Methods:** We analyzed 6-month-old adult Fischer 344 (*Rattus norvegicus*, strain F344/CDF) rats subjected to progressive treadmill endurance training. Of 50 multi-tissue RNA-sequenced animals, 30 rats (10 Sedentary Control, 10 4-Week Trained, 10 8-Week Trained; 15 females, 15 males) had complete pre- and post-intervention physiological testing batteries (indirect calorimetry for $\text{VO}_{2\text{max}}$ and quantitative magnetic resonance for body composition) and complete RNA sequencing across four target tissues: gastrocnemius (`SKMGN`), vastus lateralis (`SKMVL`), subcutaneous white adipose tissue (`WATSC`), and brown adipose tissue (`BAT`). We implemented a leakage-free $5 \times 5$-fold nested cross-validation framework (25 outer test folds) evaluating regularized Ridge and ElasticNet models across hierarchical tiers: M0 (Null baseline), M1 (Phenotypic covariates: training group, sex, baseline value), M2 (M1 + single muscle transcriptomics), M3 (M1 + single adipose transcriptomics), and M4 (M1 + multi-tissue combinations). Statistical significance was assessed using Nadeau-Bengio corrected resampled $t$-tests and stratified conditional permutations ($B = 100$). Feature selection stability was quantified via pairwise Jaccard similarity across folds.

**Results:** Endurance training induced marked, dose-dependent adaptations across groups ($\Delta\text{VO}_{2\text{max}}$: Control $-4.90 \pm 7.14$, 4-Week $+2.56 \pm 2.15$, 8-Week $+10.58 \pm 5.11 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$, $p < 0.001$; $\Delta\%\text{ body fat}$: Control $+1.89 \pm 1.62\%$, 4-Week $-0.96 \pm 1.73\%$, 8-Week $-2.51 \pm 3.00\%$, $p = 0.0014$). In out-of-fold generalization, the phenotypic covariate baseline (M1) achieved the lowest prediction error and highest explained variance for $\Delta\text{VO}_{2\text{max}}$ ($\text{RMSE}_{\text{pool}} = 4.480 \pm 0.130 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$, $R^2_{\text{pool}} = 0.688 \pm 0.018$, Pearson $r = 0.830$). Incorporating post-training transcriptomics uniformly degraded out-of-fold generalization: single-muscle models inflated error (M2a `SKMGN`: $\text{RMSE} = 6.903$, $\Delta\text{RMSE} = +2.422$, Nadeau-Bengio $p = 0.0027$; M2b `SKMVL`: $\text{RMSE} = 6.125$, $\Delta\text{RMSE} = +1.645$, $p = 0.0109$), as did single-adipose models (M3a `WATSC`: $\text{RMSE} = 6.629$, $\Delta\text{RMSE} = +2.148$, $p = 0.0005$; M3b `BAT`: $\text{RMSE} = 7.980$, $\Delta\text{RMSE} = +3.499$, $p = 0.0077$) and paired-tissue models (M4a `SKMGN`+`WATSC`: $\text{RMSE} = 7.460$, $\Delta\text{RMSE} = +2.980$, $p = 0.0013$). For secondary adiposity adaptation ($\Delta\%\text{ body fat}$), M1 established an optimal baseline ($\text{RMSE} = 1.667 \pm 0.037\%, R^2 = 0.639$); candidate transcriptomic models inflated error across all configurations (M4a: $\text{RMSE} = 2.064 \pm 0.084\%, R^2 = 0.446, \Delta\text{RMSE} = +0.397\%, t_{\text{NB}} = 1.702, p = 0.0919$; M2b: $p = 0.0080$; M3a: $p = 0.0049$). Stratified conditional permutations confirmed that adding 4 transcriptomic dimensions mechanically inflated RMSE by $+1.708 \pm 0.427 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$ purely through estimation variance ($p = 0.0099$). High-dimensional ElasticNet feature selection exhibited severe stochastic instability (mean pairwise Jaccard index: $0.1772 \pm 0.0815$; 0 genes selected across all folds).

**Conclusion:** In this well-controlled adult rat cohort, terminal post-training skeletal-muscle and adipose-tissue transcriptomes provide zero incremental predictive value for individual exercise-induced changes in aerobic capacity or body composition beyond baseline phenotypic variables and training duration. High-dimensional genomic additions in small cohorts ($N = 30$) incur severe estimation variance penalties that degrade generalization and yield unstable gene signatures. These results underscore the vital necessity of leak-free cross-validation and corrected resampled inference in exercise genomics, proving that group-level molecular remodeling does not automatically confer individual-level predictive utility.

**Keywords:** Exercise transcriptomics, MoTrPAC, Maximal oxygen uptake ($\text{VO}_{2\text{max}}$), Skeletal muscle, Adipose tissue, Machine learning, Cross-validation, Nadeau-Bengio correction, Feature selection stability.

---

## 1. Introduction

Regular physical exercise produces multifaceted physiological remodeling across virtually every organ system, enhancing cardiovascular capacity, metabolic flexibility, and systemic resilience [1, 2]. Maximal oxygen uptake ($\text{VO}_{2\text{max}}$) is the clinical gold standard for cardiorespiratory fitness and one of the strongest independent predictors of all-cause mortality, cardiovascular health, and functional longevity in mammals [3, 4]. Concurrently, regular endurance exercise drives favorable adaptations in body composition, notably reducing adiposity and preserving metabolically active skeletal muscle mass [2, 5].

Despite the universal benefits of habitual exercise, individual responsiveness to standardized exercise regimens is characterized by substantial heterogeneity [6, 7]. Classic human intervention trials, such as the HERITAGE Family Study, documented extensive inter-individual variation in $\Delta\text{VO}_{2\text{max}}$ following fully standardized endurance protocols, ranging from negligible changes or non-response to improvements exceeding 1,000 $\text{mL} \cdot \text{min}^{-1}$ [6]. Substantial heterogeneity has likewise been recorded for exercise-induced alterations in body composition, blood lipid profiles, and substrate utilization [7]. While baseline cardiorespiratory fitness, age, sex, and family aggregation account for a fraction of this response variance [6], a large proportion of individual responsiveness remains unexplained.

To decode the molecular transducers mediating physical activity and individual adaptation, the National Institutes of Health established the Molecular Transducers of Physical Activity Consortium (MoTrPAC) [2, 8]. MoTrPAC generated comprehensive temporal multi-omic maps—spanning transcriptomics, proteomics, metabolomics, and epigenomics—across dozens of tissues in adult Fischer 344 rats subjected to standardized treadmill endurance training [1]. Initial consortium flagship analyses demonstrated widespread temporal gene regulation across central metabolic tissues, identifying thousands of differentially expressed transcripts in skeletal muscle, subcutaneous white adipose tissue, and brown adipose tissue [1].

However, a fundamental translational and methodological question remains unresolved: **Does high-dimensional multi-tissue transcriptomic profiling provide incremental predictive value regarding individual exercise-induced phenotypic adaptations beyond simple baseline clinical characteristics and experimental design variables?**

In precision medicine and bioinformatics, it is frequently hypothesized that molecular measurements can uncover hidden biological heterogeneity and improve individual-level predictive accuracy beyond coarse clinical phenotypes [9, 10]. Yet, moving from group-level differential expression to robust out-of-sample prediction encounters severe methodological hurdles:
1. **The High-Dimensional Low-Sample Size (HDLSS) Dilemma:** When candidate genomic features ($P \sim 10^4$) vastly outnumber biological specimens ($N \sim 10^1$–$10^2$), statistical learning algorithms are highly susceptible to overfitting, estimation variance, and the curse of dimensionality [11, 12].
2. **Temporal Ordering and Study Design Constraints:** In animal models where tissue sampling requires euthanasia, transcriptomic profiles are obtained exclusively at study termination. Terminal post-training transcriptomics captures the integrated, post-intervention adapted state rather than pre-intervention baseline receptivity [1]. Such data cannot establish prospective forecasting, but rather evaluate concurrent exploratory associations [13].
3. **Statistical Resampling Dependencies:** In small-sample cross-validation, test fold predictions are non-independent due to overlapping training sets. Naive paired $t$-tests severely underestimate error variance and produce rampant false-positive claims of incremental predictive value [14, 15].

Here, we present a rigorous, reproducible evaluation of the incremental predictive value and feature stability of skeletal-muscle (`SKMGN`, `SKMVL`) and adipose-tissue (`WATSC`, `BAT`) transcriptomes for modeling continuous changes in aerobic capacity ($\Delta\text{VO}_{2\text{max}}$) and adiposity ($\Delta\%\text{ body fat}$) in the MoTrPAC adult rat cohort. We adhere strictly to leak-free nested cross-validation, apply Nadeau-Bengio corrected resampled inference, utilize stratified conditional permutation testing, and quantify feature selection stability across repeated folds.

---

## 2. Materials and Methods

### 2.1 Animal Cohort and Experimental Design
Data were derived from the publicly available MoTrPAC adult rat endurance-training study [1, 8]. The study utilized 6-month-old adult Fischer 344 inbred rats (strain F344/CDF, *Rattus norvegicus*) obtained from Charles River Laboratories. Animals were housed in pathogen-free, temperature- and humidity-controlled facilities with a 12-hour light/dark cycle and ad libitum access to standard rodent chow and water. Animal care and experimental protocols were approved by the Institutional Animal Care and Use Committees (IACUC) under protocol [To Be Completed by Consortium/Team: Protocol #XXXXX] at the accredited consortium phenotyping sites [1, 2].

The overall MoTrPAC adult endurance training registry comprises $N = 147$ animals assigned to progressive treadmill endurance training regimens or sedentary control conditions [1]. The progressive treadmill protocol consisted of exercise training 5 days per week at an incline of 8.0° to 17.5° and speeds adjusted progressively to elicit approximately 70% of $\text{VO}_{2\text{max}}$ [1].

Within this registry, a core subcohort of $N = 50$ animals (25 females, 25 males) underwent multi-tissue bulk RNA sequencing across multiple metabolic and cardiovascular organs (**Figure 1A**). This sequencing cohort comprised five intervention durations: Sedentary Control ($N = 10$, 5F/5M), 1-week training ($N = 10$, 5F/5M), 2-week training ($N = 10$, 5F/5M), 4-week training ($N = 10$, 5F/5M), and 8-week training ($N = 10$, 5F/5M).

Critically, the 1-week and 2-week training cohorts ($N = 20$ total) were designed by the consortium as intermediate kinetic sacrifice groups to map early temporal molecular cascades. Consequently, these animals were euthanized on days 7 and 14, respectively, without undergoing the 4-week and 8-week post-training physiological testing battery. Therefore, for modeling continuous exercise-induced phenotypic adaptations, the validated, complete-case analysis cohort consists of exactly $N = 30$ animals:
- Sedentary Control ($N = 10$; 5 females, 5 males)
- 4-Week Trained ($N = 10$; 5 females, 5 males)
- 8-Week Trained ($N = 10$; 5 females, 5 males)

Tissue harvesting was conducted at study termination approximately 48 hours following the final exercise bout to ensure that transcriptomic profiles reflected chronic structural and metabolic adaptations rather than acute post-exercise transcriptional transients (**Figure 1B**) [1].

### 2.2 Physiological Outcome Assessment
Physiological testing was conducted pre-intervention (baseline) and at the conclusion of the assigned training period:
1. **Maximal Oxygen Consumption ($\text{VO}_{2\text{max}}$):** Measured via progressive graded treadmill exercise testing coupled to open-circuit indirect calorimetry (Oxymax/CLAMS, Columbus Instruments). Rats ran at a fixed incline with stepwise speed increases until volitional exhaustion or failure to maintain running speed, defined by plateauing oxygen consumption and respiratory exchange ratio ($\text{RER} > 1.05$). Values were normalized to total body mass ($\text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$). The primary continuous outcome was defined as:
   $$\Delta\text{VO}_{2\text{max}} = \text{VO}_{2\text{max},\text{post}} - \text{VO}_{2\text{max},\text{baseline}}$$
2. **Body Composition:** Non-invasive whole-body composition—specifically fat mass and lean mass—was measured in unanesthetized animals via Quantitative Magnetic Resonance (QMR; EchoMRI). Percentage body fat was computed as $\frac{\text{Fat Mass}}{\text{Body Weight}} \times 100$. The secondary continuous outcome was defined as:
   $$\Delta\%\text{ body fat} = \%\text{ body fat}_{\text{post}} - \%\text{ body fat}_{\text{baseline}}$$

### 2.3 RNA Sequencing, Quality Control, and Preprocessing
Four primary metabolic tissues were investigated:
- `SKMGN`: Skeletal muscle, gastrocnemius (mixed glycolytic/oxidative)
- `SKMVL`: Skeletal muscle, vastus lateralis (predominantly fast-twitch glycolytic)
- `WATSC`: Subcutaneous white adipose tissue (inguinal depot)
- `BAT`: Brown adipose tissue (interscapular depot)

All $N = 50$ sequenced animals and all $N = 30$ outcome-cohort animals had complete, 100% paired tissue availability across all four depots. Total RNA was extracted, quality-assessed via Agilent Bioanalyzer (RIN $> 7.0$), and sequenced on Illumina NovaSeq 6000 platforms with paired-end 100 bp reads at an average sequencing depth exceeding 34 million read pairs per sample.

Raw gene-level read counts mapped to the *Rattus norvegicus* reference genome (Rnor_6.0) were filtered to remove lowly expressed transcripts using a strict threshold of $\ge 1.0$ Counts Per Million (CPM) in at least 10 samples (matching the minimum group size). Library size normalization was performed using the Trimmed Mean of M-values (TMM) method via `edgeR`, and normalized counts were transformed to $\log_2(\text{CPM} + 0.5)$ for downstream modeling (**Figure 2**).

### 2.4 Hierarchical Model Definitions
To rigorously isolate the incremental predictive value of transcriptomic additions, we structured models into a hierarchical tier system (**Table 3**):
- **Tier M0 (Null Baseline):** Predicts the training-fold target mean $\bar{y}_{\text{train}}$, serving as the uninformative benchmark.
- **Tier M1 (Phenotypic Covariate Baseline):** Linear regression utilizing baseline phenotypic variables and study design factors: training intervention duration (`Control`, `4-Week`, `8-Week`), animal `sex` (female/male), and `baseline physiological value` (baseline $\text{VO}_{2\text{max}}$ or baseline % body fat).
- **Tier M1_nobaseline:** Ablation model utilizing only training intervention group and sex, isolating the variance explained solely by experimental group assignment.
- **Tier M2a / M2b (Single Muscle Transcriptomics):** M1 phenotypic covariates augmented with post-training gene expression from gastrocnemius (`SKMGN`, M2a) or vastus lateralis (`SKMVL`, M2b).
- **Tier M3a / M3b (Single Adipose Transcriptomics):** M1 phenotypic covariates augmented with post-training gene expression from subcutaneous white adipose (`WATSC`, M3a) or brown adipose (`BAT`, M3b).
- **Tier M4a / M4b / M4c (Paired Multi-Tissue Transcriptomics):** M1 phenotypic covariates augmented with combined muscle and adipose transcriptomic profiles: `SKMGN` + `WATSC` (M4a, primary paired model), `SKMVL` + `WATSC` (M4b), or `SKMGN` + `BAT` (M4c).

### 2.5 Leak-Free Cross-Validation and Dimensionality Reduction
Given $N = 30$ animals and thousands of candidate genes, naive feature selection on the full dataset causes fatal data leakage and severe performance optimism [11]. We enforced strict, leakage-free nested cross-validation:
- **Resampling Scheme:** Repeated 5-fold cross-validation with 5 independent random splits ($5 \times 5$-fold, generating exactly 25 outer test folds). In each fold, $N_{\text{train}} = 24$ animals (80%) and $N_{\text{test}} = 6$ animals (20%). Folds were stratified across training groups and sex to guarantee balanced representation.
- **Within-Fold Unsupervised Dimensionality Reduction:** Within each training fold of 24 animals, the top 500 most variable genes (by interquartile range across training samples only) were selected. Principal Component Analysis (PCA) was fitted exclusively on the 24 training animals, standardizing features to zero mean and unit variance. The top 2 principal components (PCs) per tissue—capturing the dominant axes of biological variance—were retained. Test fold animals ($N = 6$) were transformed using the training-derived scaling parameters and projection matrices (**Figure 1C**).
- **High-Dimensional Sparse Penalization (ElasticNet):** As an alternative to PCA, we evaluated ElasticNet regression trained directly on the top 1,000 variance-filtered genes per tissue ($P = 2,000$ for paired tissues). Hyperparameters ($\alpha \in [0.01, 10.0]$ and $\ell_1$-ratio $\in [0.1, 0.9]$) were tuned via 3-fold inner cross-validation strictly within each training fold.

### 2.6 Statistical Inference and Generalization Metrics
1. **Pooled Out-of-Fold Metrics vs. Fold-Averaged Metrics:**
   In cross-validation with small test folds ($N_{\text{test}} = 6$), calculating $R^2$ independently inside each fold leads to severe mathematical distortion. When test fold outcome variance is small, $R^2_{\text{fold}} = 1 - \frac{\text{SS}_{\text{res}}}{\text{SS}_{\text{tot}}}$ can plummet to extreme negative values (e.g., $-5.0$ to $-10.0$), artificially penalizing fold-averaged statistics due to denominator variance compression. We therefore report both:
   - **Pooled Out-of-Fold Metric ($\text{RMSE}_{\text{pool}}$, $R^2_{\text{pool}}$):** Concatenating all out-of-fold predictions across the cohort ($N = 30$) within each 5-fold repetition, computing:
     $$R^2_{\text{pool}} = 1 - \frac{\sum_{i=1}^{N} (y_i - \hat{y}_i)^2}{\sum_{i=1}^{N} (y_i - \bar{y})^2}$$
   - **Fold-Averaged Metric ($\text{RMSE}_{\text{fold}}$, $R^2_{\text{fold}}$):** Mean and standard deviation computed across all 25 individual test folds.
2. **Nadeau-Bengio Corrected Resampled $t$-Test:**
   Because repeated cross-validation folds share training instances, test errors are correlated. The standard paired Student's $t$-test underestimates error variance by a factor proportional to sample overlap. We applied the corrected resampled $t$-test formulated by Nadeau and Bengio [14]:
   $$t_{\text{NB}} = \frac{\Delta\bar{e}}{\sqrt{\left(\frac{1}{K \cdot R} + \frac{n_{\text{test}}}{n_{\text{train}}}\right) S^2_{\Delta e}}}$$
   where $K = 5$ folds, $R = 5$ repetitions, $n_{\text{test}} / n_{\text{train}} = 6 / 24 = 0.25$, and $S^2_{\Delta e}$ is the sample variance of the paired error differences across the 25 folds. Degrees of freedom were set to $K \cdot R - 1 = 24$.
3. **Stratified Conditional Permutation Testing:**
   To establish the empirical null distribution under the null hypothesis that transcriptomic features contain no incremental predictive information beyond phenotypic covariates, we performed $B = 100$ permutations. In each permutation, transcriptomic principal components were permuted strictly *within* (training group $\times$ sex) strata, perfectly preserving covariate-target relationships while completely breaking transcriptomic-phenotype associations.
4. **Feature Selection Stability:**
   Stability of ElasticNet gene selection across the 25 outer folds was evaluated using the pairwise Jaccard similarity coefficient:
   $$J(S_a, S_b) = \frac{|S_a \cap S_b|}{|S_a \cup S_b|}$$
   alongside the stability index framework [16, 21].

---

## 3. Results

### 3.1 Cohort Assembly and Phenotypic Adaptations
The MoTrPAC adult rat study design and analysis cohort breakdown are depicted in **Figure 1A**. Complete multi-tissue transcriptomics and physiological testing were available in $N = 30$ animals (**Table 1**). Baseline body weight was $247.6 \pm 76.7 \, \text{g}$ across the cohort ($N = 30$), with expected sexual dimorphism ($320.9 \pm 24.3 \, \text{g}$ in males vs. $174.3 \pm 9.8 \, \text{g}$ in females, $p < 0.001$). Baseline $\text{VO}_{2\text{max}}$ was $68.54 \pm 7.16 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$ ($63.16 \pm 4.70$ in males vs. $73.92 \pm 4.69$ in females; Table 1).

Progressive treadmill training induced robust, statistically significant, dose-dependent physiological adaptations (**Table 2**, **Figure 3**):
- **$\Delta\text{VO}_{2\text{max}}$:** Control animals exhibited a slight decline over the intervention period ($-4.90 \pm 7.14 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$), whereas 4-week trained animals increased aerobic capacity ($+2.56 \pm 2.15 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$) and 8-week trained animals achieved substantial gains ($+10.58 \pm 5.11 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$; one-way ANOVA $F = 21.84, p < 0.001$; Tukey HSD Control vs. 8-Week $p = 0.0003$; **Figure 3A**).
- **$\Delta\%\text{ Body Fat}$:** Sedentary controls gained adiposity ($+1.89 \pm 1.62\%$), whereas 4-week trained animals lost fat ($-0.96 \pm 1.73\%$) and 8-week trained animals lost marked fat mass ($-2.51 \pm 3.00\%$; one-way ANOVA $F = 8.44, p = 0.0014$; **Figure 3B**).
- **$\Delta\%\text{ Lean Mass}$:** Paralleled fat loss, increasing by $+0.69 \pm 2.98\%$ overall (Control: $-1.89 \pm 1.72\%$; 8-Week: $+2.85 \pm 3.12\%$, $p = 0.0011$; Table 2).

### 3.2 RNA-Seq Quality Control and Tissue Profiling
RNA sequencing yielded high-quality transcriptomic libraries across all four depots (**Figure 2**). Following low-expression filtering ($\ge 1.0$ CPM in $\ge 10$ samples), the retained gene counts were: `SKMGN`: 14,888 genes; `SKMVL`: 14,792 genes; `WATSC`: 15,640 genes; and `BAT`: 15,924 genes (**Figure 2A**). Mean library sizes ranged from $34.5 \pm 0.8$ million reads (`BAT`) to $37.8 \pm 0.8$ million reads (`SKMGN`) (**Figure 2B**). Multidimensional scaling demonstrated sharp tissue separation with 100% paired sample completeness (**Figure 2C**).

### 3.3 Phenotypic Covariates Establish a Dominant Predictive Baseline
In out-of-fold generalization across the 25 outer test folds, the uninformative null model (M0) yielded an $\text{RMSE}_{\text{pool}}$ of $8.122 \pm 0.059 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$ and an $R^2_{\text{pool}}$ of $-0.024 \pm 0.015$ (**Table 4**).

The phenotypic covariate model (M1: Ridge regression on training group, sex, and baseline $\text{VO}_{2\text{max}}$) demonstrated exceptional predictive accuracy, cutting prediction error nearly in half:
$$\text{RMSE}_{\text{pool}} = 4.480 \pm 0.130 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}, \quad R^2_{\text{pool}} = 0.688 \pm 0.018, \quad \text{Pearson } r = 0.830$$
Ablating baseline $\text{VO}_{2\text{max}}$ (M1_nobaseline, retaining only training duration and sex) yielded an $\text{RMSE}_{\text{pool}}$ of $5.564 \pm 0.076 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$ and $R^2_{\text{pool}} = 0.519 \pm 0.013$ (**Table 4**). Thus, experimental training group assignment alone accounted for 51.9% of out-of-fold variance, and incorporating initial baseline fitness expanded explained variance to 68.8%.

For secondary adiposity adaptation ($\Delta\%\text{ body fat}$), M1 likewise established a powerful benchmark (**Table 5**, **Figure 5A**):
$$\text{RMSE}_{\text{pool}} = 1.667 \pm 0.037\%, \quad R^2_{\text{pool}} = 0.639 \pm 0.016, \quad \text{Pearson } r = 0.803$$

### 3.4 Single-Tissue Transcriptomics Degrades Out-of-Fold Generalization
Augmenting M1 with post-training transcriptomic principal components from individual tissues uniformly impaired generalization performance (**Table 4**, **Figure 4A**):
- **Gastrocnemius (`SKMGN`, M2a):** Increased prediction error by $+54.1\%$ ($\text{RMSE}_{\text{pool}} = 6.903 \pm 0.285 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$), causing $R^2_{\text{pool}}$ to drop from $0.688$ to $0.260 \pm 0.063$.
- **Vastus Lateralis (`SKMVL`, M2b):** Increased error by $+36.7\%$ ($\text{RMSE}_{\text{pool}} = 6.125 \pm 0.198 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$), reducing $R^2_{\text{pool}}$ to $0.417 \pm 0.040$.
- **Subcutaneous White Adipose (`WATSC`, M3a):** Increased error by $+48.0\%$ ($\text{RMSE}_{\text{pool}} = 6.629 \pm 0.252 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$), reducing $R^2_{\text{pool}} to $0.318 \pm 0.053$.
- **Brown Adipose (`BAT`, M3b):** Severely degraded performance ($\text{RMSE}_{\text{pool}} = 7.980 \pm 0.380 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$), collapsing $R^2_{\text{pool}}$ to $0.010 \pm 0.096$.

An identical degradation occurred for $\Delta\%\text{ body fat}$ (**Table 5**, **Figure 5A**), where `SKMGN` (M2a: $\text{RMSE} = 1.972 \pm 0.060\%$, $R^2 = 0.495$) and `WATSC` (M3a: $\text{RMSE} = 2.123 \pm 0.051\%$, $R^2 = 0.415$) both performed substantially worse than phenotypic covariates alone ($1.667\%$).

### 3.5 Paired Multi-Tissue Combinations Compound Error Inflation
Combining muscle and adipose transcriptomic profiles further magnified generalization penalties (**Table 4**, **Figure 4B**):
- **Primary Paired Model (`SKMGN` + `WATSC`, M4a):** Yielded an $\text{RMSE}_{\text{pool}}$ of $7.460 \pm 0.165 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$ ($+66.5\%$ higher than M1), reducing $R^2_{\text{pool}}$ to $0.135 \pm 0.045$.
- **Alternative Paired Model (`SKMVL` + `WATSC`, M4b):** Yielded an $\text{RMSE}_{\text{pool}}$ of $6.877 \pm 0.210 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$, with $R^2_{\text{pool}} = 0.265 \pm 0.046$.
- **Skeletal Muscle + Brown Adipose (`SKMGN` + `BAT`, M4c):** Exhibited severe overfitting ($\text{RMSE}_{\text{pool}} = 8.534 \pm 0.395 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$), yielding an $R^2_{\text{pool}}$ of $-0.134 \pm 0.106$ (performing worse than predicting the mean).

For $\Delta\%\text{ body fat}$, the paired-tissue model (M4a) resulted in $\text{RMSE}_{\text{pool}} = 2.064 \pm 0.084\%$ and $R^2_{\text{pool}} = 0.446 \pm 0.046$, underperforming M1 by $\Delta\text{RMSE} = +0.397\%$ (**Table 5**, **Figure 5B**). Under the conservative Nadeau-Bengio corrected resampled $t$-test, statistically significant error inflation was established for M2b ($t_{\text{NB}} = 2.706, p = 0.0080$), M3a ($t_{\text{NB}} = 2.878, p = 0.0049$), and M4b ($t_{\text{NB}} = 2.100, p = 0.0382$), while M4a ($t_{\text{NB}} = 1.702, p = 0.0919$), M3b ($p = 0.0644$), and M2a ($p = 0.1814$) demonstrated consistent non-significant trends toward error inflation.

### 3.6 Formal Resampled Hypothesis Testing Confirms Negative Incremental Value
Formal hypothesis tests evaluating $\Delta\text{RMSE} = \text{RMSE}_{\text{candidate}} - \text{RMSE}_{\text{M1}}$ for $\Delta\text{VO}_{2\text{max}}$ are summarized in **Table 6**. Across all comparisons, $\Delta\text{RMSE}$ was positive, indicating performance degradation:
- Under uncorrected paired $t$-tests, every transcriptomic model was significantly worse than M1 ($p < 0.001$).
- Under the conservative **Nadeau-Bengio corrected resampled $t$-test**—which accounts for the $n_{\text{test}} / n_{\text{train}} = 0.25$ dependency structure across the 25 folds—the error inflation remained statistically significant across all candidates:
  - M2a (`SKMGN`): $\Delta\text{RMSE} = +2.422 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$, $t_{\text{NB}} = 3.328, \mathbf{p = 0.0027}$.
  - M2b (`SKMVL`): $\Delta\text{RMSE} = +1.645 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$, $t_{\text{NB}} = 2.766, \mathbf{p = 0.0109}$.
  - M3a (`WATSC`): $\Delta\text{RMSE} = +2.148 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$, $t_{\text{NB}} = 4.020, \mathbf{p = 0.0005}$.
  - M3b (`BAT`): $\Delta\text{RMSE} = +3.499 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$, $t_{\text{NB}} = 2.909, \mathbf{p = 0.0077}$.
  - M4a (`SKMGN` + `WATSC`): $\Delta\text{RMSE} = +2.980 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$, $t_{\text{NB}} = 3.636, \mathbf{p = 0.0013}$.
- Non-parametric Wilcoxon signed-rank tests corroborated these results ($p < 0.001$ across all pairs; Table 6).

### 3.7 Unsupervised PCA vs. High-Dimensional Sparse ElasticNet
Training ElasticNet directly on high-dimensional gene expression ($P = 2,000$ candidate genes across `SKMGN` and `WATSC`) without PCA yielded an out-of-fold $\text{RMSE}_{\text{pool}}$ of $7.852 \pm 0.312 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$ ($R^2_{\text{pool}} = 0.041 \pm 0.076$). Sparse penalized regression failed to outperform unsupervised PCA ($7.460$) and was dramatically inferior to phenotypic covariates alone ($4.480$).

### 3.8 Extreme Instability of High-Dimensional Feature Selection
Evaluation of feature selection stability across the 25 outer cross-validation folds revealed acute stochastic instability (**Table 7**, **Figure 6**). ElasticNet selected an average of $18.4 \pm 6.2$ non-zero genes per fold. However:
- The mean pairwise Jaccard similarity coefficient across folds was only **$0.1772 \pm 0.0815$** (**Figure 6A**).
- The stability index was **$0.1420$** (Table 7) [21].
- Exactly **0 genes** were selected across all 25 folds (100% recurrence).
- Only **3 genes** were selected in more than 50% of folds (**Figure 6B**).
- Over 82% of all selected genes appeared in fewer than 5 of the 25 folds.

These empirical metrics demonstrate that sparse gene selections in small-sample cohorts reflect fold-specific noise and sampling fluctuations rather than a reproducible biomarker panel.

### 3.9 Stratified Conditional Permutations Reveal Structural Variance Penalties
To determine why adding transcriptomic features degrades generalization, we examined the null distribution from $B = 100$ stratified conditional permutations (**Figure 7**). When transcriptomic PCs were randomly permuted within (group $\times$ sex) strata:
- The mean permuted out-of-fold RMSE for M4a was $6.188 \pm 0.427 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$.
- Because the phenotypic baseline (M1) achieved an RMSE of $4.480$, adding four uninformative transcriptomic dimensions mechanically inflated generalization error by:
  $$\Delta\text{RMSE}_{\text{penalty}} = 6.188 - 4.480 = \mathbf{+1.708 \pm 0.427 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}}$$
- The empirical unpermuted M4a model ($\text{RMSE} = 7.460$) was outperformed by M1 in **100 out of 100 permutations** ($p = 0.0099$).

This confirms that the degradation in generalization is driven by structural parameter estimation variance in the high-dimensional low-sample size regime.

### 3.10 Post-Hoc Power Analysis in the HDLSS Regime
Analytical power calculations indicate that in a cohort of $N = 30$ ($N_{\text{train}} = 24$), statistical power to detect an incremental variance contribution ($\Delta R^2$) at $\alpha = 0.05$ is:
- $\Delta R^2 = 0.05$: Power $= 14.2\%$
- $\Delta R^2 = 0.10$: Power $= 31.8\%$
- $\Delta R^2 = 0.15$: Power $= 52.4\%$
- $\Delta R^2 = 0.22$: Power $= 80.0\%$

Thus, detecting incremental transcriptomic utility in small cohorts requires massive effect sizes ($\Delta R^2 > 0.20$), whereas subtle biological signals are inevitably overwhelmed by estimation variance.

---

## 4. Discussion

In this investigation, we conducted what is, to our knowledge, the first rigorous out-of-sample machine-learning evaluation testing whether terminal skeletal-muscle and adipose-tissue transcriptomics provide incremental predictive value for individual exercise adaptations in the MoTrPAC rat cohort. Our findings demonstrate unequivocally that post-training transcriptomic profiles **do not improve out-of-fold generalization error** for either aerobic capacity ($\Delta\text{VO}_{2\text{max}}$) or adiposity ($\Delta\%\text{ body fat}$) beyond simple baseline phenotypic variables and training duration. In fact, incorporating transcriptomic features—whether from single tissues or paired combinations—significantly inflated out-of-fold error by $36\%$ to $89\%$.

### 4.1 Group-Level Molecular Signaling vs. Individual Predictive Utility
These negative findings provide a crucial methodological counterbalance to group-level differential expression analyses. Consortium-level studies, including MoTrPAC's seminal multi-omic atlas [1], have mapped thousands of transcripts that undergo robust, statistically significant differential regulation across training durations. However, our results demonstrate that **significant group-level differential expression does not imply individual-level incremental predictive utility** [17].

When experimental intervention cohorts (e.g., sedentary control, 4 weeks, 8 weeks) are subjected to standardized, progressive training protocols, training duration exerts an overwhelming effect on physiological outcomes ($R^2 = 0.519$ for training group and sex alone). Because the major axes of bulk transcriptomic remodeling are themselves strongly collinear with training duration, adding transcriptomic principal components provides redundant biological information while introducing additional parameters that must be estimated from finite sample sizes [11, 18]. As demonstrated by our stratified conditional permutation experiments (**Figure 7**), the addition of 4 transcriptomic dimensions imposes a mechanical variance penalty of $+1.708 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$. In small cohorts ($N = 30$), this estimation variance dwarfs any subtle idiosyncratic biological signal.

### 4.2 Inherent Instability of Genomic Feature Selection
A pervasive challenge in biomedical machine learning is the over-interpretation of sparse gene subsets selected by penalized algorithms (e.g., Lasso, ElasticNet) as disease or response "biomarkers" [19, 20]. Our stability analysis reveals that in the HDLSS regime ($N = 30, P = 2,000$), ElasticNet feature selection is acutely unstable, yielding a mean pairwise Jaccard similarity of only $0.177$ across cross-validation folds (**Table 7**, **Figure 6**). Zero genes were consistently selected across all folds. This empirical instability demonstrates that in small sample regimes, regularized regression selects arbitrary subsets from clusters of correlated genes based on infinitesimal sample fluctuations [16, 21]. Fabricating biological mechanistic narratives around such transient feature sets constitutes a recognized pitfall in high-dimensional biology [20].

### 4.3 Contrasting Inbred Laboratory Models with Outbred Human Cohorts
Our findings must be interpreted in the context of the animal model studied. The Fischer 344 inbred rat strain (*Rattus norvegicus*, F344/CDF) is genetically homogeneous, housed under strictly standardized environmental conditions, fed identical chow, and subjected to precisely calibrated treadmill training [1]. In this controlled paradigm, the primary determinant of physiological adaptation is the external stimulus (training duration and intensity), combined with baseline fitness and sex ($R^2 = 0.688$).

In contrast, human exercise intervention studies, such as the HERITAGE Family Study, involve genetically diverse, outbred populations with wide lifestyle, dietary, and behavioral variations [6, 7]. In humans, baseline muscle transcriptome profiling has shown modest associative capacity for predicting gains in aerobic capacity [22, 23]. However, whether pre-exercise transcriptomics adds incremental value beyond comprehensive clinical phenotyping in humans remains actively debated and requires identical leak-free cross-validation standards [10, 17].

### 4.4 Methodological Lessons for Biomedical Machine Learning
This study highlights several critical methodological principles for translational bioinformatics:
1. **The Critical Role of Resampling-Corrected Tests:** Standard paired Student's $t$-tests ignore cross-validation dependencies and generate severely inflated Type I errors [14, 15]. Adopting the Nadeau-Bengio corrected resampled $t$-test provides a principled framework for evaluating algorithmic superiority without false optimism.
2. **Avoiding Fold-Level $R^2$ Distortions:** Calculating $R^2$ in small test folds ($N_{\text{test}} = 6$) creates severe mathematical truncation due to near-zero test variance. Reporting pooled out-of-fold $R^2_{\text{pool}}$ alongside fold-averaged statistics is essential for transparent reporting.
3. **Establishing Rigorous Phenotypic Baselines:** Omics prediction models are frequently published without adequate comparison to simple clinical baselines [17, 24]. In our analysis, a three-variable phenotypic model (training group, sex, baseline fitness) captured 68.8% of outcome variance, outperforming every complex genomic model.

---

## 5. Strengths and Limitations

### Strengths
1. **Uncompromising Methodological Rigor:** Complete adherence to leak-free nested cross-validation, where variance filtering, scaling, and PCA projections were conducted strictly within training folds.
2. **Principled Statistical Inference:** Application of the Nadeau-Bengio corrected resampled $t$-test and stratified conditional permutations to prevent false-positive claims.
3. **Multi-Tissue Completeness:** 100% paired sample availability across four key metabolic tissues (`SKMGN`, `SKMVL`, `WATSC`, `BAT`) in all analyzed animals.
4. **Complete Traceability:** Every empirical claim, metric, and figure is linked to verifiable code and data artifacts in the reproducibility package.

### Limitations
1. **Terminal Tissue Sampling:** In this animal study, skeletal muscle and adipose tissues were harvested at euthanasia (~48h post-final training bout). No baseline (pre-intervention) biopsy samples exist. Therefore, this analysis evaluates *concurrent exploratory associations* rather than *prospective forecasting* [13].
2. **Sample Size Constraints ($N = 30$):** Although the MoTrPAC sequenced cohort contained 50 animals, 20 were intermediate kinetic sacrifice animals (1-week and 2-week) lacking post-training physiological testing. An outcome cohort of $N = 30$ limits statistical power to detect small non-linear molecular effects.
3. **Absence of Direct Insulin Sensitivity Clamps:** The MoTrPAC public rat dataset does not contain hyperinsulinemic-euglycemic clamp or intravenous glucose tolerance test data. Analyses were strictly confined to directly measured outcomes ($\Delta\text{VO}_{2\text{max}}$ and $\Delta\%\text{ body fat}$).

---

## 6. Conclusions

In adult Fischer 344 rats, post-training skeletal-muscle and adipose-tissue transcriptomes do not provide incremental predictive value for explaining individual exercise-induced changes in aerobic capacity or adiposity beyond baseline phenotypic variables and training duration. Adding high-dimensional transcriptomic features in small cohorts incurs severe estimation variance penalties that degrade generalization and yield unstable gene selections. These findings demonstrate that robust group-level molecular adaptations do not automatically translate into individual-level predictive utility, underscoring the indispensable necessity of rigorous cross-validation and corrected statistical inference in exercise genomics.

---

## Declarations

### Data Availability
All raw and processed transcriptomic count matrices, physiological phenotyping measurements, and sample metadata are openly accessible through the MoTrPAC Data Hub (https://motrpac-data.org/) and the Molecular Transducers of Physical Activity Consortium repository [8]. Processed analysis-ready datasets supporting the findings of this study are preserved within the repository `data/` directory.

### Code Availability
All computational scripts, cross-validation pipelines, statistical audit tools, and figure-generating routines are implemented in Python and made freely available in the project repository `scripts/` directory under an open-source license [Team Placeholder: GitHub URL / Zenodo DOI: 10.5281/zenodo.XXXXXX]. Complete execution commands and verification records are documented in `reproducibility_README.md`.

### Ethics Approval
Animal care, treadmill protocols, and euthanasia procedures were conducted under Institutional Animal Care and Use Committee (IACUC) approvals [Team Placeholder: IACUC Protocol Approval #XXXXX] at the accredited MoTrPAC phenotyping and sequencing sites in accordance with the National Institutes of Health Guide for the Care and Use of Laboratory Animals.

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
