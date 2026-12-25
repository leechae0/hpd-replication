# -*- coding: utf-8 -*-
"""fig2_design.py: Figure 2, the design of the main run (tenth pass: RQ1 the checks, RQ2 the two outputs, RQ3 stability; fourteenth pass: the last column holds the 1-minimality test and the two hiding conditions; fifteenth pass: it is headed "1-minimality and hiding" and says "leave out"). Writes manuscript/latex/figures/fig2_evaluation.png.
Journal figure rules (round 13): drawn at the printed width (0.80 of the 6.5 in text width = 5.2 in), coordinates in
points, so font sizes are the printed sizes (all text 8 pt); Liberation Sans (metric-compatible with Arial);
saved at 1000 dpi as RGB without an alpha channel."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from PIL import Image
plt.rcParams["font.family"] = "Liberation Sans"

H = os.path.dirname(os.path.abspath(__file__))
WPT, HPT = 5.2 * 72, 180.0
fig, ax = plt.subplots(figsize=(WPT / 72, HPT / 72)); fig.subplots_adjust(0, 0, 1, 1)
ax.set_xlim(0, WPT); ax.set_ylim(0, HPT); ax.axis("off")
INK, MUTE, FILL, ACC = "#1f2933", "#52606d", "#f2f4f7", "#1f5fb4"
F, P = 8.0, 9.2
def T(x, y, s, **k):
    """Text centred vertically on y, lines placed one by one at the fixed pitch P."""
    ls = s.split("\n")
    for i, l in enumerate(ls): ax.text(x, y + (len(ls) - 1) / 2 * P - i * P - 2.85, l, fontsize=F, va="baseline", **k)

# left: the six cells
YT = HPT - 6.0
T(0.5, YT, "Six cells, 116 dialogues each", ha="left", fontweight="bold", color=INK)
CX, CW, CG = 52.0, 12.5, 4.0
T(CX + CW + CG / 2, HPT - 24.0, "Template", ha="center", color=MUTE)
for j, t in enumerate("AB"):
    T(CX + CW / 2 + (CW + CG) * j, HPT - 35.5, t, ha="center", color=MUTE)
for i, o in enumerate(("GPT-4o-mini", "Qwen3.6-27B", "Gemini 2.5\nFlash-Lite")):
    y = HPT - 52.0 - 23.0 * i
    T(0.5, y, o, ha="left", color=INK)
    for j in range(2):
        ax.add_patch(FancyBboxPatch((CX + (CW + CG) * j, y - CW / 2), CW, CW, boxstyle="round,pad=0,rounding_size=1.5", fc="white", ec=ACC, lw=0.8))
ax.plot([0.5, CX + 2 * CW + CG], [49.0, 49.0], color=ACC, lw=1.0)
T(0.5, 23.5, "RQ3  Stability\n(Section 4.5):\ntime, conditions,\nobservers", ha="left", color=ACC)

# right: the judgments made in every cell
X0, G, Y, HH = 87.6, 3.0, 0.6, HPT - 14.0
WS = (57.0, 55.0, 52.4, 55.0, 55.0)
T(X0 + 28.0 + (sum(WS) + 4 * G) / 2, YT, "Judged or coded in every cell", ha="center", fontweight="bold", color=INK)
S = [("Sanity checks", ("benchmark\nsecret", "secret of\nanother\ndialogue", "altered\nsecret"), "Section 4.2"),
     ("Cue sets", ("returned set\n(cue removal)", "named set\n(one call)", "removal from\nthe named set"), "RQ2\nSection 4.4"),
     ("Validation", ("unchanged\ncontrol", "single cue", "rephrasing", "irrelevant\ninsertion", "entity\nsubstitution", "cue order", "field order"), "RQ1\nSection 4.3"),
     ("Coverage", ("for every set:\na message for\neach fact that\nthe secret\nstates?", "(coded from\nthe records)"), "RQ2\nSection 4.4"),
     ("1-minimality\nand hiding", ("1-minimality:\nleave out each\ncue of a set", "hiding:\nhide the set", "hide as many\nrandom cues"), "Sections\n4.4, 4.2")]
TAG = 25.0
for k, (t, ls, tag) in enumerate(S):
    W = WS[k]; x = X0 + sum(WS[:k]) + k * G
    ax.add_patch(FancyBboxPatch((x, Y), W, HH, boxstyle="round,pad=0,rounding_size=2.0", fc=FILL, ec=MUTE, lw=0.7))
    T(x + W / 2, Y + HH - 8.5, t, ha="center", fontweight="bold", color=INK)
    n = sum(l.count("\n") + 1 for l in ls)
    top, bot = Y + HH - 17.0, Y + TAG + 3.0
    gap = min((top - bot - n * P) / len(ls), 14.0)
    yy = top - (top - bot - n * P - gap * len(ls)) / 2 - gap / 2
    if len(ls) < 5: yy = top - gap / 2 - 2.0
    for l in ls:
        m = l.count("\n") + 1
        T(x + W / 2, yy - m * P / 2, l, ha="center", color=INK)
        yy -= m * P + gap
    ax.plot([x + 3.0, x + W - 3.0], [Y + TAG, Y + TAG], color=ACC, lw=0.9)
    T(x + W / 2, Y + TAG / 2, tag, ha="center", color=ACC)
out = os.path.join(H, "..", "manuscript", "latex", "figures", "fig2_evaluation.png")
fig.savefig(out, dpi=1000, facecolor="white")
im = Image.open(out).convert("RGBA"); bg = Image.new("RGB", im.size, "white"); bg.paste(im, mask=im.split()[3]); bg.save(out, dpi=(1000, 1000)); print(out)
