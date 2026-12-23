# Data Availability Statement

**Manuscript Title:** Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Consortium:** On behalf of the MoTrPAC Research Analysis Working Group

---

### Formal Statement for Manuscript & Submission Portals

All primary raw sequencing datasets, raw count matrices, animal metadata, and physiological phenotyping files utilized in this study are publicly and openly accessible without restriction through the official **Molecular Transducers of Physical Activity Consortium (MoTrPAC) Data Hub**:
- **Consortium Data Hub:** [https://motrpac-data.org/](https://motrpac-data.org/)
- **Study Identification:** MoTrPAC 6-Month Adult Rat Endurance Training Study (*Rattus norvegicus*, Fischer 344/CDF)
- **Primary Data Release Reference:** MoTrPAC Study Group. *Nature*. 2024;629(8010):174–183 (doi:10.1038/s41586-023-06877-w).

All analysis-ready processed matrices generated during this investigation—including low-expression filtered, TMM-normalized $\log_2(\text{CPM})$ expression tables for the four primary tissues (`SKMGN`, `SKMVL`, `WATSC`, `BAT`), validated physiological change scores, and animal-level cross-validation assignments—are permanently deposited and openly accessible in the public research repository accompanying this manuscript:
- **Public Archive / Repository:** [Team Placeholder: Zenodo / Figshare / GitHub Repository Name]
- **Persistent DOI:** [Team Placeholder: e.g., doi:10.5281/zenodo.XXXXXXX]
- **Access Terms:** Open Access under the Creative Commons Attribution 4.0 International (CC BY 4.0) License. No registration, material transfer agreement, or author permission is required to download or re-analyze the data.

---

### Data Provenance & File Inventory Table

| Asset Name | Description | Format | Source / Access Path |
|---|---|---|---|
| `rat_endurance_training_phenotypes_adult.csv` | Animal characteristics, graded treadmill $\text{VO}_{2\text{max}}$, and EchoMRI body composition. | CSV | MoTrPAC Data Hub / `data/pheno/` |
| `SKMGN_log2cpm_normalized.csv` | Filtered, TMM-normalized gastrocnemius transcriptomic profiles ($N = 50$). | CSV | MoTrPAC Data Hub / `data/rnaseq_processed/` |
| `SKMVL_log2cpm_normalized.csv` | Filtered, TMM-normalized vastus lateralis transcriptomic profiles ($N = 50$). | CSV | MoTrPAC Data Hub / `data/rnaseq_processed/` |
| `WATSC_log2cpm_normalized.csv` | Filtered, TMM-normalized subcutaneous white adipose profiles ($N = 50$). | CSV | MoTrPAC Data Hub / `data/rnaseq_processed/` |
| `BAT_log2cpm_normalized.csv` | Filtered, TMM-normalized brown adipose profiles ($N = 50$). | CSV | MoTrPAC Data Hub / `data/rnaseq_processed/` |
| `verified_30_animal_outcome_cohort.csv` | Matched, complete-case cohort manifest with pre- and post-exercise phenotypes ($N = 30$). | CSV | Project Repository / `data/cohorts/` |
