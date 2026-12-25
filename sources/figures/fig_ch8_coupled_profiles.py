"""
Figure: sulfate and methane calculated for three supplies of organic carbon (Chapter 8).

Draws the English and Russian versions from data/ch8_coupled_profiles.csv,
which ch8_coupled_model.py writes. No model run is needed here.
"""

import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["pdf.fonttype"] = 42

# ── palette (shared with the other figures) ───────────────────────────
green, sand, red = "#4A7C59", "#C08A52", "#B5452A"
grey, light_grey = "#333333", "#D9D9D9"

ROOT = Path(__file__).resolve().parents[2]
CASES = ("half supply", "reference", "double supply")
TEXT = {
    "sources/img": dict(
        titles=("Half the supply", "Reference supply", "Double the supply"),
        sulfate="sulfate", methane="methane", crossing="≈{:.0f} cm", none="methane stays\nnear zero",
        x="porewater concentration (mmol/L)", y="depth (cm)"),
    "translations/ru/img": dict(
        titles=("Вдвое меньше", "Исходное поступление", "Вдвое больше"),
        sulfate="сульфат", methane="метан", crossing="≈{:.0f} cm", none="метана\nпочти нет",
        x="концентрация в поровой воде (mmol/L)", y="глубина (cm)"),
}

with open(Path(__file__).resolve().parent / "data/ch8_coupled_profiles.csv") as f:
    rows = list(csv.DictReader(f))
profiles = {c: np.array([[float(r[k]) for k in ("depth_cm", "sulfate_mM", "methane_mM")]
                         for r in rows if r["case"] == c]).T for c in CASES}

for folder, t in TEXT.items():
    fig, axes = plt.subplots(1, 3, figsize=(9.0, 5.4), sharex=True, sharey=True, dpi=300)
    for ax, case, title in zip(axes, CASES, t["titles"]):
        z, so4, ch4 = profiles[case]
        ax.plot(so4, z, color=sand, linewidth=2.6, zorder=4)
        ax.plot(ch4, z, color=green, linewidth=2.6, zorder=4)
        ax.set_title(title, fontsize=12, fontweight="bold", color=grey, pad=10)
        i = int(np.argmax(ch4 > so4))
        if i:
            depth = np.interp(0, (ch4 - so4)[i - 1:i + 1], z[i - 1:i + 1])
            ax.axhline(depth, color=red, linewidth=1.4, linestyle=(0, (6, 4)), zorder=3)
            ax.text(43, depth - 5, t["crossing"].format(5 * round(depth / 5)), ha="right", va="bottom",
                    fontsize=11, fontweight="bold", color=red)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
        for side in ("left", "bottom"):
            ax.spines[side].set_color(light_grey)
        ax.tick_params(length=0, colors="#666666", labelsize=10)
    label = dict(fontsize=12, fontweight="bold", va="center")
    axes[0].text(17, 90, t["sulfate"], color=sand, **label)
    axes[0].text(1.2, 25, t["none"], color=green, fontsize=10.5, va="center")
    axes[1].text(21, 40, t["sulfate"], color=sand, **label)
    axes[1].text(12.5, 250, t["methane"], color=green, **label)
    axes[2].text(17, 230, t["methane"], color=green, **label)
    axes[0].set_xlim(0, 44)
    axes[0].set_ylim(400, 0)
    axes[0].set_ylabel(t["y"], fontsize=11.5, color=grey)
    axes[1].set_xlabel(t["x"], fontsize=11.5, color=grey, labelpad=8)
    fig.tight_layout(w_pad=2)
    base = ROOT / folder / "ch8_coupled_profiles"
    fig.savefig(base.with_suffix(".png"), dpi=300, facecolor="white")
    fig.savefig(base.with_suffix(".pdf"), facecolor="white", metadata={"CreationDate": None})
    plt.close(fig)
    print("Saved", base.relative_to(ROOT))
