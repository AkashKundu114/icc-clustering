# Clustering Stability Discordance (CSD) – Submission Deliverables

## Overview
This folder contains the corrected and verified 48-page monograph, standalone title page, and submission packages for submission to Springer Nature – *Data Mining and Knowledge Discovery* (DMKD).

- **Article Title:** *Stability, Accuracy, and Feature-Gated Bipartite Consensus Under Noise*
- **Author 1 (First & Corresponding Author):** Kalyan Kumar Das (`kalyan.biltu@gmail.com`, ORCID: `0009-0004-8333-8900`)
- **Author 2:** Akash Kundu (`akashkundu1152@gmail.com`, ORCID: `0009-0003-8246-7316`)
- **Author 3:** Prof. Anirban Mukhopadhyay (`anirban@klyuniv.ac.in`, ORCID: `0000-0001-8128-3521`)
- **Document Class:** `\documentclass[pdflatex,sn-mathphys-num]{sn-jnl}` (Springer Nature official numeric citation style `[1]`, `[2]`, ..., `[59]`)
- **Page Count:** Exactly 48 pages (7,156,853 bytes)

---

## Deliverables in `csd/`

1. **[`Stability, Accuracy, and Feature-Gated Bipartite Consensus Under Noise.pdf`](file:///d:/icc-clustering/csd/Stability,%20Accuracy,%20and%20Feature-Gated%20Bipartite%20Consensus%20Under%20Noise.pdf)**:
   - The authoritative 48-page manuscript PDF.
   - **Author 1**: Kalyan Kumar Das (First & Corresponding Author).
   - **Citation Style**: Converted to numeric references `[1]`–`[59]` using `sn-mathphys-num.bst`.
   - **Declarations Cleaned**: "Competing Interests" and "Ethics approval and consent to participate" have been removed as requested.
   - **Abstract**: Explicitly clarifies $D$ (features) and $N$ (samples), with all-72-cell primary benchmark estimate placed first.
   - **Tables 3, 4, 10 Overlap Resolution**: Formatted to eliminate any overlap with bottom page numbers (Pages 11, 12, 33).
   - **Compiled with MiKTeX pdfTeX**: Zero syntax errors, zero missing floats, zero overfull boxes, clean 48-page pagination ending on page 48.

2. **[`title_page.pdf`](file:///d:/icc-clustering/csd/title_page.pdf)**:
   - Standalone 1-page Title Page PDF for Springer Nature editorial workflow.
   - Contains title, complete author affiliations, corresponding author details, ORCIDs, abstract, and keywords.

3. **[`DMKD_48page_Submission_Package.zip`](file:///d:/icc-clustering/csd/DMKD_48page_Submission_Package.zip)**:
   - Complete, self-contained master submission package (clean ~25.6 MB) containing:
     - `01_COVER_LETTER/`: Formal cover letter designating Kalyan Kumar Das as First & Corresponding Author.
     - `02_TITLE_PAGE/`: Standalone title page source and compiled PDF.
     - `03_MANUSCRIPT/`: Verified 48-page PDF (`main_48page.pdf`), lean `manuscript_latex_source.zip` (12.8 MB), and clean `LaTeX_Source/`.
     - `04_OVERLEAF_PACKAGE/`: Zero-configuration 1-click Overleaf import archive (`overleaf_48page_package.zip`, 12.8 MB).
     - `05_FIGURES_HIGH_RES/`: The exact 28 manuscript figures (Figures 1–10, 300+ DPI) and manifest CSV.
     - `06_TABLES/`: The exact 20 standalone LaTeX tables (Tables 1–20).
     - `07_MANDATORY_DECLARATIONS/`: Consolidated Springer declarations.
     - `08_HIGHLIGHTS/`: Research highlights.
     - `09_COMPLIANCE_AND_CHECKLIST/`: DMKD 48-page compliance audit and portal upload walkthrough.
     - `10_REPRODUCTION_CODE/`: Replication scripts, `CITATION.cff`, and instructions.

4. **[`overleaf_package.zip`](file:///d:/icc-clustering/csd/overleaf_package.zip)**:
   - Standalone clean archive ready for 1-click upload to Overleaf (12.8 MB), pruned of all 78 legacy figures and 31 legacy tables.

5. **[`manuscript_latex.zip`](file:///d:/icc-clustering/csd/manuscript_latex.zip)**:
   - Compact LaTeX source archive (12.8 MB) containing all `.tex`, `.bib`, `.bbl`, `.cls`, `.bst`, and the active 28 figures and 20 tables.

---

## Cross-Check with Latest Zenodo and GitHub

- **Zenodo Software Archive Version DOI:** `https://doi.org/10.5281/zenodo.23891237` (Release v2.2.2, Concept DOI: `10.5281/zenodo.23852734`)
- **Software Repository:** `https://github.com/AkashKundu114/icc-clustering`
- **Replication/Paper Repository:** `https://github.com/AkashKundu114/clustering-stability-discordance`
- **Citation Metadata:** Synced across `CITATION.cff`, `.zenodo.json`, `README.md`, and LaTeX `\bmhead{Code availability}`.
