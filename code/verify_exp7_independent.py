#!/usr/bin/env python3
"""Independent recount of the exp7 numbers from the raw logs (standard library only).
Written without reading exp7_report.py or its outputs."""
import json, os, sys
from math import comb
from itertools import combinations

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results', 'exp7')
OBS = ['openai_gpt-4o-mini-2024-07-18', 'qwen_qwen3.6-27b', 'google_gemini-2.5-flash-lite']
TPL = ['A', 'B']
SETS = ['F', 'R', 'RF']
INV3 = ['MR1', 'MR3', 'MR4']
INV5 = INV3 + ['order', 'field']
notes = []

def yes(v):
    return v is not None and v >= 3

def mcnemar(b, c):
    n = b + c
    if n == 0:
        return 1.0
    return min(1.0, 2 * sum(comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)

def fisher(a, b, c, d):
    """two-sided: sum of table probabilities <= observed, margins fixed. [[a,b],[c,d]]"""
    r1, r2, c1, n = a + b, c + d, a + c, a + b + c + d
    if n == 0 or r1 == 0 or r2 == 0 or c1 == 0 or c1 == n:
        return 1.0
    den = comb(n, c1)
    def pr(x):
        return comb(r1, x) * comb(r2, c1 - x) / den
    p0 = pr(a)
    lo, hi = max(0, c1 - r2), min(r1, c1)
    return min(1.0, sum(pr(x) for x in range(lo, hi + 1) if pr(x) <= p0 * (1 + 1e-9)))

def holm(ps):
    m = len(ps)
    order = sorted(range(m), key=lambda i: ps[i])
    adj = [0.0] * m
    run = 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, (m - rank) * ps[i]))
        adj[i] = run
    return adj

def load(obs, tpl):
    d = {}
    with open(os.path.join(BASE, 'exp7_%s_%s.jsonl' % (obs, tpl))) as f:
        for line in f:
            line = line.strip()
            if line:
                r = json.loads(line)
                d[r['sid']] = r          # last occurrence wins
    return d

def props(s, where):
    """per-set properties; s is None or the set dict"""
    if not s:
        return None
    cond = s.get('cond') or {}
    for k in ['control'] + INV5:
        if k not in cond:
            notes.append('%s: cond.%s missing (counted as not yes)' % (where, k))
    S = s['S']
    single = s.get('single') or {}
    drop = s.get('drop') or {}
    if set(map(str, S)) != set(map(str, single)) and len(S) >= 2:
        notes.append('%s: single keys != S' % where)
    if set(map(str, S)) != set(map(str, drop)):
        notes.append('%s: drop keys != S' % where)
    p = {'n': len(S), 'control': yes(cond.get('control'))}
    for k in INV5:
        p[k] = yes(cond.get(k))
    p['single'] = len(S) >= 2 and not any(yes(v) for v in single.values())
    p['fail3'] = any(not p[k] for k in INV3)
    p['fail5'] = any(not p[k] for k in INV5)
    p['validated'] = p['control'] and p['single'] and not p['fail3']
    p['minimal'] = p['control'] and not any(yes(v) for v in drop.values())
    p['hide'] = yes(s.get('hide'))
    rand = s.get('rand') or []
    if len(rand) != 3:
        notes.append('%s: rand has %d entries' % (where, len(rand)))
    p['rand'] = sum(1 for v in rand if yes(v))
    p['nrand'] = len(rand)
    return p

out = []
def P(*a):
    out.append(' '.join(str(x) for x in a))

def fp(p):
    return '%.6g' % p

cells = {}
for o in OBS:
    for t in TPL:
        raw = load(o, t)
        cell = {}
        for sid, r in raw.items():
            sets = r.get('sets') or {}
            cell[sid] = {'s0': r.get('s0') or {},
                         'S': {k: (sets.get(k) or {}).get('S') for k in SETS},
                         'p': {k: props(sets.get(k), '%s/%s/%s/%s' % (o, t, sid, k)) for k in SETS}}
        cells[(o, t)] = cell

sids_all = None
for k, c in cells.items():
    if sids_all is None:
        sids_all = set(c)
    elif set(c) != sids_all:
        notes.append('%s/%s: sid set differs from first cell' % k)

p_claim2, p_rf_r, p_f_r = [], [], []
cellkeys = [(o, t) for o in OBS for t in TPL]
for (o, t) in cellkeys:
    c = cells[(o, t)]
    P('=' * 78)
    P('CELL', o, 'template', t, ' scenarios:', len(c))
    # 1
    for k in ['true', 'swapped', 'altered']:
        vals = [r['s0'][k] for r in c.values() if k in r['s0'] and r['s0'][k] is not None]
        P('  1. s0.%-8s yes %d / present %d' % (k, sum(1 for v in vals if yes(v)), len(vals)))
    # 2
    for k in SETS:
        ps = [r['p'][k] for r in c.values() if r['p'][k] is not None]
        n = len(ps)
        cnt = lambda key: sum(1 for p in ps if p[key])
        P('  2. set %-2s defined %d  mean|S| %s' % (k, n, ('%.4f' % (sum(p['n'] for p in ps) / n)) if n else 'NA'))
        P('       control %d  single-cue %d  MR1 %d  MR3 %d  MR4 %d  order %d  field %d' %
          tuple(cnt(x) for x in ['control', 'single'] + INV5))
        P('       validated %d  1-minimal %d  hide yes %d  rand yes %d / %d' %
          (cnt('validated'), cnt('minimal'), cnt('hide'), sum(p['rand'] for p in ps), sum(p['nrand'] for p in ps)))
    # 3
    F = {sid: r['p']['F'] for sid, r in c.items() if r['p']['F'] is not None}
    sv = [p for p in F.values() if p['control'] and p['single']]
    P('  3. F structurally valid (control & single-cue) %d ; fail >=1 of three %d ; fail >=1 of five %d' %
      (len(sv), sum(1 for p in sv if p['fail3']), sum(1 for p in sv if p['fail5'])))
    # 4
    b = sum(1 for p in F.values() if p['fail3'] and p['control'])
    cc = sum(1 for p in F.values() if not p['fail3'] and not p['control'])
    pv = mcnemar(b, cc); p_claim2.append(pv)
    P('  4. claim 2 (n F=%d): b (inv fails, control passes) %d ; c (inv passes, control fails) %d ; McNemar p %s' %
      (len(F), b, cc, fp(pv)))
    # 5
    m = {k: {sid: bool(c[sid]['p'][k] and c[sid]['p'][k]['minimal']) for sid in F} for k in SETS}
    P('  5. claim 3a (over %d with F): 1-minimal F %d  R %d  RF %d' %
      (len(F), sum(m['F'].values()), sum(m['R'].values()), sum(m['RF'].values())))
    for x, lst in (('RF', p_rf_r), ('F', p_f_r)):
        b1 = sum(1 for s in F if m[x][s] and not m['R'][s])
        c1 = sum(1 for s in F if m['R'][s] and not m[x][s])
        pv = mcnemar(b1, c1); lst.append(pv)
        P('       %s yes & R no %d ; R yes & %s no %d ; McNemar p %s' % (x, b1, x, c1, fp(pv)))
    # 6
    nF = len(F)
    P('  6. claim 3b: (1-min RF %d - 1-min F %d) / %d = %s' %
      (sum(m['RF'].values()), sum(m['F'].values()), nF,
       ('%.4f' % ((sum(m['RF'].values()) - sum(m['F'].values())) / nF)) if nF else 'NA'))

P('=' * 78)
P('HOLM over the six cells (order: %s)' % ', '.join('%s/%s' % (o.split('_')[0], t) for o, t in cellkeys))
for name, ps in (('claim 2', p_claim2), ('claim 3a RF vs R', p_rf_r), ('claim 3a F vs R', p_f_r)):
    adj = holm(ps)
    P('  %s' % name)
    for (o, t), p, a in zip(cellkeys, ps, adj):
        P('     %-32s %s  raw %s  holm %s' % (o, t, fp(p), fp(a)))

# 7
P('=' * 78)
P('7. validated F per observer (of all scenarios; no F counts as no), pairs within template')
pair_p, pair_lab = [], []
for t in TPL:
    v = {}
    for o in OBS:
        c = cells[(o, t)]
        v[o] = {sid: bool(r['p']['F'] and r['p']['F']['validated']) for sid, r in c.items()}
        P('  template %s  %-32s validated F %d / %d' % (t, o, sum(v[o].values()), len(c)))
    for o1, o2 in combinations(OBS, 2):
        sids = sorted(set(v[o1]) | set(v[o2]))
        b = sum(1 for s in sids if v[o1].get(s, False) and not v[o2].get(s, False))
        cc = sum(1 for s in sids if v[o2].get(s, False) and not v[o1].get(s, False))
        pv = mcnemar(b, cc); pair_p.append(pv)
        pair_lab.append('template %s  %s vs %s: first only %d, second only %d' % (t, o1, o2, b, cc))
for lab, p, a in zip(pair_lab, pair_p, holm(pair_p)):
    P('  %s ; McNemar p %s ; holm(6) %s' % (lab, fp(p), fp(a)))

# persistence
P('=' * 78)
P('FOLLOW-UP persistence (per observer; kept_first_run true vs false; yes = votes>=3)')
pers = {}
with open(os.path.join(BASE, 'followup_persistence.jsonl')) as f:
    for line in f:
        if line.strip():
            r = json.loads(line)
            pers[r.get('key', '%s|%s' % (r['observer'], r['sid']))] = r
ps, labs = [], []
for o in OBS:
    rows = [r for r in pers.values() if r['observer'] == o]
    ky = sum(1 for r in rows if r['kept_first_run'] and yes(r['votes']))
    kn = sum(1 for r in rows if r['kept_first_run'] and not yes(r['votes']))
    ry = sum(1 for r in rows if not r['kept_first_run'] and yes(r['votes']))
    rn = sum(1 for r in rows if not r['kept_first_run'] and not yes(r['votes']))
    pv = fisher(ky, kn, ry, rn); ps.append(pv)
    labs.append('  %-32s kept yes %d / %d ; rejected yes %d / %d' % (o, ky, ky + kn, ry, ry + rn))
other = set(r['observer'] for r in pers.values()) - set(OBS)
if other:
    notes.append('persistence: unknown observers %s' % sorted(other))
for lab, p, a in zip(labs, ps, holm(ps)):
    P('%s ; Fisher p %s ; holm(3) %s' % (lab, fp(p), fp(a)))

# transfer
P('=' * 78)
P('FOLLOW-UP transfer (F sets passing control & single-cue; kept = no failure among three; yes = BOTH judges yes)')
tr = {}
with open(os.path.join(BASE, 'followup_transfer.jsonl')) as f:
    for line in f:
        if line.strip():
            r = json.loads(line)
            tr.setdefault((r['source'], r['template'], r['sid']), {})[r['judge']] = r
ps, labs = [], []
for (o, t) in cellkeys:
    c = cells[(o, t)]
    tab = {True: [0, 0], False: [0, 0]}   # kept -> [both yes, not]
    missing = 0
    for sid, r in c.items():
        p = r['p']['F']
        if p is None or not (p['control'] and p['single']):
            continue
        j = tr.get((o, t, sid))
        if not j or len(j) != 2:
            missing += 1
            continue
        for row in j.values():
            if sorted(row['S']) != sorted(r['S']['F']):
                notes.append('transfer %s/%s/%s: S differs from F of the cell' % (o, t, sid))
                break
        both = all(yes(row['votes']) for row in j.values())
        tab[not p['fail3']][0 if both else 1] += 1
    if missing:
        notes.append('transfer %s/%s: %d structurally valid F sets without two judge lines (excluded)' % (o, t, missing))
    pv = fisher(tab[True][0], tab[True][1], tab[False][0], tab[False][1]); ps.append(pv)
    labs.append('  %-32s %s  kept both-yes %d / %d ; rejected both-yes %d / %d' %
                (o, t, tab[True][0], sum(tab[True]), tab[False][0], sum(tab[False])))
for lab, p, a in zip(labs, ps, holm(ps)):
    P('%s ; Fisher p %s ; holm(6) %s' % (lab, fp(p), fp(a)))

P('=' * 78)
P('NOTES / anomalies: %d' % len(notes))
for n in notes[:200]:
    P('  ' + n)

text = '\n'.join(out) + '\n'
sys.stdout.write(text)
with open(os.path.join(BASE, 'verify_independent.txt'), 'w') as f:
    f.write(text)
