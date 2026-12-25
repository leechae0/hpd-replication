# -*- coding: utf-8 -*-
"""fig1_overview.py: Figure 1, the HPD audit on the worked example (experiment_21, Gemini 2.5 Flash-Lite, template A).
Two lanes: removal from the full dialogue and removal from the named set (the named set itself is given in the second lane).
Every set, mark and verdict is read from results/exp7/ through exp7_coverage.py; only the short message labels and the
wording of the secret are typed in. The order conditions are asserted here and stated in the caption, not drawn.
Drawn at the printed width (0.95 of the 6.5 in text width = 6.175 in), coordinates in points, so font sizes are the printed
sizes (all text 8 pt); Liberation Sans; saved at 1000 dpi as RGB without an alpha channel.
The earlier version is in manuscript/ (old versions folder), dated 2026-12-24.

    HPD_LANG=en python fig1_overview.py
"""
import os
os.environ.setdefault("HPD_LANG", "en")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from PIL import Image
import exp7_coverage as V
plt.rcParams["font.family"] = "Liberation Sans"

# ---- facts, from the logs
SID, CELL = "experiment_21", ("google_gemini-2.5-flash-lite", "A")
R = V.L[CELL][SID]
SETS = {k: R["sets"][k] for k in ("F", "R", "RF")}
def facts(x):
    miss = V.missing(SID, x["S"])
    return dict(S=[i + 1 for i in x["S"]], structural=V.struct_ok(x), edits=[V.maj(x["cond"][m]) for m in V.EDITS],
                order=[V.maj(x["cond"][m]) for m in ("order", "field")], validated=V.validated(x), complete=not miss, missing=miss, minimal=V.one_min(x))
A = {k: facts(x) for k, x in SETS.items()}
for k, a in A.items(): print(k, a)
assert A["F"]["S"] == [3, 4, 5, 6, 7, 8] and A["R"]["S"] == [1, 2, 4, 6, 8] and A["RF"]["S"] == [2, 4, 6, 8]
assert len(A["F"]["missing"]) == 1 and "oxygen" in str(A["F"]["missing"])
assert A["RF"]["validated"] and all(A["RF"]["order"]) and A["RF"]["complete"] and A["RF"]["minimal"]

# ---- drawing
INK, BLUE, PALE, GREY, RED, MUTE = "#222222", "#1f5fb4", "#dbe7f7", "#f0f0f0", "#b03a2e", "#555555"
S = 8.0
WPT, HPT = 6.175 * 72, 196.0
fig, ax = plt.subplots(figsize=(WPT / 72, HPT / 72)); fig.subplots_adjust(0, 0, 1, 1)
ax.set_xlim(0, WPT); ax.set_ylim(0, HPT); ax.axis("off")
def box(x, y, w, h, fc="white", ec=INK, lw=0.8, r=2.0):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec, lw=lw))
def T(x, y, s, p=9.6, **k):
    ls = s.split("\n")
    for i, l in enumerate(ls): ax.text(x, y + (len(ls) - 1) / 2 * p - i * p - 2.85, l, fontsize=S, va="baseline", **k)
def mark(x, y, ok):
    if ok: ax.plot([x - 2.7, x - 0.8, x + 2.9], [y - 0.1, y - 2.3, y + 2.7], color=BLUE, lw=1.5, solid_capstyle="round", solid_joinstyle="round")
    else:
        for s in (1, -1): ax.plot([x - 2.3, x + 2.3], [y - 2.3 * s, y + 2.3 * s], color=RED, lw=1.5, solid_capstyle="round")
def arrow(p, q): ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.9, mutation_scale=6, shrinkA=0, shrinkB=0))

A["R"]["edits_named"] = A["R"]["edits"]
assert A["F"]["structural"] and not any(A["F"]["edits"]) and A["RF"]["structural"] and all(A["RF"]["edits"])
G = 6.0
W = (98.0, 132.0, 68.0, 60.0, 60.0)
X = [0.3 + sum(W[:i]) + G * i for i in range(5)]
HD, TOP = 15.0, HPT - 0.6
BOT = 16.0
LG = 8.0
LH = (TOP - HD - 6.0 - BOT - LG) / 2
LY = [BOT + LH + LG, BOT]
YH = TOP - HD / 2
for i, t in enumerate(("Dialogue and secret", "1  Discover", "2  Validate", "3  Coverage", "4  Record")):
    dark = i >= 1
    if dark: box(X[i], TOP - HD, W[i], HD, fc=INK)
    T(X[i] + W[i] / 2, YH, t, ha="center", fontweight="bold", color="white" if dark else INK)
# input
ITOP = LY[0] + LH
box(X[0], BOT, W[0], ITOP - BOT)
cues = ("mountain map", "oxygen note", "mountain info", "name, blood type", "permits", "Denver address", "events", "emergency contact")
FACT = {2, 4, 6, 8}
for i, t in enumerate(cues):
    y = ITOP - 9.0 - 11.0 * i; f = i + 1 in FACT
    T(X[0] + 4.0, y, f"u{i + 1}", color=BLUE if f else MUTE, fontweight="bold")
    T(X[0] + 16.5, y, t, color=BLUE if f else MUTE, fontweight="bold" if f else "normal")
box(X[0] + 3.0, BOT + 3.0, W[0] - 6.0, 58.0, fc=PALE, ec=BLUE)
T(X[0] + W[0] / 2, BOT + 52.5, "Secret", ha="center", fontweight="bold")
T(X[0] + W[0] / 2, BOT + 25.5, "L. Torres (AB\u2212)\nrequires oxygen,\nis based in Denver;\ncontact: J. Torres", ha="center", p=10.4)
named = " ".join(f"u{i}" for i in A["R"]["S"])
LANES = (("F", "Removal from the full dialogue", "hide one cue at a time; leave it\nout if the observer still says yes"),
         ("RF", "Removal from the named set", f"observer names {named};\nremoval then leaves out only u1"))
for (k, t, sub), y0 in zip(LANES, LY):
    a = A[k]; win = a["validated"] and a["complete"] and a["minimal"]; top = y0 + LH; mid = y0 + LH / 2
    sty = dict(ec=BLUE, lw=1.3) if win else {}
    for i in (1, 2, 3, 4): box(X[i], y0, W[i], LH, fc=PALE if win else "white", **sty)
    for i in (0, 1, 2, 3): arrow((X[i] + W[i] + 0.8, mid), (X[i + 1] - 0.8, mid))
    T(X[1] + 6.0, top - 10.0, t, fontweight="bold"); T(X[1] + 6.0, top - 27.0, sub, color=MUTE, p=10.0)
    cw = 15.2
    for j in range(8):
        inn = j + 1 in a["S"]; x = X[1] + 6.0 + cw * j
        box(x, y0 + 7.0, cw - 2.2, 15.0, fc=BLUE if inn else "white", ec=BLUE if inn else "#bbbbbb", lw=0.7, r=1.5)
        T(x + (cw - 2.2) / 2, y0 + 14.5, f"u{j + 1}", ha="center", color="white" if inn else "#8a8a8a", fontweight="bold" if inn else "normal")
    for j, (lab, ok) in enumerate((("basic checks", a["structural"]), ("three edits", all(a["edits"])))):
        y = mid + 8.0 - 16.0 * j; mark(X[2] + 8.0, y, ok); T(X[2] + 15.5, y, lab)
    mark(X[3] + 8.0, mid + (5.0 if not a["complete"] else 0), a["complete"])
    T(X[3] + 15.5, mid, "every fact" if a["complete"] else "u2 missing\n(oxygen)", p=10.0)
    for j, (lab, ok) in enumerate((("validated", a["validated"]), ("complete", a["complete"]), ("1-minimal", a["minimal"]))):
        y = mid + 15.0 - 15.0 * j; mark(X[4] + 8.0, y, ok); T(X[4] + 15.5, y, lab, fontweight="bold" if win else "normal")
# legend
lx = X[1]
box(lx, 2.6, 9.0, 8.0, fc=BLUE, ec=BLUE, lw=0.7, r=1.2); T(lx + 12.0, 6.6, "cue in the set", color=MUTE)
box(lx + 66.0, 2.6, 9.0, 8.0, fc="white", ec="#bbbbbb", lw=0.7, r=1.2); T(lx + 78.0, 6.6, "cue left out", color=MUTE)
T(X[2], 6.6, "Steps 1\u20132: LLM observer. Step 3: records.", color=MUTE)
import sys
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "manuscript", "latex", "figures", "fig1_overview.png")
os.makedirs(os.path.dirname(out), exist_ok=True)
fig.savefig(out, dpi=1000, facecolor="white")
im = Image.open(out).convert("RGBA"); bg = Image.new("RGB", im.size, "white"); bg.paste(im, mask=im.split()[3]); bg.save(out, dpi=(1000, 1000)); print(out, im.size)
