# Feasibility Report: Public-Data Feasibility for the AAGMEx Study

**Investigation:** Feasibility Verification of the AAGMEx Cohort for Predicting Insulin Sensitivity  
**Candidate Accessions:** [GSE95674](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE95674) (Subcutaneous Adipose), [GSE95675](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE95675) (Skeletal Muscle), [GSE95676](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE95676) (SuperSeries)  
**Primary Reference:** Sharma NK, Sajuthi SP, Chou JW, et al. *Tissue-Specific and Genetic Regulation of Insulin Sensitivity-Associated Transcripts in African Americans*. J Clin Endocrinol Metab. 2016;101(4):1455-1468. [PMID: 26789776](https://pubmed.ncbi.nlm.nih.gov/26789776/), [PMC4880154](https://pmc.ncbi.nlm.nih.gov/articles/PMC4880154/)  
**Date:** 2026-10-29  
**Auditor:** Antigravity Research Team (Biomedical ML & Bioinformatics Pipeline)

---

## 1. Executive Summary & Final Recommendation

### Final Decision: **NO-GO**
* **Prediction Models Cannot Be Trained on Publicly Downloadable Data Alone.**
* While sample-level pairing between subcutaneous adipose tissue and skeletal muscle is technically feasible for **251 participants** via documented sample titles in GEO, **participant-level numerical insulin sensitivity ($S_I$, Matsuda index, HOMA-IR) and body mass index (BMI) are completely withheld from the public GEO submission and public open-access downloads**.
* Furthermore, the AAGMEx cohort is a **cross-sectional, observational clinical study** conducted in resting, non-diabetic African Americans. It is **NOT an exercise intervention study**. There are no exercise training bouts, no post-intervention follow-up timepoints, and no measurements of exercise-induced change in insulin sensitivity ($\Delta S_I$).

---

## 2. Direct URLs of Inspected Resources

1. **GEO Series Matrix Files:**
   * GSE95674 (Adipose): `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE95nnn/GSE95674/matrix/GSE95674_series_matrix.txt.gz`
   * GSE95675 (Muscle): `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE95nnn/GSE95675/matrix/GSE95675_series_matrix.txt.gz`
2. **GEO Full Metadata Records (CGI text):**
   * GSE95674: `https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE95674&targ=self&form=text&view=full`
   * GSE95675: `https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE95675&targ=self&form=text&view=full`
   * GSE95676 (SuperSeries): `https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE95676&targ=self&form=text&view=full`
3. **GEO Supplementary File Manifests & Matrices:**
   * GSE95674 Supplementary Directory: `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE95nnn/GSE95674/suppl/`
     * `GSE95674_non-normalized_adipose.txt.gz`
     * `GSE95674_normalized_matrix_adipose.txt.gz`
   * GSE95675 Supplementary Directory: `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE95nnn/GSE95675/suppl/`
     * `GSE95675_non-normalized_muscle.txt.gz`
     * `GSE95675_normalized_matrix_muscle.txt.gz`
4. **Primary Publication & PMC Records:**
   * Full text and tables: `https://pmc.ncbi.nlm.nih.gov/articles/PMC4880154/`
   * Publisher DOI record: `https://doi.org/10.1210/jc.2015-3336`
   * Supplemental file link cited in PMC: `http://press.endocrine.org/doi/suppl/10.1210/jc.2015-3336/suppl_file/jc-15-3336.pdf` (Archived Endocrine Society endpoint; currently redirected through Oxford Academic).

---

## 3. Systematic Answers to Required Questions

### Q1: Can adipose and muscle samples be matched to the same individual using documented sample metadata?
**Answer: YES.**
* In `GSE95674` (subcutaneous adipose, $n = 256$), sample titles directly encode the participant identifier in the format `AA#####` (e.g., `AA11065`, `AA11008`, `AA12203`).
* In `GSE95675` (skeletal muscle, $n = 255$), sample titles encode the participant identifier with tissue suffixes `AA#####-M` (primary muscle biopsy) or `AA#####-RM` (repeat muscle biopsy, e.g., `AA13242-M`, `AA11011-RM`).
* Removing the terminal `-(R?M)$` regular expression suffix yields exactly **251 verified matched participants** possessing both adipose and muscle microarray profiles.
* **Tissue Discordance Breakdown:**
  * Total Adipose profiles (`GSE95674`): 256.
  * Total Muscle profiles (`GSE95675`): 255.
  * Matched participants across both tissues: **251**.
  * Adipose-only participants ($n = 5$): `AA11115`, `AA11116`, `AA12197`, `AA13269`, `AA13304`.
  * Muscle-only participants ($n = 4$): `AA11075`, `AA11076`, `AA11078`, `AA11104`.

---

### Q2: Is a participant-level numerical insulin-sensitivity measure (SI) publicly downloadable?
**Answer: NO.**
* **GEO Series Matrix & Samples:** Neither `GSE95674`, `GSE95675`, nor `GSE95676` contain any column or sample characteristic for insulin sensitivity ($S_I$, Matsuda index, or HOMA-IR).
* **GEO Supplementary Expression Matrices:** Files `GSE95674_normalized_matrix_adipose.txt.gz` and `GSE95675_normalized_matrix_muscle.txt.gz` contain gene probe annotations and normalized expression signal intensities only.
* **Publication Supplement (PMC4880154):** Table 1 presents cohort-level descriptive statistics only:
  * Minimal model $S_I$ ($N = 235$): $\text{Mean} = 4.0 \times 10^{-4}\ (\text{mU/L})^{-1}\cdot\text{min}^{-1}$, $\text{Median} = 3.1$, $\text{SD} = 3.5$.
  * Matsuda Index ($N = 252$): $\text{Mean} = 6.2$, $\text{Median} = 4.6$, $\text{SD} = 6.6$.
  * HOMA-IR ($N = 260$): $\text{Mean} = 2.3$, $\text{Median} = 1.8$, $\text{SD} = 2.2$.
* All Supplemental Tables (Tables S1–S19) in the publication provide gene association statistics, eQTL summary statistics, and pathway enrichments; **no individual-level participant phenotype mapping table is included in open public downloads**.

---

### Q3: Are age, sex, BMI and other relevant clinical covariates available per participant?
**Answer: PARTIALLY (Sex and Age only; BMI and dynamic metabolic covariates are ABSENT).**
* **Publicly Available in GEO:**
  * **Sex:** Explicitly recorded in `!Sample_characteristics_ch1` (`gender: M` / `gender: F`) for all 256 adipose samples in GSE95674, and 251/255 muscle samples in GSE95675 (4 samples marked `--`).
  * **Age:** Explicitly recorded in `!Sample_characteristics_ch1` (`age at recruitment 1dp: ##.#`) for all 256 adipose samples in GSE95674, and 251/255 muscle samples in GSE95675 (4 samples marked `--`).
* **Absent from Public Downloads:**
  * **BMI:** Not provided in GEO. (Reported only as cohort aggregate in Table 1: $\text{Mean} = 28.9\ \text{kg/m}^2$, $\text{SD} = 5.6$).
  * **Fasting Glucose, Fasting Insulin, 2-h OGTT Glucose/Insulin, Fat Mass %:** Not provided in GEO.

---

### Q4: What is the number of participants with complete data across both tissues, SI and clinical covariates?
**Answer: ZERO (0).**
* Verified participants with both adipose and muscle expression: **251**.
* Verified participants with publicly downloadable numerical $S_I$: **0**.
* Verified participants with complete data across both tissues, $S_I$, age, sex, and BMI: **0**.

---

### Q5: Are the outcome units and measurement method documented?
**Answer: YES (in the publication methods).**
* **Primary Outcome ($S_I$):**
  * *Method:* Frequently Sampled Intravenous Glucose Tolerance Test (FSIVGTT).
  * *Modeling:* Modified Bergman minimal model analyzed using MINMOD Millennium software.
  * *Units:* $\times 10^{-4}\ (\text{mU/L})^{-1}\cdot\text{min}^{-1}$ (or $\times 10^{-4}\ \text{min}^{-1}/(\mu\text{U/mL})$).
* **Secondary Outcome ($\text{ISI}_{\text{Mats}}$):**
  * *Method:* Standard 2-hour 75-g Oral Glucose Tolerance Test (OGTT; blood samples at 0, 30, 60, 90, 120 min).
  * *Calculation:* Calculated via the DeFronzo & Matsuda formula: $10,000 / \sqrt{(\text{Glucose}_0 \times \text{Insulin}_0) \times (\text{Mean Glucose}_{\text{OGTT}} \times \text{Mean Insulin}_{\text{OGTT}})}$.
* **Study Design Constraint:**
  * The study design is **cross-sectional**.
  * Measurements were taken at a single resting baseline visit; **no exercise intervention was performed**.

---

### Q6: Can the data be downloaded without registration, author permission or restricted access?
**Answer:**
* **Microarray Expression & Age/Sex:** **YES**, freely downloadable via NCBI GEO FTP.
* **Participant-level Phenotypes ($S_I$, Matsuda Index, BMI):** **NO**, not accessible without formal institutional data access requests or direct collaboration with the study authors (Wake Forest School of Medicine).

---

## 4. Variable Availability & Provenance Matrix

| Variable | Description | Source File / Endpoint | Availability Status | Missingness |
| :--- | :--- | :--- | :---: | :---: |
| **Participant ID** | Alphanumeric Subject Identifier (`AA#####`) | `GSE95674_series_matrix.txt.gz`, `GSE95675_series_matrix.txt.gz` | **Available** | 0% in Adipose; 0% in Muscle |
| **Adipose Expression** | Illumina HumanHT-12 v4 array profiles | `GSE95674_series_matrix.txt.gz` (and suppl normalized matrix) | **Available** | Complete for 256 samples |
| **Muscle Expression** | Illumina HumanHT-12 v4 array profiles | `GSE95675_series_matrix.txt.gz` (and suppl normalized matrix) | **Available** | Complete for 255 samples |
| **Tissue Matching** | Subject-level identifier link | Parsed from sample titles (`AA#####` vs `AA#####-(R?M)`) | **Available** | Complete for 251 participants |
| **Sex** | Binary biological sex (`M` / `F`) | `char_0` in GEO series matrices | **Available** | 0% in Adipose; 1.6% in Muscle (4 `--`) |
| **Age** | Decimal age at recruitment (years) | `char_1` in GEO series matrices | **Available** | 0% in Adipose; 1.6% in Muscle (4 `--`) |
| **BMI** | Body mass index ($\text{kg/m}^2$) | Withheld from GEO; only aggregate in PMC4880154 Table 1 | **Absent** | **100% missing** per participant |
| **Insulin Sensitivity ($S_I$)** | Minimal model $S_I$ [$\times 10^{-4}\ (\text{mU/L})^{-1}\cdot\text{min}^{-1}$] | Withheld from GEO; only aggregate in PMC4880154 Table 1 | **Absent** | **100% missing** per participant |
| **Matsuda Index** | Dynamic oral glucose tolerance index | Withheld from GEO; only aggregate in PMC4880154 Table 1 | **Absent** | **100% missing** per participant |
| **Exercise Intervention** | Supervised training duration/intensity | Not performed in study (cross-sectional design) | **Absent** | **N/A (Non-interventional)** |
| **$\Delta \text{Insulin Sensitivity}$** | Pre-to-post exercise training difference | Not performed in study | **Absent** | **N/A (Non-interventional)** |

---

## 5. Model Feasibility Evaluation

The research proposal outlines four models:
* **M1:** Clinical baseline variables only.
* **M2:** Clinical baseline variables + baseline skeletal-muscle expression.
* **M3:** Clinical baseline variables + baseline adipose expression.
* **M4:** Clinical baseline variables + baseline skeletal-muscle expression + baseline adipose expression.

### Evaluation Decision per Model:

1. **Under the Original Research Mandate (Exercise-Induced $\Delta \text{Insulin Sensitivity}$ Prediction):**
   * **M1:** **FAIL** (Study contains zero exercise interventions and zero follow-up endpoints).
   * **M2:** **FAIL** (Study contains zero exercise interventions and zero follow-up endpoints).
   * **M3:** **FAIL** (Study contains zero exercise interventions and zero follow-up endpoints).
   * **M4:** **FAIL** (Study contains zero exercise interventions and zero follow-up endpoints).

2. **Under an Adapted Research Mandate (Cross-Sectional Baseline $S_I$ Prediction):**
   * **M1:** **FAIL** ($S_I$ and BMI are missing from public downloads).
   * **M2:** **FAIL** ($S_I$ and BMI are missing from public downloads).
   * **M3:** **FAIL** ($S_I$ and BMI are missing from public downloads).
   * **M4:** **FAIL** ($S_I$ and BMI are missing from public downloads).

---

## 6. Public Alternatives & Required Research Reframing

Because participant-level continuous insulin sensitivity is not downloadable from open public files in AAGMEx, the project cannot proceed under its current design without external private data access.

### Legitimate Public Alternative Datasets & Re-scoping Pathways:

| Alternative Strategy | Dataset / Resource | Available Data & Cohort Size | How Research Question Must Change |
| :--- | :--- | :--- | :--- |
| **Strategy A: Interventional Exercise with Single-Tissue Microarray** | **GSE72462** (Böhm et al., *Diabetes* 2016) | 18 participants with pre/post vastus lateralis biopsies and 8-week training | **Change from Regression to Classification:** Predict discrete exercise response phenotype (`high-responder` vs `non-responder` in insulin sensitivity) using baseline muscle expression + age + sex. (Adipose tissue is unavailable; M3 and M4 cannot be tested). |
| **Strategy B: Interventional Exercise Multi-Tissue Consortium** | **MoTrPAC Data Hub** ([motrpac-data.org](https://motrpac-data.org/)) | Multi-tissue transcriptomics (vastus lateralis muscle, subcutaneous adipose, blood) before and after acute & chronic exercise | **Shift to Preclinical/Clinical MoTrPAC Protocol:** Uses public MoTrPAC rat/human study releases with complete open phenotypic tracking of exercise adaptation across muscle and adipose tissues. |
| **Strategy C: Cross-Sectional Paired-Tissue Metabolic Prediction** | **METSIM / MuTHER Cohorts** (e.g., [GSE27383](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE27383) / dbGaP) | Paired human subcutaneous adipose and skeletal muscle tissue from healthy twins and metabolic cohorts | **Shift from Longitudinal Exercise to Cross-Sectional Prediction:** Predict resting whole-body metabolic indices (e.g., fasting insulin, HOMA-IR) from paired transcriptomics. |
| **Strategy D: Data Access Request for AAGMEx or GSE224310** | **Formal DAC Application** (Wake Forest / Tübingen) | GSE224310 ($n = 13$ paired) or AAGMEx ($n = 251$ paired) | **Preserve Scientific Question:** Obtain unblinded, de-identified clinical phenotype spreadsheets directly from corresponding authors under institutional data use agreements. |

---

## 7. Conclusion

Under strict reproducible research standards and biomedical ML best practices, **no predictive model should be fitted using synthetic or inferred outcomes**. The AAGMEx public repository audit confirms that sample identifiers match across tissues for 251 individuals, but individual clinical phenotypes and insulin sensitivity endpoints are withheld from open access. Model training remains stopped at Stage 1.
