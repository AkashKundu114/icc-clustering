# Springer Nature DMKD Submission Package

**Manuscript Title:** *Stability Without Validity: An Empirical Audit of High-Dimensional Consensus Clustering in Biomedical Cohorts*  
**Authors:** Akash Kundu (Corresponding Author), Kalyan Kumar Das, Anirban Mukhopadhyay  
**Target Journal:** Springer Nature – *Data Mining and Knowledge Discovery* (DMKD)  
**Date Prepared:** November 19, 2026  
**Package Version:** `v2.0-final-submission`  

---

## Directory Overview

This dedicated submission folder is organized specifically for uploading to the Springer Nature Editorial Manager system:

```text
DMKD_Submission_Package/
├── 01_COVER_LETTER/
│   ├── Cover_Letter.md                      # Full markdown cover letter to Editors-in-Chief
│   └── Cover_Letter.txt                     # Plain-text version for quick copy-pasting
├── 02_TITLE_PAGE/
│   ├── title_page.pdf                       # Standalone compiled Title Page with affiliations & ORCIDs
│   └── title_page.tex                       # LaTeX source of Title Page
├── 03_MANUSCRIPT/
│   ├── main_manuscript.pdf                  # Complete compiled 35-page main paper with embedded figures/tables
│   └── LaTeX_Source/                        # Self-contained, cleanly compilable LaTeX source tree
│       ├── main.tex                         # Primary manuscript LaTeX file
│       ├── numbers.tex                      # Statistical macro constants
│       ├── references.bib                   # BibTeX bibliography (46 audited entries)
│       ├── sn-jnl.cls                       # Official Springer Nature document class
│       ├── sn-basic.bst                     # Author-Year bibliography style
│       ├── sn-mathphys-num.bst              # Alternate numerical bibliography style
│       ├── Orcidlogo.pdf                    # ORCID logo graphic
│       ├── figures/                         # Figures 1 through 4
│       └── gen/                             # Generated LaTeX table inputs (Tables 1-5, 18, 19)
├── 04_SUPPLEMENTARY/
│   ├── supplementary_material.pdf           # Standalone compiled 13-page Electronic Supplementary Material
│   └── LaTeX_Source/                        # Self-contained, cleanly compilable Supplementary source tree
│       ├── supplementary.tex                # Supplementary LaTeX file
│       ├── supplementary.bbl                # Pre-compiled bibliography
│       ├── figures/                         # Supplementary figures (S4a-S10)
│       └── gen/                             # Supplementary tables (S6-S17, S20)
├── 05_FIGURES_HIGH_RES/
│   ├── Fig1.png ... Fig10.png               # High-resolution (300+ DPI) publication figures
│   └── figure_manifest.csv                  # Detailed dimensions, DPI, and captions
├── 06_DECLARATIONS/
│   ├── ALL_DECLARATIONS_CONSOLIDATED.md     # All 6 Springer declarations in one document
│   ├── funding.txt                          # Funding declaration
│   ├── competing_interests.txt              # Conflict of interest declaration
│   ├── data_availability_statement.txt      # Tiered Data Governance statement
│   ├── code_availability_statement.txt      # Open-source code & reproduction statement
│   ├── ethics_approval_and_consent.txt      # Biobank ethics & consent statement
│   ├── consent_for_publication.txt          # Publication consent statement
│   └── authors'_contributions.txt           # CRediT contribution taxonomy
├── 07_HIGHLIGHTS/
│   ├── highlights.md                        # Formatted research highlights
│   └── highlights.txt                       # Plain-text highlights (5 bullet points)
├── 08_COMPLIANCE_AND_CHECKLIST/
│   ├── DMKD_Submission_Rules_Audit.md        # Comprehensive compliance verification matrix
│   └── Editorial_Manager_Upload_Guide.md    # Step-by-step submission portal walkthrough
└── 09_REPRODUCTION_CODE/
    ├── README.md                            # Quick recomputation guide (< 50s verification)
    ├── recompute_saved_stability.py         # Full stability recomputation script (pure-NumPy WDAC fallback)
    ├── recompute_benchmark_scores.py        # Benchmark rank and Friedman test script
    ├── .zenodo.json                         # Zenodo archive metadata
    └── CITATION.cff                         # Academic citation definition
```

---

## Standalone PDF Documents for Immediate Review or Upload

1. **Main Paper:** [`03_MANUSCRIPT/main_manuscript.pdf`](03_MANUSCRIPT/main_manuscript.pdf) (35 pages, 2.84 MB)
2. **Supplementary Material:** [`04_SUPPLEMENTARY/supplementary_material.pdf`](04_SUPPLEMENTARY/supplementary_material.pdf) (13 pages, 4.53 MB)
3. **Title Page:** [`02_TITLE_PAGE/title_page.pdf`](02_TITLE_PAGE/title_page.pdf) (1 page, 28 KB)

---

## Verifying Local Compilation

Both `03_MANUSCRIPT/LaTeX_Source` and `04_SUPPLEMENTARY/LaTeX_Source` are completely self-contained. To recompile either document from a terminal:

```powershell
# Compile Main Manuscript:
cd 03_MANUSCRIPT/LaTeX_Source
pdflatex -interaction=nonstopmode main.tex
bibtex main
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex

# Compile Supplementary Material:
cd ../../04_SUPPLEMENTARY/LaTeX_Source
pdflatex -interaction=nonstopmode supplementary.tex
```
