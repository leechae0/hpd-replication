# -*- coding: utf-8 -*-
"""fig2_results.py: Figure 2, the two main results over the six cells (three observers x templates A, B).
Left: 1-minimal sets, share of all returned and of all named sets (main run; Table tab:bases).
Right: returned sets that passed both structural checks and lost the secret under at least one of the three edits (validation
rerun) or in at least one of three unchanged repetitions (results/exp10), both read on the first line (Table tab:inv).
All counts are computed from the logs with the definitions of exp7_round18.py and exp10_report.py and asserted against
the table bodies in manuscript/latex/tables/. Drawn at the full text width (6.5 in), all text 8 pt, Liberation Sans, 1000 dpi RGB.

    HPD_LANG=en python fig2_results.py
"""
import os
os.environ.setdefault("HPD_LANG", "en")
import collections, json, re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
from exp7_coverage import L, CELLS, SHORT, struct_ok, one_min, D
import exp7_controls_report as K
plt.rcParams["font.family"] = "Liberation Sans"
H = os.path.dirname(os.path.abspath(__file__)); LATEX = os.path.join(H, "..", "manuscript", "latex")

def body(name):
    b = open(os.path.join(LATEX, "tables", name + ".tex"), encoding="utf-8").read()
    return [[v.strip() for v in l.rstrip("\\ ").split(" & ")] for l in b.strip().splitlines()]
rows = []
for c, tb, ti in zip(CELLS, body("tab_bases"), body("tab_invrep"), strict=True):
    F = {s: r["sets"]["F"] for s, r in L[c].items() if r["sets"]["F"]}; N = [r["sets"]["R"] for r in L[c].values() if r["sets"]["R"]]
    tag = re.sub(r"[^A-Za-z0-9._-]+", "_", c[0]); Q = collections.defaultdict(dict); E = collections.defaultdict(dict)
    for x in map(json.loads, open(os.path.join(D, "..", "exp10", f"repeat_{tag}_{c[1]}.jsonl"), encoding="utf-8")): Q[x["sid"]][x["rep"]] = x["outs"]
    for x in K.C[c]:
        if x["ctl"] in "AD": E[x["sid"]][x["cond"]] = x["outs"]
    base = [s for s in F if struct_ok(F[s])]; assert all(len(Q[s]) == 3 for s in base)
    lost = lambda outs: any(not K.yes(o, K.first) for o in outs)
    r = dict(cell=c, ret=(sum(map(one_min, F.values())), len(F)), named=(sum(map(one_min, N)), len(N)),
             edits=(sum(lost(E[s][m] for m in ("MR1", "MR3", "MR4")) for s in base), len(base)),
             reps=(sum(lost(Q[s][k] for k in (1, 2, 3)) for s in base), len(base)))
    f = lambda p: f"{p[0]} ({100 * p[0] / p[1]:.0f}\\%)"
    assert tb[:2] == ti[:2] == [SHORT[c[0]], c[1]], (tb, ti)
    assert (int(tb[2]), tb[3], tb[5]) == (r["ret"][1], f(r["ret"]), f(r["named"])), (tb, r)
    assert (int(ti[7]), ti[9], ti[10]) == (r["edits"][1], f(r["edits"]), f(r["reps"])), (ti, r)
    rows.append(r); print(SHORT[c[0]], c[1], {k: f"{v[0]}/{v[1]} = {100 * v[0] / v[1]:.1f}%" for k, v in r.items() if k != "cell"})

INK, MUTE, BLUE, GREY = "#222222", "#555555", "#08519c", "#6b6b6b"
fig, axs = plt.subplots(1, 2, figsize=(6.5, 2.3), sharey=True)
fig.subplots_adjust(left=0.205, right=0.985, top=0.80, bottom=0.165, wspace=0.09)
Y = [7.3, 6.3, 4.8, 3.8, 2.3, 1.3]
def panel(ax, hi, lo, title, lh, ll, xmax, step, xlab):
    for y, r in zip(Y, rows):
        a, b = (100 * r[k][0] / r[k][1] for k in (hi, lo))
        ax.plot([b, a], [y, y], color="#c9d3df", lw=2.2, zorder=1, solid_capstyle="butt")
        ax.plot(b, y, "s", ms=5.2, mfc="white", mec=GREY, mew=1.2, zorder=3, clip_on=False)
        ax.plot(a, y, "o", ms=6.2, mfc=BLUE, mec=BLUE, zorder=3)
        ax.annotate(f"{a:.0f}%", (a, y), (6, 0), textcoords="offset points", va="center_baseline", fontsize=8, color=INK, fontweight="bold")
        ax.annotate(f"{b:.0f}%", (b, y), (-6, 0), textcoords="offset points", va="center_baseline", ha="right", fontsize=8, color=INK)
    ax.set_xlim(-0.11 * xmax, xmax * 1.04); ax.set_ylim(0.6, 8.0); ax.set_xticks(range(0, xmax + 1, step)); ax.set_yticks([])
    ax.tick_params(axis="x", labelsize=8, length=2.5, color=MUTE, labelcolor=INK); ax.set_xlabel(xlab, fontsize=8, labelpad=2)
    ax.spines[["top", "right", "left"]].set_visible(False); ax.spines["bottom"].set_color(MUTE); ax.spines["bottom"].set_linewidth(0.7)
    ax.xaxis.grid(True, color="#ebebeb", lw=0.6); ax.set_axisbelow(True)
    ax.set_title(title, fontsize=8, fontweight="bold", loc="left", pad=17, color=INK)
    h = [ax.plot([], [], "o", ms=6.2, color=BLUE)[0], ax.plot([], [], "s", ms=5.2, mfc="white", mec=GREY, mew=1.2)[0]]
    ax.legend(h, [lh, ll], fontsize=8, frameon=False, ncol=2, loc="lower left", bbox_to_anchor=(0, 0.985), borderaxespad=0, borderpad=0.2,
              handlelength=0.8, handletextpad=0.4, columnspacing=1.2, labelcolor=INK)
panel(axs[0], "ret", "named", "(a) Removal finds minimal sets", "returned sets", "named sets", 100, 20, "1-minimal (% of sets)")
panel(axs[1], "edits", "reps", "(b) Edits reveal more than repetition", "three edits", "three repetitions", 50, 10, "Lost the secret at least once (% of returned sets)")
tr = axs[0].get_yaxis_transform()
for y, r in zip(Y, rows): axs[0].text(-0.03, y, r["cell"][1], transform=tr, ha="center", va="center_baseline", fontsize=8, color=INK)
for i in range(3): axs[0].text(-0.08, (Y[2 * i] + Y[2 * i + 1]) / 2, SHORT[rows[2 * i]["cell"][0]], transform=tr, ha="right", va="center_baseline", fontsize=8, color=INK)
out = os.path.join(LATEX, "figures", "fig2_results.png")
fig.savefig(out, dpi=1000, facecolor="white")
im = Image.open(out).convert("RGB"); im.save(out, dpi=(1000, 1000)); print(out, im.size)
