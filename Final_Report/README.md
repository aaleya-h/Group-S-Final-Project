
# Group S — Final Report

## The Price of Exclusivity: Understanding the Premium for Natural Diamonds Compared to Lab-Grown Diamonds

**Course:** Data Science Methods for Management — 2026–2027
**Institution:** HEC Lausanne — University of Lausanne  
**Submission date:** 21 December 2026

### Authors

- Mohamed Amine Ben Jemaa
- Aaleya Hoffstetter
- Samantha Lopez Garate
- Patrick Napoletano

## Project Overview

This project investigates the relationships between observable diamond characteristics, diamond origin, certification laboratory, and listed retail prices.

The primary analysis uses a historical dataset of 119,307 natural and lab-grown diamond listings collected from Brilliant Earth in November 2020.

A supplementary descriptive case study uses 692 Cartier jewellery listings collected in April 2020.

The project combines exploratory data analysis, hedonic regression models, statistical inference, model diagnostics, and robustness analyses.

The findings are interpreted as conditional pricing associations rather than causal effects or direct measures of consumer willingness to pay.

## Research Questions

- RQ1 — The Role of Physical Characteristics
- RQ2 — The Natural Diamond Price Premium
- RQ3 — Heterogeneity in Physical Attribute Pricing
- RQ4 — Certification Laboratory and Diamond Pricing

The Cartier supplementary case study is presented separately in Appendix D.

## Directory Structure

- `data/raw/Brilliant-Diamonds` — Original Brilliant Earth dataset (ARFF file)
- `data/raw/cartier_catalog.csv` — Original Cartier dataset
- `data/processed/diamonds_clean.csv` — Shared cleaned diamond dataset
- `report/final_S.qmd` — Main source file of the final report
- `report/final_S.html` — Rendered HTML report
- `report/sections/_introduction.qmd` — Introduction and related work
- `report/sections/_data.qmd` — Data description, preparation, and limitations
- `report/sections/_eda.qmd` — Exploratory data analysis
- `report/sections/_analysis.qmd` — General analytical framework
- `report/sections/_rq1.qmd` — Research Question 1
- `report/sections/_rq2.qmd` — Research Question 2
- `report/sections/_rq3.qmd` — Research Question 3
- `report/sections/_rq4.qmd` — Research Question 4
- `report/sections/_cartier.qmd` — Supplementary Cartier case study
- `report/sections/_conclusion.qmd` — General conclusion
- `report/images/figures/` — Exploratory figures
- `report/tables/` — Supplementary tables
- `report/references.bib` — Academic bibliography
- `report/report.css` — Report styling
- `src/project_setup.py` — Python environment initialization
- `requirements.txt` — Python dependencies
- `report/sections/_discussion.qmd` — General discussion
- `report/images/generated/` — Additional generated figures
- `report/archive/` — Historical analytical source files
- `requirements-lock.txt` — Exact Python package versions recorded in the tested environment

## Software Requirements

The final report was successfully rendered using Python
3.12.16, Quarto 1.11.9, and Jupyter in an isolated Conda
environment on macOS.

Required Python dependencies are listed in `requirements.txt`.
The exact installed package versions are recorded in
`requirements-lock.txt`.

## Installation

Follow the tested Conda environment setup described in
the Reproducibility Verification section below.

## Rendering the Report

The main source file is:

    report/final_S.qmd

From the project root directory, run:

    cd report
    quarto render final_S.qmd --to html --execute --no-cache

Alternatively, open `report/final_S.qmd` in VS Code and use the Quarto Render Document command.

The generated report is:

    report/final_S.html

Open this HTML file in a web browser to view the report.

The HTML must be rendered again whenever the source files, datasets, or analytical specifications are modified.

## Reproducibility

The project follows the official course template structure, separating raw data, processed data, analytical source files, figures, and supplementary tables.

The four research questions are organized into separate Quarto files and included in the main report.

The supplementary Cartier analysis is maintained in a dedicated Quarto section and is reported in Appendix D.

Python code is included in the report to support transparency and reproducibility. Supplementary tables and exploratory figures are retained alongside the analytical source files.

Some exploratory figures are pre-generated visual assets and are included directly in the report.

The raw datasets should remain unchanged. The shared processed dataset provides the common empirical foundation for the diamond analyses.

## Data Limitations

Both datasets represent historical online retail catalogues collected in 2020.

The available prices are listed retail prices rather than completed transaction prices.

The Brilliant Earth dataset represents a single retailer and is not necessarily representative of the global diamond market.

The Cartier dataset contains finished jewellery rather than individual loose diamonds. It is analyzed separately and is not merged with the primary dataset.

The statistical findings should therefore be interpreted as conditional associations within the observed historical data.

## Final Report

The designated source for the final report is `report/final_S.qmd`.

The corresponding rendered deliverable is `report/final_S.html`.

Earlier Project Proposal and Project Update files are historical versions and should not be confused with the final report.

Before submission, the report should be freshly rendered and reviewed by all group members.

## Reproducibility Verification — (9.12.2026)

### Tested Environment

The final report was successfully rendered in an isolated Conda environment on macOS using:

- Python 3.12.16
- Quarto 1.11.9
- Jupyter
- Python dependencies specified in `requirements.txt`

The exact Python package versions installed in the tested environment are recorded in `requirements-lock.txt`.

### Recommended Environment Setup

From the `Final_Report` directory, run:

```bash
conda create -n diamonds-project --override-channels -c conda-forge python=3.12 pip -y
conda activate diamonds-project
python -m pip install -r requirements.txt
python -m pip check
quarto check jupyter
```

For closer replication of the tested Python environment, `requirements-lock.txt` is provided as an exact package-version snapshot. Compatibility on other operating systems has not been independently tested.

### Verified Rendering Procedure

```bash
cd report
quarto render final_S.qmd --to html --execute --no-cache
```

The report was successfully rendered on 9 December 2026 without a blocking execution error. The regenerated HTML was checked against the previous report outputs, and the principal scientific findings were preserved.

### Historical Notebooks

The original notebooks are preserved in the parent repository to maintain the original group contributions.

- `01_nettoyage.ipynb.ipynb`: Original data-cleaning notebook. It expects the raw dataset under the filename `dataset_` and exports `diamonds_clean.csv` to the current working directory. Filename and path adaptations are required to reproduce the cleaning procedure using the repository structure.
- `Q2.ipynb`: Original exploratory data analysis notebook. It should be executed from the parent repository root and uses `data/diamonds_clean.csv`. Outputs are exported to `eda/outputs/`.
- `report/prepare_final_report.ipynb`: Historical report-preparation notebook. It contains file-writing operations and should not be rerun directly on the finalized report sources.

### Reproducibility Scope and Numerical Limitations

Successful rendering of the final report and preservation of its principal results have been verified.

Some exploratory figures and supplementary tables are pre-generated resources retained in the repository. Successful report rendering does not independently establish complete regeneration of all these resources from the raw datasets.

Minor numerical differences may occur across software environments, particularly in matrix-rank diagnostics for rank-deficient regression specifications. The simplified certification model remains full rank.

Exact byte-for-byte equivalence of generated HTML files and figures is not guaranteed.

### Authoritative Final Deliverables

The authoritative final report files are:

- `report/final_S.qmd`
- `report/final_S.html`
- The corresponding source sections, datasets, figures, tables, and bibliography.

Historical report versions and notebooks are retained for transparency and should not be confused with the final analytical specification.

## Additional Reproducibility Verification — 10 December 2026

### Data Integrity

SHA-256 checksums confirmed that the raw Brilliant Earth dataset, the shared cleaned diamond dataset, and the Cartier catalogue are identical to their corresponding copies in the original repository.

### Data Cleaning

The original data-cleaning notebook was successfully executed in an isolated temporary directory without modifying its source code.

The regenerated dataset contained 119,307 observations and 17 variables, with identical column names, data types, and missing-value counts.

Numerical equivalence with the original cleaned dataset was confirmed using relative and absolute tolerances of 1e-10.

The generated CSV was not byte-for-byte identical to the original. The original shared dataset was retained without modification.

### Exploratory Data Analysis

The original `Q2.ipynb` notebook was successfully executed using the regenerated cleaned dataset and the internal dependency `eda/plot_style.py`.

The execution generated 24 CSV tables, 10 PNG figures, and 10 PDF figures.

Of the 24 tables:

- 21 were directly equivalent under the numerical comparison tolerance.
- 2 were equivalent after column-name harmonization or numerical normalization.
- 1 retained a difference in the number of unique `price_per_carat` values (25,892 versus 25,937).

The remaining difference may be associated with floating-point precision effects, although its exact cause has not been established.

### Final Reproducibility Assessment

The following workflows have been successfully tested:

- Raw data preparation and cleaning.
- Exploratory data analysis using regenerated cleaned data.
- Independent execution and rendering of the final Quarto report using the retained datasets and analytical resources.

Complete automated end-to-end reproducibility, including the integration of every regenerated intermediate resource into the final report, has not been demonstrated.

Exact visual equivalence of all regenerated figures has not been independently verified.

All original scientific contributions, shared datasets, and finalized report sources have been preserved.

Further technical details are available in Section 9 of the main repository README (`../README.md`).