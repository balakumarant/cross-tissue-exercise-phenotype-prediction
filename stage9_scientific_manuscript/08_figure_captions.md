# Publication Figure Captions & Legends

**Manuscript Title**: Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Journal Target Standard**: Peer-Reviewed SCI/SCIE Exercise Physiology & Computational Biology  
**Last Updated**: October 30, 2026  

---

### Figure 1. Study design, consortium provenance, and multi-tissue transcriptomic modeling workflow.
**(A)** Overview of the Molecular Transducers of Physical Activity Consortium (MoTrPAC) six-month endurance exercise training study in adult Fischer 344 (*Rattus norvegicus*) rats. Of 147 consortium-registered rats, 50 animals underwent paired RNA sequencing across four distinct metabolic and locomotor tissue depots (gastrocnemius skeletal muscle [SKMGN], vastus lateralis skeletal muscle [SKMVL], subcutaneous white adipose tissue [WATSC], and brown adipose tissue [BAT]).  
**(B)** Cohort selection flowchart detailing the exclusion of early-sacrifice animals ($N=20$; 1-week and 2-week endurance groups, $n=10$ each) due to the programmed absence of post-training physiological follow-up tests, yielding an outcome-complete modeling cohort of $N=30$ animals (10 sedentary controls, 10 4-week trained, 10 8-week trained; perfectly balanced with 5 females and 5 males per group).  
**(C)** Machine learning and statistical validation architecture. Phenotypic baseline predictors and transcriptomic features were evaluated under a 20-repeat 5-fold stratified cross-validation design (100 outer test folds; 24 training and 6 test animals per fold) with strict within-fold preprocessing, preventing data leakage. Model M1 established the baseline physiological benchmark, against which single-tissue (M2a, M2b, M3a, M3b) and multi-tissue (M4a–M4d) principal component representations were rigorously compared.

---

### Figure 2. Baseline physiological characteristics and progressive adaptation across endurance training groups.
**(A)** Baseline distribution of body weight (g), maximal oxygen uptake ($\text{VO}_{2\text{max}}$, mL·kg⁻¹·min⁻¹), and body fat percentage (%) across female ($n=15$) and male ($n=15$) Fischer 344 rats prior to exercise intervention (Week 0). Males exhibited significantly greater baseline body mass ($320.91 \pm 24.25$ g vs. $174.31 \pm 9.78$ g; $p < 10^{-12}$) and adiposity ($13.71 \pm 1.25\%$ vs. $11.55 \pm 1.19\%$), while females exhibited higher mass-normalized baseline $\text{VO}_{2\text{max}}$ ($73.92 \pm 4.69$ vs. $63.16 \pm 4.70$ mL·kg⁻¹·min⁻¹).  
**(B)** Progressive adaptive changes in $\Delta\text{VO}_{2\text{max}}$ (mL·kg⁻¹·min⁻¹) by training group (Sedentary Control: $-4.90 \pm 7.14$; 4-Week Trained: $+2.56 \pm 2.15$; 8-Week Trained: $+10.58 \pm 5.11$). Individual trajectories illustrate marked progressive aerobic gains with minimal response heterogeneity in 4-week animals and expanded dynamic range at 8 weeks.  
**(C)** Concurrent changes in adiposity ($\Delta\%$ Body Fat, percentage points) across training groups (Sedentary Control: $+1.89 \pm 1.62\%$; 4-Week Trained: $-0.96 \pm 1.73\%$; 8-Week Trained: $-2.51 \pm 3.00\%$). Data points represent individual animals ($N=30$), overlaid with mean $\pm$ standard deviation bars.

---

### Figure 3. Primary physiological benchmark model (Model M1) out-of-fold predictive performance.
**(A)** Scatter plot of observed versus out-of-fold predicted $\Delta\text{VO}_{2\text{max}}$ (mL·kg⁻¹·min⁻¹) from Model M1 (Ridge regression, $\alpha=1.0$, input covariates: 4-week dummy, 8-week dummy, male sex indicator, and standardized baseline $\text{VO}_{2\text{max}}$). Points depict consensus out-of-fold predictions pooled across 20 repeated cross-validation runs ($N=30$; repeat-mean $\text{RMSE} = 4.4805 \pm 0.1335$ mL·kg⁻¹·min⁻¹, repeat-mean $R^2 = 0.6882 \pm 0.0187$, pooled $\text{RMSE} = 4.4565$, pooled $R^2 = 0.6918$, Pearson $r = 0.8423$). The solid diagonal represents perfect concordance ($y=x$); dashed gray boundaries depict exploratory descriptive 95% error bands ($\pm 8.79$ mL·kg⁻¹·min⁻¹).  
**(B)** Scatter plot of observed versus out-of-fold predicted $\Delta\%$ Body Fat (percentage points) from Model M1 (repeat-mean $\text{RMSE} = 1.6668 \pm 0.0381\%$ pts, repeat-mean $R^2 = 0.6393 \pm 0.0166$, pooled $\text{RMSE} = 1.6588\%$ pts, pooled $R^2 = 0.6429$, Pearson $r = 0.8059$, exploratory 95% error band $\pm 3.27\%$ pts).  
**(C)** Standardized model regression coefficients ($\beta$) for Model M1 across both target outcomes. The 8-week training group represents the dominant positive driver of $\Delta\text{VO}_{2\text{max}}$ and negative driver of $\Delta\%$ Body Fat, while baseline outcome levels exhibit strong negative feedback coefficients indicative of regression to the mean and biological ceiling effects.

---

### Figure 4. Out-of-fold predictive performance comparison between physiological benchmark and single-tissue transcriptomic models.
**(A)** Generalization performance for $\Delta\text{VO}_{2\text{max}}$ across Model M1 (physiological benchmark, $R^2 = 0.6882 \pm 0.0187$), Model M1 without baseline ($R^2 = 0.519 \pm 0.013$), and single-tissue transcriptomic extensions incorporating the top two fold-fitted principal components: gastrocnemius (M2a_SKMGN, $R^2 = 0.260 \pm 0.052$), vastus lateralis (M2b_SKMVL, $R^2 = 0.417 \pm 0.041$), subcutaneous white fat (M3a_WATSC, $R^2 = 0.318 \pm 0.045$), and brown adipose tissue (M3b_BAT, $R^2 = 0.010 \pm 0.077$).  
**(B)** Root mean squared error ($\text{RMSE}$, mL·kg⁻¹·min⁻¹) distributions across 100 outer test folds. All single-tissue transcriptomic models yielded statistically significant increases in generalization error relative to Model M1 (Nadeau–Bengio corrected resampled $t$-test: M2a $p = 0.0027$; M2b $p = 0.0109$; M3a $p = 0.0005$; M3b $p = 0.0077$). Boxplots depict median, interquartile range (IQR), and 1.5 $\times$ IQR whiskers across repeated folds.

---

### Figure 5. Incremental predictive utility of multi-tissue transcriptomic combinations and adiposity models.
**(A)** Incremental out-of-fold predictive utility ($\Delta R^2 = R^2_{\text{transcriptomic}} - R^2_{\text{M1}}$) for $\Delta\text{VO}_{2\text{max}}$ across paired multi-tissue combinations: gastrocnemius + white fat (M4a, $\Delta R^2 = -0.553 \pm 0.080$), vastus lateralis + white fat (M4b, $\Delta R^2 = -0.382 \pm 0.057$), gastrocnemius + brown fat (M4c, $\Delta R^2 = -0.822 \pm 0.137$), and vastus lateralis + brown fat (M4d, $\Delta R^2 = -0.674 \pm 0.070$). All configurations exhibit negative incremental predictive value ($\Delta R^2 < 0$), driven by estimation variance in small sample regimes.  
**(B)** Comparative model performance for $\Delta\%$ Body Fat, illustrating that while M2a (gastrocnemius, $R^2 = 0.495 \pm 0.031$) and M4a (muscle + white fat, $R^2 = 0.446 \pm 0.047$) explain moderate variance, neither surpasses the parsimonious physiological benchmark M1 ($R^2 = 0.6393 \pm 0.0166$).

---

### Figure 6. High-dimensional feature selection instability and gene selection frequency across cross-validation folds.
**(A)** Distribution of pairwise Jaccard similarity coefficients across 25 training folds for ElasticNet feature selection applied to gastrocnemius transcriptomes (13,774 genes, $\alpha=0.5$, $\ell_1 \text{ ratio}=0.7$). The mean Jaccard stability was $0.1772 \pm 0.0815$ (median $= 0.1618$; range: $0.0373$–$0.5981$), falling substantially below the accepted robustness threshold of $0.50$.  
**(B)** Gene selection frequency histogram across cross-validation folds. Zero genes were selected in 100% of folds, and only 3 genes were selected in $>50\%$ of folds, demonstrating that high-dimensional sparse penalization in $N=24$ training splits selects idiosyncratic noise features rather than a stable biological biomarker panel.

---

### Figure 7. Exploratory association analyses, sex interactions, and conditioning diagnostics.
**(A)** Sex-stratified physiological response trajectories. In $\Delta\text{VO}_{2\text{max}}$, males and females followed parallel training slopes. In $\Delta\%$ Body Fat, males exhibited an exploratory accentuated reduction after 8 weeks ($\gamma_{8\text{w} \times \text{male}} = -2.75$ percentage points; standard error $= 1.20$, unadjusted $p = 0.0310$, robust HC3 $p = 0.0298$). This interaction was non-significant under the Bonferroni multiple-testing threshold ($\alpha = 0.0071$) and failed to improve out-of-fold generalization (paired MSE $p = 0.1612$).  
**(B)** Singular value decomposition (SVD) spectrum of the Model M1 design matrix ($\mathbf{X} \in \mathbb{R}^{30 \times 5}$), demonstrating full mathematical rank ($5$) and condition numbers well within safety boundaries ($\kappa = 4.79$ for $\Delta\text{VO}_{2\text{max}}$ and $\kappa = 4.57$ for $\Delta\%$ Body Fat; threshold $\kappa < 30$), confirming numerical stability.
