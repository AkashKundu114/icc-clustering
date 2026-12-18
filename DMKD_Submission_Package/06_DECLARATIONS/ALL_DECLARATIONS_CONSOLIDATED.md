# Springer Nature Mandatory Journal Declarations

**Manuscript Title:** *Stability Without Validity: An Empirical Audit of High-Dimensional Consensus Clustering in Biomedical Cohorts*  
**Authors:** Akash Kundu (Corresponding Author), Kalyan Kumar Das, Anirban Mukhopadhyay  
**Target Journal:** Springer Nature – *Data Mining and Knowledge Discovery* (DMKD)  
**Date:** November 19, 2026  

---

## 1. Funding
No external grant funding, institutional financial awards, or commercial sponsorships supported this investigation. The entire computational benchmark was carried out using local university computing facilities.

---

## 2. Competing Interests / Conflicts of Interest
The authors declare that they have no competing interests, whether financial, professional, personal, or institutional, that could inappropriately influence or bias the findings presented in this manuscript.

---

## 3. Data Availability Statement
Research data, empirical execution artifacts, and independent verification scripts are organized under a formal Tiered Data Governance Model conforming to upstream institutional licenses and patient data ethics:

- **Tier A (Open-Access Benchmarks, CC BY 4.0):**  
  Sonar (UCI ID 151, DOI: 10.24432/C5T88L), Madelon (UCI ID 171, DOI: 10.24432/C5Z30F), ISOLET (UCI ID 54, DOI: 10.24432/C51G69), 20 Newsgroups (UCI ID 113, DOI: 10.24432/C5C323), and PBMC68k (10x Genomics open access) are licensed under Creative Commons Attribution 4.0 International and are directly retrievable via our automated acquisition script (`scripts/fetch_data.py`).

- **Tier B (Controlled Upstream Endpoints):**  
  The corrected 200-band Indian Pines hyperspectral scene is downloaded directly from the University of the Basque Country (UPV/EHU) Computational Intelligence Group repository (`http://www.ehu.eus/ccwintco/index.php/Hyperspectral_Remote_Sensing_Scenes`).

- **Tier C (Restricted Redistribution Benchmark):**  
  Extended Yale Face Database B is acquired directly from authorized distribution servers using cryptographic checksum and array-structure validation (`icc.datasets.image.load_yale_b`), strictly conforming to Yale Center for Computational Vision and Control terms prohibiting third-party database redistribution.

- **Tier D (Clinical Biomedical Microarrays):**  
  Primary gene expression profiles for Colon (OpenML 45087), SRBCT (OpenML 45101), CNS (OpenML 45086), Leukemia (OpenML 1104), Prostate (OpenML 45099), and Ovarian (OpenML 45098) are directly retrievable via the OpenML API without author redistribution.

- **Confidential Reviewer Evidence Package:**  
  Historical and fresh execution partition arrays (4,320 partitions), per-fit Parquet records, cohort cache archives, and reproduction scripts are deposited confidentially with the journal editorial system (DMKD Editorial Manager) under a peer-review Data Use Agreement (DUA) for independent auditability. Non-restricted evaluation artifacts will be permanently archived on Zenodo upon paper acceptance.

---

## 4. Code Availability Statement
Open-source research software, algorithmic implementations, unit tests, and independent arithmetic recomputation scripts are available under the MIT License at:  
`https://github.com/AkashKundu114/clustering-stability-discordance`  

Software releases are archived on Zenodo at:  
`https://doi.org/10.5281/zenodo.23891237`  

Reviewers can reproduce all reported cell metrics directly from acquired evidence packages in under 50 seconds on a standard laptop using:  
- `python reproduction/scripts/recompute_saved_stability.py`  
- `python reproduction/scripts/recompute_benchmark_scores.py`  

---

## 5. Ethics Approval and Consent to Participate
This study is an empirical computational re-analysis of secondary, de-identified, publicly available benchmark and biobank datasets. No live human subjects or vertebrate animals were directly recruited, sampled, or intervened upon by the authors. All patient-derived datasets were obtained from de-identified open repositories (OpenML, UCI, 10x Genomics) in full accordance with their original institutional ethics approvals.

---

## 6. Consent for Publication
Not applicable. The manuscript does not contain individual personal identifiers, clinical photographs, or identifiable private data.

---

## 7. Authors' Contributions (CRediT Taxonomy)
- **Akash Kundu:** Conceptualization, Methodology, Software, Validation, Data Curation, Investigation, Writing - Original Draft, Visualization, Reproducibility Engineering.
- **Kalyan Kumar Das:** Conceptualization, Methodology, Software, Formal Analysis, Investigation, Data Curation, Writing - Original Draft, Visualization.
- **Prof. Anirban Mukhopadhyay:** Conceptualization, Methodology, Supervision, Formal Analysis, Writing - Review & Editing, Project Administration.

All authors have critically reviewed, read, and approved the final manuscript for publication.
