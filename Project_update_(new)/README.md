# Group S — Project Update (16 November 2026)

This folder follows the official `do-unil/project-template` directory structure.
The substantive analysis (including RQ1–RQ3 outputs) is unchanged from the reviewed Group S report; only the project layout, relative paths, and template configuration have been adapted.

## Directory structure

- `data/raw/Brilliant-Diamonds` — original Brilliant Earth dataset (unchanged)
- `data/raw/cartier_catalog.csv` — original Cartier dataset (unchanged)
- `data/processed/diamonds_clean.csv` — shared cleaned dataset (unchanged)
- `report/report.qmd` — **main source**, equivalent to the official template's `report/report.qmd`
- `report/sections/_*.qmd` — Introduction, Data, EDA, Analysis, Conclusion
- `report/images/figures/` — EDA figures
- `report/tables/` — supplementary tables
- `report/references.bib` — bibliography
- `src/project_setup.py` — template-compatible Python environment initialization
- `requirements.txt` — Python dependencies
- `update_S.html` — **file for Moodle**, after group review
- `report/report.html` — a copy for browsing inside the template structure

## How to open and render (macOS / VS Code)

1. Extract this ZIP anywhere on your Mac.
2. In VS Code use **File > Open Folder** and select `Project_Update_Group_S_TEMPLATE_OFFICIEL`.
3. Open `report/report.qmd` (not the existing HTML).
4. If needed, install requirements in **Terminal**:
   `python3 -m pip install -r requirements.txt`
5. Use **Cmd + Shift + P > Quarto: Render Document > HTML**.
6. Quarto produces `report/report.html`. Preview it in Chrome.
7. To submit after a fresh successful render, **copy** `report/report.html` to the project root and **rename** the copy to `update_S.html` (do not change the main source filename).
8. Upload the file `update_S.html` to Moodle before the deadline.

Do not use the official template's example report content: its example datasets and teaching notes are not part of the Group S study.

## Notes on what changed

- Main source moved from `update_S.qmd` at root to `report/report.qmd`.
- Sections and bibliography moved under `report/`, with visual assets in `report/images/`.
- Raw and processed datasets separated according to the template.
- Python paths updated to find the project root; `src/project_setup.py` is loaded as in the template.
- Colors and HTML options brought into line with the official example, while protecting abstract readability.
- **No statistical models, analyses, results, or findings were edited.**

The supplied `update_S.html` is the previously generated standalone HTML. Changes to source files require a fresh Quarto render; this packaged HTML is not proof that the reorganized source has been rendered on the user's Mac.
