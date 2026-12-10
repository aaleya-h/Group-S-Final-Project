
# The Price of Exclusivity

## Understanding the Premium for Natural Diamonds Compared to Lab-Grown Diamonds

**Data Science Methods for Management — University of Lausanne**
**Group S — Fall Semester 2026**

### Authors

- Mohamed Amine Ben Jemaa
- Aaleya Hoffstetter
- Samantha López Garate
- Patrick Napoletano

## 1. Project Overview

This project investigates the relationship between diamond characteristics, diamond origin, certification, and listed retail prices.

Using exploratory data analysis, hedonic pricing regressions, interaction models, statistical tests, and robustness checks, we examine the conditional price premium associated with natural diamonds compared to lab-grown diamonds.

A supplementary descriptive analysis of the Cartier jewellery catalogue provides additional context for luxury pricing.

## 2. Research Questions

- **RQ1 — Physical Characteristics:** To what extent can diamond prices be explained by the 4Cs and shape?
- **RQ2 — Natural Diamond Premium:** What is the estimated natural diamond price premium after controlling for observable physical characteristics?
- **RQ3 — Cross-Market Attribute Pricing:** How differently do the natural and lab-grown diamond markets value physical attributes?
- **RQ4 — Certification:** How does the association between certification laboratory and listed price differ by diamond origin?

## 3. Data Sources

### Brilliant Earth — Primary Dataset

- Source: [OpenML — Brilliant Diamonds](https://www.openml.org/d/43355)
- Collection date: November 29, 2020
- Observations: 119,307 loose-diamond listings
- Natural diamonds: 70,313
- Lab-grown diamonds: 48,994

The dataset includes listed prices, carat weight, cut, colour, clarity, shape, origin, and certification laboratory.

### Cartier — Supplementary Dataset

- Source: [Kaggle — Cartier Jewelry Catalog](https://www.kaggle.com/datasets/marcelopesse/cartier-jewelry-catalog)
- Collection period: April 2020
- Observations: 692 jewellery listings

The Cartier dataset is analysed separately because finished jewellery products are not directly comparable to loose diamonds.

## 4. Main Findings

- Physical characteristics explain approximately 80.7% of the in-sample variation in log listed diamond prices.
- Including diamond origin increases the model's explanatory power to approximately 97.6%.
- The baseline additive model estimates a conditional natural diamond premium of 161.4%, with a 95% confidence interval of 160.8%–162.0%.
- Joint statistical tests identify significant cross-origin differences across all five physical attribute groups.
- Certification-related pricing associations differ by origin, although their statistical significance is sensitive to model specification.

These findings represent conditional associations within historical retail listing data rather than causal estimates of exclusivity or consumer willingness to pay.

## 5. Repository Structure

| File or directory | Description |
|---|---|
| `Final_Report/` | Definitive final report, analytical code, datasets, figures, and supplementary tables |
| `Project_update/` | Historical Project Update submitted in November 2026 |
| `data/` | Original and cleaned datasets |
| `01_nettoyage.ipynb.ipynb` | Original data cleaning notebook |
| `Q2.ipynb` | Exploratory data analysis notebook |
| `eda/` | EDA documentation, visualisations, and supplementary tables |
| `models_RQ1-3.ipynb` | Earlier regression modelling and analytical development |
| `RQ3_Physical_Attributes/` | Original RQ3 notebook and rendered analysis |
| `RQ4_Cartier_and_Certification/` | Original RQ4 and supplementary Cartier analyses |
| `outputs/` | Additional statistical tables and graphical outputs |
| `.gitignore` | Local environment and temporary file exclusion rules |

Historical notebooks and reports are preserved to maintain transparency and acknowledge the original analytical contributions of all group members.

## 6. Final Report

The authoritative source for the final report is:

- [Final Report — Quarto source](Final_Report/report/final_S.qmd)
- [Final Report — HTML file](Final_Report/report/final_S.html)
- [Final Report documentation](Final_Report/README.md)

Download the HTML file and open it in a web browser to view the report.

The final report contains the consolidated results of all four research questions and the supplementary Cartier case study.

Earlier versions, including the November Project Update, are retained for historical reference and should not be confused with the final report.

## 7. Software Requirements

The final report was successfully rendered on 9 December 2026 in an isolated Conda environment on macOS.

### Verified Software Environment

- Python 3.12.16
- Quarto 1.11.9
- Jupyter
- pandas
- NumPy
- matplotlib
- seaborn
- SciPy
- statsmodels
- patsy

The Python dependencies are documented in:

- [requirements.txt](Final_Report/requirements.txt) — Required Python packages and supported version ranges.
- [requirements-lock.txt](Final_Report/requirements-lock.txt) — Exact Python package versions recorded in the tested environment.

The locked dependency versions provide a reference for closer replication of the tested environment. Compatibility across other operating systems has not been independently verified.

## 8. Reproducing the Final Report

### 8.1. Clone the Repository

```bash
git clone https://github.com/samgarate/Final_Project.git
cd Final_Project
```

The following instructions assume that the final report files are available in the checked-out branch.

### 8.2. Configure the Python Environment

The tested installation procedure uses Conda:

```bash
conda create -n diamonds-project --override-channels -c conda-forge python=3.12 pip -y
conda activate diamonds-project
```

Install the required Python dependencies:

```bash
python -m pip install -r Final_Report/requirements.txt
```

Verify the installed dependencies:

```bash
python -m pip check
```

Ensure that Quarto is installed and that Jupyter is correctly configured:

```bash
quarto --version
quarto check jupyter
```

### 8.3. Render the Final Report

From the repository root, execute:

```bash
cd Final_Report/report
quarto render final_S.qmd --to html --execute --no-cache
```

The generated HTML file, relative to the repository root, is:

```text
Final_Report/report/final_S.html
```

Open this file in a web browser to view the final report.

### 8.4. Reproducibility Verification

The final report was successfully rendered on 9 December 2026 without a blocking execution error. Its principal scientific findings were preserved.

The report uses the shared processed diamond dataset and the supplementary Cartier dataset. Some exploratory figures and supplementary tables are retained as pre-generated resources.

Successful rendering of the final report does not independently establish complete end-to-end reproducibility from the original raw datasets.

Minor numerical differences may occur across software environments, particularly in diagnostics involving rank-deficient regression specifications.

For detailed instructions, historical notebook requirements, and reproducibility limitations, consult the [Final Report documentation](Final_Report/README.md).

## 9. Reproducing the Original Analyses

The original analytical notebooks are retained separately from the consolidated final report.

| Analysis | Notebook |
|---|---|
| Data cleaning | `01_nettoyage.ipynb.ipynb` |
| Exploratory data analysis | `Q2.ipynb` |
| Earlier regression models | `models_RQ1-3.ipynb` |
| RQ3 | `RQ3_Physical_Attributes/03_physical_attributes_RQ3.ipynb` |
| RQ4 | `RQ4_Cartier_and_Certification/04_certification_RQ4.ipynb` |
| Cartier | `RQ4_Cartier_and_Certification/04_cartier_analysis.ipynb` |

### 9.1. Data Cleaning

The original data-cleaning notebook, `01_nettoyage.ipynb.ipynb`, is preserved without modification.

The raw Brilliant Earth dataset is available at `data/Brilliant-Diamonds`. However, the historical notebook expects this dataset under the filename `dataset_` in its working directory.

To reproduce the cleaning procedure safely:

- Work in a separate copy of the project.
- Copy the raw dataset into the notebook's working directory under the expected filename `dataset_`.
- Execute the original cleaning notebook.
- The notebook exports `diamonds_clean.csv` to its current working directory.
- Compare the regenerated dataset with the shared cleaned dataset before replacing any existing file.

The original raw and processed datasets must not be overwritten during verification.

### 9.2. Exploratory Data Analysis

The original `Q2.ipynb` notebook should be executed from the repository root.

Input dataset:

- `data/diamonds_clean.csv`

Generated outputs:

- `eda/outputs/figures/`
- `eda/outputs/tables/`
- `eda/outputs/eda_findings.md`

The final report retains selected exploratory figures and tables in its dedicated directory.

Regenerating the original EDA outputs does not automatically update the resources included in the final report.

### 9.3. Historical Regression and Cartier Notebooks

The original regression, physical attribute, certification, and Cartier notebooks are preserved to acknowledge the analytical contributions of all group members and maintain transparency.

These notebooks represent earlier stages of analytical development and should not automatically be treated as the authoritative specifications of the final report.

The historical RQ4 notebook may encounter a plotting compatibility issue with certain seaborn and matplotlib versions. The corresponding plotting configuration has been addressed in the consolidated final report.

The authoritative final model specifications are contained in `Final_Report/report/sections/`.

### 9.4. Historical Report Preparation

The notebook `Final_Report/report/prepare_final_report.ipynb` contains file-writing operations used during report development.

It should not be rerun directly on the finalized report directory because it may overwrite existing Quarto source files.

The final report should instead be regenerated directly from `Final_Report/report/final_S.qmd`, following the rendering procedure described in Section 8.

### 9.5. Data Integrity Verification

On 10 December 2026, SHA-256 checksums were calculated for the original and consolidated copies of the following datasets:

- Brilliant Earth raw dataset.
- Cleaned diamond dataset.
- Cartier catalogue.

All three corresponding file pairs had identical SHA-256 checksums, confirming that the datasets were preserved without alteration during repository integration.

### 9.6. Reproducibility Verification — 9–10 December 2026

The reproducibility of the project was assessed in an isolated Conda environment using Python 3.12.16 and Quarto 1.11.9 on macOS.

#### Final Report Verification — 9 December 2026

- Successful execution and rendering of the final Quarto report without a blocking execution error.
- Preservation of the principal scientific findings across all four research questions and the supplementary Cartier case study.
- Verification of the report's source sections and retained analytical resources.

#### Data Cleaning Verification — 10 December 2026

The original data-cleaning notebook was successfully executed in a temporary directory outside the main repository, without modifying its original code.

The raw dataset was copied under the historical input filename `dataset_`.

The regenerated dataset contained:

- 119,307 observations.
- 17 variables.
- Identical column names and data types.
- No missing values, consistent with the original cleaned dataset.

Numerical equivalence between the original and regenerated datasets was confirmed using relative and absolute tolerances of 1e-10.

The generated CSV files were not byte-for-byte identical. The original shared cleaned dataset was therefore retained without modification.

#### Exploratory Data Analysis Verification — 10 December 2026

The original `Q2.ipynb` notebook was successfully executed using the newly regenerated cleaned dataset.

The execution required the internal project dependency `eda/plot_style.py`, which is preserved in the original repository.

The notebook successfully generated:

- 24 CSV tables.
- 10 PNG figures.
- 10 PDF figures.

Comparison with the original EDA tables produced the following results:

- 21 tables were directly equivalent under the numerical comparison tolerance.
- 2 additional tables were equivalent after column-name harmonization or numerical normalization.
- 1 table, `data_quality.csv`, retained a difference in the number of unique `price_per_carat` values: 25,892 in the original dataset versus 25,937 in the regenerated dataset.

The remaining difference is consistent with possible floating-point precision effects, although its exact cause was not independently established.

#### Remaining Reproducibility Limitations

The raw-data cleaning and subsequent EDA workflow were successfully executed without modifying the original notebooks.

The final report was independently rendered using its retained datasets and analytical resources.

However, the automatic integration of all newly regenerated EDA resources into the final report was not tested. Exact visual equivalence of all regenerated figures was also not independently established.

Consequently, complete end-to-end reproducibility from raw data through every intermediate resource to the final report is not claimed.

All verification tests were conducted without overwriting the original scientific contributions, shared datasets, or finalized report sources.

## 10. Methodology

The analytical framework includes:

- Exploratory data analysis
- Descriptive statistics and visualisations
- Hedonic ordinary least squares regressions
- Logarithmic price and carat transformations
- HC3 heteroskedasticity-robust standard errors
- Interaction models
- Wald tests
- Model diagnostics
- Robustness and sensitivity analyses

Detailed model specifications, reference categories, results, and methodological limitations are presented in the final report.

## 11. Limitations

- The datasets represent historical online retail catalogues from 2020.
- Listed prices do not necessarily correspond to actual transaction prices.
- The primary dataset represents a single retailer.
- Unobserved product and market characteristics may influence pricing.
- Certification laboratories are unevenly distributed across diamond origins.
- The Cartier dataset contains finished jewellery products rather than individual loose diamonds.
- Observational data cannot establish causal effects or directly measure consumer willingness to pay.

## 12. Academic Context

This repository was developed as part of the Data Science Methods for Management course at the University of Lausanne.

**Group S — December 2026**
