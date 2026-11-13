"""Shared plotting conventions for the group report."""

import matplotlib.pyplot as plt
import seaborn as sns

ORIGIN_ORDER = ["natural", "lab"]
ORIGIN_PALETTE = {"natural": "#236B8E", "lab": "#D87832"}


def apply_report_style():
    sns.set_theme(style="whitegrid", context="notebook", font_scale=1.05)
    plt.rcParams.update({
        "figure.figsize": (10, 6),
        "figure.dpi": 110,
        "savefig.dpi": 300,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.titleweight": "bold",
        "pdf.fonttype": 42,
    })
