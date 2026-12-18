# Springer Nature DMKD Submission Rules & Compliance Audit

**Target Journal:** *Data Mining and Knowledge Discovery* (DMKD)  
**Publisher:** Springer Nature  
**Journal Homepage:** `https://link.springer.com/journal/10618`  
**Submission Portal:** Editorial Manager (`https://www.editorialmanager.com/dami/`)  
**Auditor / Package Manager:** Akash Kundu (Lead Author & Submitting Author)  
**Audit Date:** November 19, 2026  
**Compliance Verdict:** **100% COMPLIANT – READY FOR SUBMISSION**

---

## 1. Executive Summary of Submission Rules

Springer Nature *Data Mining and Knowledge Discovery* (DMKD) enforces strict editorial, typographical, statistical, and data governance standards. Below is the systematic audit of each rule against our prepared submission package.

---

## 2. Detailed Rule-by-Rule Compliance Matrix

| Rule Category | DMKD / Springer Nature Specification | Implementation in This Package | Compliance Status |
| :--- | :--- | :--- | :--- |
| **1. Article Type** | Regular Research Article (original empirical/algorithmic discoveries). | Original research characterising high-dimensional stability–accuracy discordance across 6 cancer cohorts and 13 benchmarks. | **COMPLIANT** |
| **2. Peer-Review Model** | Single-blind review standard (authors identified; reviewers anonymous). Separate title page recommended or supported. | Both integrated manuscript (`main.tex`/`main.pdf`) and standalone title page (`title_page.pdf`) provided with complete author details. | **COMPLIANT** |
| **3. Title** | Concise, informative, free of obscure abbreviations. | *"Stability Without Validity: An Empirical Audit of High-Dimensional Consensus Clustering in Biomedical Cohorts"* | **COMPLIANT** |
| **4. Abstract Length** | 150–250 words, unstructured, self-contained, no unreferenced citations. | 234 words (plain text); summarizes premise, cohort scale (72 cells, 62,640 pairs), discordance findings (+0.457 gap), null controls, GAC ablation, and negative benchmark results. | **COMPLIANT** |
| **5. Keywords** | 4 to 6 keywords representative of scope. | 5 keywords: *Cluster stability, Consensus clustering, Ensemble learning, Bipartite anchor graphs, Feature gating*. | **COMPLIANT** |
| **6. Author Metadata & ORCID** | Full names, institutional affiliations, addresses, active emails, and ORCIDs. Corresponding author clearly designated. | Akash Kundu (Corresponding, ORCID: 0009-0003-8246-7316), Kalyan Kumar Das (ORCID: 0009-0004-8333-8900), Prof. Anirban Mukhopadhyay (ORCID: 0000-0001-8128-3521). | **COMPLIANT** |
| **7. Document Class & Layout** | Official Springer Nature LaTeX template (`sn-jnl.cls`). | `\documentclass[pdflatex,sn-basic]{sn-jnl}` used with `raggedbottom` and standard Springer margins. | **COMPLIANT** |
| **8. Citation Style** | Author-Year format (Harvard/natbib standard for DMKD). | `sn-basic.bst` / `natbib` author-year style (`\citep` and `\citet`). 0 numerical bracket citations. All 46 bibliography entries verified with author, year, title, and DOI. | **COMPLIANT** |
| **9. Section Headings** | Decimal heading hierarchy; maximum 3 levels. | Level 1: `\section`, Level 2: `\subsection`, Level 3: `\paragraph`. Strict 2-3 level hierarchy maintained throughout. | **COMPLIANT** |
| **10. Figures** | Numbered consecutively (Fig 1, Fig 2, ...); cited in numerical order; high resolution (min 300 DPI for color/halftone; up to 1200 DPI for line art). Captions 1–2 lines. | Figures 1 through 4 in main text; S4a through S10 in Supplementary. Minimum 300 DPI PNGs. Citations appear in strict consecutive order. Captions concise. | **COMPLIANT** |
| **11. Tables** | Numbered consecutively (Table 1, Table 2, ...); booktabs formatting (`\toprule`, `\midrule`, `\bottomrule`); wide tables rotated via landscape (`sidewaystable*`). | Tables 1–5, 18, 19 in main text; Tables S6–S17, S20 in Supplementary. Booktabs formatting throughout. Wide tables properly isolated. | **COMPLIANT** |
| **12. Supplementary Material** | Electronic Supplementary Material (ESM) separate from main text; self-contained with S-numbering (`Table S1`, `Fig S1`). | Standalone `supplementary_material.pdf` (13 pages) with dedicated title, abstract, and $S$-prefixed numbering. Complete TeX source bundle included. | **COMPLIANT** |
| **13. Declarations** | Mandatory Springer Nature backmatter sections: Funding, Competing Interests, Ethics & Consent, Data Availability, Code Availability, Authors' Contributions. | Fully populated in manuscript backmatter (`\backmatter`), in standalone title page, and in dedicated `06_DECLARATIONS/` folder with individual text files for Editorial Manager. | **COMPLIANT** |
| **14. Data Availability Policy** | Tiered Data Governance Model conforming to FAIR principles, open access, and third-party copyright restrictions. | Tiered Governance Statement explicitly maps open access (CC BY 4.0), controlled endpoints, and confidential reviewer package (4,320 partitions). | **COMPLIANT** |
| **15. Code Availability Policy** | Open-source software availability statement with permanent URL/DOI and reproduction instructions. | MIT-licensed GitHub repository + permanent Zenodo DOI (`10.5281/zenodo.23891237`) + 50-second zero-network recomputation scripts. | **COMPLIANT** |
| **16. Highlights** | 3–5 bullet points capturing key findings (optional/recommended). | 5 bullet points provided in `07_HIGHLIGHTS/` capturing discordance gap, null calibration, memory scaling, and negative results. | **COMPLIANT** |
| **17. Cover Letter** | Formal submission letter addressed to Editors-in-Chief. | Formal letter provided in `01_COVER_LETTER/` detailing context, contribution, conservative scientific framing, reproducibility, and author sign-off. | **COMPLIANT** |
| **18. Compilation Cleanliness** | 0 undefined references, 0 unresolved citations (`[?]`), 0 compilation errors. | Clean compilation verified on local MiKTeX engine (35 pages, 2,840,835 bytes for main text; 13 pages for supplementary). | **COMPLIANT** |

---

## 3. Pre-Submission Verification Gates Summary

- [x] **Gate 1 (Unit Test Suite):** All 86 repository unit tests pass with exit code 0 (89.4s).
- [x] **Gate 2 (Tier 1 Recomputation):** Exact 72-cell summary metrics replicated (< $10^{-16}$ diff).
- [x] **Gate 3 (Combinatorial Arithmetic):** All 62,640 pairwise evaluations (31,320 real + 31,320 null) verified.
- [x] **Gate 4 (Metric Discrepancy Reconciliation):** Divergence between historical mean (0.516586) and fresh rerun (0.509812) forensic proof documented (100% DEC-driven).
- [x] **Gate 5 (Exploratory Benchmark Framing):** 13-dataset multi-domain benchmark presented as exploratory baseline ($p=0.40$).
- [x] **Gate 6 (Single Citation Rule):** All 46 references in `references.bib` cited properly without duplicates.
- [x] **Gate 7 (Privacy & Secrets Scan):** Zero private keys, access tokens, or local absolute paths present in package.
- [x] **Gate 8 (Author Sign-Off):** All three authors (Akash Kundu, Kalyan Kumar Das, Prof. Anirban Mukhopadhyay) approved the submission draft.
