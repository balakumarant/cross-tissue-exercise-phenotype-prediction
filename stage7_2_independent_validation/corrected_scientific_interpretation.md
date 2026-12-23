# Stage 7.2 Corrected Scientific Interpretation & Manuscript Recommendations

**Purpose**: Provide authoritative, methodologically sound revisions to the scientific interpretation and narrative text for the manuscript, harmonizing findings across Stages 3 through 7.2.

---

## 1. Key Misconceptions Corrected by the Independent Audit

| Audit Topic | Prior Misconception / Imprecise Framing | Corrected Scientific Reality |
| :--- | :--- | :--- |
| **Model Optimization** | "Tuned Ridge improved $R^2$ to $0.708$, representing a true performance breakthrough towards $0.80$." | **Sampling Variation**: Tuned Ridge with $\alpha = 0.1$ reduces shrinkage bias towards OLS, but the $+0.020$ gain in $R^2$ is not statistically significant at the animal level ($p = 0.599$). The baseline model ($R^2 \approx 0.69$) already captures the primary predictable signal. |
| **Sex Interaction** | "Significant sex dimorphism in training adaptation demonstrates distinct lipolytic mechanisms." | **Exploratory Post Hoc Finding**: The Group $\times$ Sex interaction for body fat ($p = 0.031$) was discovered during an exploratory screen of 7 feature sets without multiple testing correction. It does not reach significance under Bonferroni correction ($p > 0.0071$) and is not significant across individual animal errors ($p = 0.161$). |
| **Measurement Noise Floor** | "A 5–8% test-retest CV mathematically establishes an empirical prediction floor of $\sim 4.3$ mL/kg/min for $\Delta\text{VO}_{2\text{max}}$." | **Unverified Extrapolation**: No duplicate test-retest treadmill measurements exist in the MoTrPAC rat cohort. While external literature indicates substantial technical variability in indirect calorimetry, an empirical noise floor cannot be established from this dataset. |
| **Transcriptomic Utility** | "Transcriptomics failed, showing that skeletal muscle and adipose gene expression are irrelevant to exercise adaptation." | **High-Dimension Generalization Penalty ($p \gg N$)**: Consortial studies prove exercise profoundly alters gene expression. However, with $N = 30$ animals and $>60,000$ transcripts, added molecular features drastically inflate prediction variance, preventing out-of-sample prognostic utility. |

---

## 2. Harmonized Model Framing for the Manuscript

### Primary Model Hierarchy
The manuscript should present a clean, transparent, two-tiered structure:

1. **Tier 1 — Confirmatory Benchmark Model (Baseline M1)**:
   - **Specification**: Penalized Ridge regression ($\alpha = 1.0$) on prespecified design variables: Training Group (Control, 4w, 8w), Biological Sex, and Pre-Exercise Baseline Physiological State.
   - **Primary Metric**: Out-of-fold $\text{RMSE} = 4.48 \pm 0.13$ mL/kg/min, $R^2 = 0.688 \pm 0.018$, Pearson $r = 0.840$.
   - **Status**: The primary, pre-registered, robust foundation of the paper.

2. **Tier 2 — Exploratory Sensitivity & Refinement Analyses**:
   - **Tuning Sensitivity**: Relaxing regularization ($\alpha = 0.1$) yields $\text{RMSE} = 4.33 \pm 0.20$ mL/kg/min ($R^2 = 0.708$), demonstrating that the primary finding is robust to hyperparameter specification.
   - **Interaction Explorations**: For body fat, evaluating Training Group $\times$ Sex interactions improves out-of-fold fit to $\text{RMSE} = 1.53 \pm 0.03\%$ ($R^2 = 0.698$), generating an interesting biological hypothesis regarding sex-divergent adiposity changes during extended training.
   - **Transcriptomic Null Finding**: Rigorous testing across 10 distinct molecular feature strategies (single-tissue PCs, multi-tissue PCs, ElasticNet, and PLS) confirms that molecular profiling does not improve out-of-sample individual adaptation prediction over simple phenotypic measures.

---

## 3. Recommended Manuscript Language Revisions

### Revised Abstract Text
> *"Using 20 repeated runs of 5-fold cross-validation in the MoTrPAC adult rat endurance-training cohort ($N = 30$), prespecified phenotypic variables (training duration, biological sex, and pre-exercise baseline capacity) accounted for $68.8 \pm 1.8\%$ of out-of-fold variance in $\Delta\text{VO}_{2\text{max}}$ (RMSE: $4.48 \pm 0.13$ mL/kg/min). Systematic optimization of regularization parameters slightly refined out-of-fold performance ($R^2 = 0.708 \pm 0.028$, RMSE: $4.34 \pm 0.20$ mL/kg/min), though paired animal-level testing indicated this difference was within sampling variability ($p = 0.599$). Incorporating post-intervention transcriptomics across skeletal muscle and adipose tissues severely degraded out-of-fold generalization ($R^2$ ranging from $0.187$ to $0.430$), driven by variance inflation in high-dimensional low-sample-size regimes ($p \gg N$). These findings demonstrate that while endurance exercise induces extensive multi-tissue transcriptional remodeling, terminal transcriptomic profiles provide no incremental prognostic value for predicting individual exercise adaptations beyond baseline physiological characteristics in small cohorts."*

### Revised Discussion Text
> *"Our findings caution against premature assumptions that high-throughput omics will automatically improve individual exercise outcome prediction in preclinical cohorts. In our cohort of 30 rats, the simple combination of exercise dose, sex, and baseline fitness established a strong predictive baseline ($R^2 \approx 0.69$). Adding unsupervised molecular components sharply inflated prediction error, a classic manifestation of the curse of dimensionality when $p \gg N$. Furthermore, while exploratory post hoc modeling revealed a potential interaction between biological sex and 8-week training on body fat reduction ($\beta^* = -1.02, p = 0.031$), this association requires prospective validation. Finally, because replicate treadmill tests were not performed within this cohort, technical measurement error cannot be directly decoupled from biological response variation. Future investigations aiming to discover true molecular predictors of trainability must prioritize pre-exercise baseline biopsies and substantially larger, outbred cohorts."*
