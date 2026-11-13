# Part 2 — EDA & visualisation

Open `Q2.ipynb` from the project root and run all cells in order using a Python environment with the packages in `eda/requirements.txt`.

Input: `data/diamonds_clean.csv`, produced by the group's cleaning work. The source CSV is never overwritten.

Outputs in `eda/outputs/`:

- `tables/`: data checks, descriptive statistics, counts, group medians and upper-tail sensitivity (CSV).
- `figures/`: distributions, origin comparisons, carat/price relationships, comparisons by cut, colour, clarity, shape and certification (PNG and PDF).
- `eda_findings.md`: descriptive figures calculated from the data and interpretation limits.

All charts except the reproducibly sampled scatterplot use the full dataset. Boxplots hide outlier markers without removing observations. The separate sensitivity table excludes carat values above the pooled 99th percentile. Carat intervals are left-inclusive: <0.5, 0.5–<1, 1–<1.5, 1.5–<2, 2+.

Reuse the group style from a notebook running at the repository root:

```python
from eda.plot_style import apply_report_style, ORIGIN_ORDER, ORIGIN_PALETTE
apply_report_style()
```

This workstream describes unadjusted prices. It does not estimate the regression premium or infer a causal effect of rarity.
