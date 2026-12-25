# -*- coding: utf-8 -*-
"""fill_tables.py: copy manuscript/latex/tables/tab_*.tex between the '% BEGIN name' / '% END name' markers of main.tex."""
import os, re
H = os.path.dirname(os.path.abspath(__file__)); L = os.path.join(H, "..", "manuscript", "latex")
p = os.path.join(L, "main.tex"); s = open(p, encoding="utf-8").read()
for f in sorted(os.listdir(os.path.join(L, "tables"))):
    n = f[:-4]; body = open(os.path.join(L, "tables", f), encoding="utf-8").read()
    s = s.replace("\\input{tables/%s}" % n, "%% BEGIN %s\n%% END %s" % (n, n))
    a, b = "% BEGIN " + n + "\n", "% END " + n
    s, k = re.subn(re.escape(a) + ".*?" + re.escape(b), lambda m: a + body + b, s, flags=re.S)
    print(n, k)
open(p, "w", encoding="utf-8").write(s)
