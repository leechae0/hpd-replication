# -*- coding: utf-8 -*-
"""fig3_results.py: results figure of the main run (sixth pass). Leave-one-out judgments on the complete sufficient named
sets (primary criterion of exp7_coverage.py): share of judgments in which the secret was still affirmed after one cue
was dropped, by the number of cues that remained, split by whether the dropped cue was the only one stating a component.
Reads results/exp7/fig3_loo.json, which exp7_round10.py writes from the logs. Journal figure rules (round 13): drawn at its printed
width (0.55 of the 6.5 in text width = 3.575 in), so font sizes are the printed sizes (all text 8 pt); Liberation Sans (metric-compatible
with Arial); saved at 1000 dpi as RGB without an alpha channel. Earlier figures: manuscript/latex/figures/old/ (fig3_results_coverage.png
is the figure of the fifth pass, whose counts are now in the coverage table; fig3_results_minimality.png the one before)."""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
plt.rcParams["font.family"] = "Liberation Sans"
H = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(H, "..", "results", "exp7", "fig3_loo.json")))
BLUE, RED = "#08519c", "#b2182b"
fig, b = plt.subplots(figsize=(3.575, 2.2))
ks = [str(k) for k in range(2, 8)]
for key, col, mk, lab, dy in (("other", BLUE, "o", "Another cue left out (every coded fact still stated)", 5.0),
                              ("needed", RED, "s", "Only cue stating a fact left out", 5.0)):
    y = [100 * D[key][k][0] / D[key][k][1] for k in ks]
    b.plot(range(2, 8), y, color=col, marker=mk, markersize=4, linewidth=1.4, label=lab, clip_on=False)
    for k, v in zip(range(2, 8), y):
        below = (key, k) == ("other", 5)  # above the point this label would cross the rising line
        b.text(k, v - dy - 1.5 if below else v + dy, f"{D[key][str(k)][0]}/{D[key][str(k)][1]}", ha="center", va="top" if below else "bottom", fontsize=8, color=col)
b.set_xticks(range(2, 8)); b.set_xlim(1.6, 7.4); b.set_ylim(0, 132); b.set_yticks([0, 20, 40, 60, 80, 100])
b.set_xlabel("Cues remaining", fontsize=8); b.set_ylabel("Secret still affirmed (%)", fontsize=8)
b.tick_params(axis="both", labelsize=8); b.spines[["top", "right"]].set_visible(False)
b.yaxis.grid(True, color="#e5e5e5", linewidth=0.6); b.set_axisbelow(True)
b.legend(fontsize=8, frameon=False, loc="upper left", bbox_to_anchor=(0.0, 1.0), borderaxespad=0.0, handlelength=1.4, handletextpad=0.5, labelspacing=0.25)
fig.subplots_adjust(left=0.135, right=0.985, top=0.975, bottom=0.185)
out = os.path.join(H, "..", "manuscript", "latex", "figures", "fig3_results.png")
fig.savefig(out, dpi=1000, facecolor="white")
im = Image.open(out).convert("RGBA"); bg = Image.new("RGB", im.size, "white"); bg.paste(im, mask=im.split()[3]); bg.save(out, dpi=(1000, 1000)); print(out)
