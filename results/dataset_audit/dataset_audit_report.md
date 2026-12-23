# Dataset Audit Report: Exercise-Induced Insulin-Sensitivity Prediction

**Study Title:** Evaluating the Incremental Predictive Value and Stability of Clinical, Single-Tissue, and Paired-Tissue Transcriptomic Models for Exercise-Induced Changes in Insulin Sensitivity  
**Stage:** Mandatory Stage 1 Audit  
**Date:** 2026-10-29  
**Auditor:** Antigravity Research Team (Biomedical ML & Bioinformatics Pipeline)

---

## 1. Executive Summary & Critical Milestone Decision

A comprehensive empirical audit of candidate datasets from the NCBI Gene Expression Omnibus (GEO) and associated peer-reviewed literature was conducted to assess feasibility for training four predictive models:
* **M1:** Clinical baseline variables only.
* **M2:** Clinical baseline variables + baseline skeletal-muscle expression.
* **M3:** Clinical baseline variables + baseline adipose expression.
* **M4:** Clinical baseline variables + baseline skeletal-muscle expression + baseline adipose expression.

### Milestone Decision: **STOP BEFORE MODEL TRAINING**
In accordance with mandatory research instructions:
> *"If matched outcomes cannot be obtained, STOP before prediction-model training and report the missing requirements. Never infer participant-level outcomes from group averages."*

Neither candidate dataset (**GSE224310** nor **GSE72462**) contains matched, individual participant-level continuous insulin-sensitivity outcomes ($\Delta \text{Insulin Sensitivity} = \text{Follow-up} - \text{Baseline}$) in the publicly accessible records. Inferring individual participant outcomes from published cohort-level summary statistics (e.g., mean $\pm$ SD) is scientifically invalid and strictly prohibited. Consequently, **zero participants are currently eligible for training models M1, M2, M3, or M4**, and the pipeline halts at Stage 1 pending data acquisition or formal data access requests.

---

## 2. Dataset Overview & Provenance

| Feature / Metadata | Primary Candidate: GSE224310 | Secondary Candidate: GSE72462 |
| :--- | :--- | :--- |
| **GEO Series Accession** | [GSE224310](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE224310) (SuperSeries) | [GSE72462](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE72462) (SubSeries) |
| **SubSeries Accessions** | GSE161749 (Muscle BL & Post), GSE161750 (Muscle Acute), GSE208032 (SAT BL, Post, Acute) | None |
| **Associated BioProject** | PRJNA930558 | PRJNA294095 |
| **Platform Accession** | GPL23159 | GPL17586 |
| **Platform Title** | [Clariom_S_Human] Affymetrix Human Clariom S Array | [HuGene-1_0-st] Affymetrix Human Gene 1.0 ST Array |
| **Organism** | *Homo sapiens* | *Homo sapiens* |
| **Primary Reference(s)** | Pillon et al. / Hoffmann et al., *Int J Obes (Lond)* 2023 ([PMID 36774413](https://pubmed.ncbi.nlm.nih.gov/36774413/), [PMC10113153](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10113153/)); Hoffmann et al., *JCEM* 2020 ([PMID 32827042](https://pubmed.ncbi.nlm.nih.gov/32827042/)) | Böhm et al., *Diabetes* 2016 ([PMID 27358493](https://pubmed.ncbi.nlm.nih.gov/27358493/)); re-analyzed in *JCEM* 2024 ([PMID 37988600](https://pubmed.ncbi.nlm.nih.gov/37988600/), [PMC11031218](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11031218/)) |
| **Exercise Intervention** | 8-week supervised aerobic endurance training (3 sessions/week, cycling + treadmill, 80% $\text{VO}_{2\text{peak}}$) | 8-week supervised aerobic endurance training (3 sessions/week, 30 min cycle + 30 min treadmill, 80% $\text{VO}_{2\text{max}}$) |
| **Source Files Audited** | `GSE224310_series_matrix.txt.gz`, `GSE161749_series_matrix.txt.gz`, `GSE161750_series_matrix.txt.gz`, `GSE208032_series_matrix.txt.gz`, `GSE224310_RAW.tar` (filelist), Springer/PMC supplementary files (`41366_2023_1271_MOESM1-6`) | `GSE72462_series_matrix.txt.gz`, `GSE72462_RAW.tar` (filelist), PubMed Central XML & tables (`PMC11031218`) |

---

## 3. Sample and Participant Accounting

### 3.1 GSE224310 (Primary Candidate)

* **Total Samples:** 151 microarray profiles across 25 unique human participants.
* **Participant Identifiers:** Explicitly documented in `source_name_ch1` and sample titles: `subject 50` through `subject 74` ($n = 25$).
* **Tissue Availability:**
  * **Skeletal Muscle:** 97 samples from vastus lateralis biopsies.
  * **Subcutaneous Adipose Tissue (SAT):** 54 samples from periumbilical needle aspiration biopsies.
* **Timepoints Profiled:**
  1. *Baseline (Untrained, rested state):* 60 min after 75-g OGTT, 8 days pre-intervention.
  2. *Baseline Acute (Untrained, post-exercise):* 60 min after a single acute 30-min exercise bout.
  3. *Post-Training (Trained, rested state):* 60 min after 75-g OGTT, 5 days post-intervention.
  4. *Post-Training Acute (Trained, post-exercise):* 60 min after the final 30-min exercise bout.

#### Breakdown of Samples by Tissue and Condition (GSE224310):
| Tissue | Baseline (Rested) | Baseline Acute | Post-Training (Rested) | Post-Training Acute | Total Samples |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Skeletal Muscle** | 25 | 25 | 24 | 23 | **97** |
| **Adipose Tissue (SAT)** | 13 | 12 | 14 | 15 | **54** |
| **Total** | **38** | **37** | **38** | **38** | **151** |

#### Baseline Expression Completeness by Participant:
* **Baseline Muscle Expression:** Complete for **25 / 25** participants (Subjects 50–74).
* **Baseline Adipose Expression:** Available for **13 / 25** participants (Subjects 52, 53, 54, 57, 58, 59, 60, 64, 65, 66, 68, 71, 73).
* **Paired Baseline Muscle + Adipose Expression:** Exactly **13 / 25** participants have both baseline tissues profiled.
* **Missingness:** 12 participants (Subjects 50, 51, 55, 56, 61, 62, 63, 67, 69, 70, 72, 74) lack baseline subcutaneous adipose tissue microarray data.

---

### 3.2 GSE72462 (Secondary Candidate)

* **Total Samples:** 36 microarray profiles across 18 unique human participants.
* **Participant Identifiers:** Documented as `subject 2` through `subject 20` (excluding subjects 1 and 15; $n = 18$).
* **Tissue Availability:**
  * **Skeletal Muscle:** 36 samples (18 Baseline, 18 Post-intervention).
  * **Adipose Tissue:** **0 samples** (Adipose tissue was not profiled in GSE72462).
* **Timepoints Profiled:**
  * Baseline (pre-intervention resting biopsy): $n = 18$.
  * Post-intervention (8 weeks endurance training resting biopsy): $n = 18$.

---

## 4. Clinical Outcomes & Participant-Matching Status

### 4.1 Insulin-Sensitivity Target Evaluation

The target variable specified for this investigation is:
$$\Delta \text{Insulin Sensitivity} = \text{Follow-up Insulin Sensitivity} - \text{Baseline Insulin Sensitivity}$$

#### GSE224310 Audit Findings:
1. **GEO Series Matrix & Sample Records:**
   * Contains zero individual-level clinical columns (no age, sex, BMI, fasting glucose, fasting insulin, or OGTT parameters per GSM record).
   * Sample characteristics contain only tissue identifiers (`tissue: muscle` or `tissue: Subcutaneous adipose tissue`).
   * Protocol text confirms that a 75-g oral glucose tolerance test (OGTT) was administered pre-intervention and 5 days post-intervention, and insulin sensitivity was computed using the Matsuda index ($\text{ISI}_{\text{Mats}}$).
2. **Published Literature & Supplementary Records (PMC10113153):**
   * Supplementary Table S1 (`41366_2023_1271_MOESM5_ESM.docx`) reports clinical parameters for an $n = 14$ participant subset:
     * Baseline $\text{ISI}_{\text{Mats}}$: $9.73 \pm 5.75$ (range: 3.89 – 27.00).
     * Post-training $\text{ISI}_{\text{Mats}}$: $10.00 \pm 4.98$ (range: 4.47 – 21.40).
     * Age: $27.90 \pm 4.11$ years (range: 19.0 – 35.0).
     * BMI: $31.20 \pm 3.67\ \text{kg/m}^2$ (range: 27.5 – 40.0).
   * **Limitation:** Table S1 provides only cohort-level summary statistics (Mean $\pm$ SD and range). **No individual participant-level table or mapping linking Subject ID to continuous $\text{ISI}_{\text{Mats}}$ exists in the public domain.**

#### GSE72462 Audit Findings:
1. **GEO Series Matrix & Sample Records:**
   * Sample characteristics provide discrete metadata:
     * Sex: 12 female, 6 male.
     * Age: Range 24 to 64 years.
     * Insulin sensitivity: **Ternary categorical label only**:
       * `insulin sensitivity: high-responder` ($n = 7$ participants, 14 samples).
       * `insulin sensitivity: low-responder` ($n = 4$ participants, 8 samples).
       * `insulin sensitivity: non-responder` ($n = 7$ participants, 14 samples).
   * **No continuous baseline, follow-up, or delta insulin-sensitivity values** (e.g., continuous Matsuda index or clamp-derived glucose infusion rate) are provided in the GEO matrix or sample records.
2. **Published Literature & Supplementary Records (Böhm et al., 2016; JCEM 2024 PMC11031218):**
   * High responders were defined as individuals exhibiting a $\ge 15\%$ increase in Matsuda index; low responders exhibited a decline.
   * Table 1 of PMC11031218 presents aggregated group statistics ($\text{RES}\ n = 11$, $\text{LRE}\ n = 7$):
     * Pre $\text{ISI}_{\text{Mats}}$: $\text{RES} = 7.33 \pm 3.09$; $\text{LRE} = 10.9 \pm 7.27$.
     * Post $\text{ISI}_{\text{Mats}}$: $\text{RES} = 9.97 \pm 4.52$; $\text{LRE} = 8.67 \pm 5.55$.
   * **Limitation:** Individual participant continuous numerical values are omitted from open supplementary files.

---

## 5. Model Eligibility Assessment

The study protocol specifies four nested models:
* **M1:** Clinical baseline variables only.
* **M2:** Clinical baseline variables + baseline skeletal-muscle expression.
* **M3:** Clinical baseline variables + baseline adipose expression.
* **M4:** Clinical baseline variables + baseline skeletal-muscle expression + baseline adipose expression.

### Detailed Eligibility Matrix:

| Model Requirement | GSE224310 (Primary) | GSE72462 (Secondary) | Combined Cohort Status |
| :--- | :---: | :---: | :---: |
| **Participants with Baseline Muscle Expression** | 25 | 18 | 43 |
| **Participants with Baseline Adipose Expression** | 13 | 0 (Not profiled) | 13 |
| **Participants with Paired Baseline Expression (Muscle + Adipose)** | 13 | 0 | 13 |
| **Participants with Continuous Baseline & Follow-up Insulin Sensitivity** | **0** (Only group summary published) | **0** (Only 3-class categorical label) | **0** |
| **Eligible for M1 (Clinical Only)** | **0** | **0** (Continuous $\Delta$ unavailable) | **0** |
| **Eligible for M2 (Clinical + Muscle)** | **0** | **0** (Continuous $\Delta$ unavailable) | **0** |
| **Eligible for M3 (Clinical + Adipose)** | **0** | **0** (No adipose tissue) | **0** |
| **Eligible for M4 (Clinical + Paired Tissues)** | **0** | **0** (No adipose tissue & no continuous $\Delta$) | **0** |

---

## 6. Identification of Critical Data Limitations

1. **Absence of Participant-Level Clinical Phenotypes in GEO:**
   The depositors of GSE224310 and GSE72462 adhered to minimal GEO submission criteria for microarray raw CEL and matrix files, but omitted individual phenotypic sheets (containing individual Matsuda indices, fasting glucose, fasting insulin, BMI, and age).
2. **Adipose Tissue Absence in GSE72462:**
   GSE72462 is strictly a skeletal muscle microarray dataset. Models M3 (adipose alone) and M4 (paired tissues) are structurally impossible using GSE72462.
3. **Categorical vs Continuous Outcomes in GSE72462:**
   GSE72462 provides categorical labels (`high-responder`, `low-responder`, `non-responder`). Discretized response categories cannot substitute for continuous $\Delta \text{Insulin Sensitivity}$ without violating the research objective and introducing artificial threshold bias.
4. **Cohort Size and Missingness in GSE224310:**
   Even if individual phenotypes were obtained:
   * Muscle baseline is available for $n = 25$.
   * Adipose baseline is available for only $n = 13$ (48% missingness at baseline for adipose).
   * M4 would be constrained to a maximum sample size of $n = 13$, demanding rigorous nested cross-validation safeguards against high-dimensional overfitting ($p \gg n$).

---

## 7. Mandatory Stopping Protocol & Requirements for Progression

Because matched individual-level continuous insulin-sensitivity outcomes cannot be obtained from the public repository files, **all prediction-model training (Stages 4–7) is paused immediately**.

### Data Requirements to Resume Modeling:
To proceed to Stage 2 (Participant Matching & Outcome Validation) and Stage 3 (Preprocessing Pipeline):
1. **Participant-Level Phenotype Matrix:**
   A secure, authenticated clinical mapping table from the study investigators (or institutional data repository) providing:
   * `Subject_ID` (matching subjects 50–74 for GSE224310 or subjects 2–20 for GSE72462).
   * Baseline Matsuda index ($\text{ISI}_{\text{Mats}}$).
   * Post-intervention (8-week) Matsuda index ($\text{ISI}_{\text{Mats}}$).
   * Baseline clinical covariates (Age, Sex, Baseline BMI, Baseline $\text{VO}_{2\text{peak}}$, Fasting Blood Glucose, Fasting Serum Insulin).
2. **Harmonization Protocol (if combining cohorts):**
   GSE224310 was profiled on Affymetrix Clariom S arrays (GPL23159), whereas GSE72462 was profiled on Affymetrix Human Gene 1.0 ST arrays (GPL17586). If both cohorts were to be utilized, probe-to-gene symbol re-annotation and batch harmonization (e.g., ComBat or empirical Bayes adjustments fitted strictly on training splits) would be required.

---

## 8. Summary Audit Conclusion

The data audit has successfully established the exact sample counts, tissue distributions, and biological identifiers present in GEO. It reveals that while the transcriptomic data for muscle ($n = 25$) and adipose ($n = 13$) are accessible, the essential continuous physiological outcomes required for machine learning prediction are absent from public repositories. In strict compliance with the scientific integrity mandate, the project stops at Stage 1 and awaits user guidance or external clinical data provision.
