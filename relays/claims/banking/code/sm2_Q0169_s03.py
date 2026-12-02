#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0169 (S03 on row 1's census, refiling Q0162). My Q0168 census (sm2_Q0168_census.py, its
inputs, checks and orderings unchanged, re-run here), with "orientable" and S03 ("the act's first homology torsion-free")
applied in place of "a knot complement in S^3", which stays only where an ordering builds it in. Standard library,
mpmath, python-flint and sympy.

    python3 relays/claims/banking/code/sm2_Q0169_s03.py            # the census with S03
    python3 relays/claims/banking/code/sm2_Q0169_s03.py --control  # m003's H_1 read as torsion-free: K1 must fail, exit 1

H_1, computed here, never read from the producer's files:
  * a C5 member: from its presentation in main's frozen c5.json, the abelianised relators' Smith normal form;
  * a knot complement outside C5: Z;
  * a torus bundle: Z + coker(A - I), A its monodromy from its name (A94 section 3 D4).
K1: on every census bundle whose class is a C5 member, my presentation H_1 and my coker(A - I) agree; and every bundle's
coker(A - I) agrees with the frozen bundles.json h1. K2: S03 on the hyperbolic bundles selects exactly the classes of
LR (m004) and of m000.
For each ordering, under its own built-ins, with "orientable" (where it is defined) and S03 applied: is m004 first and
alone? D4's two literature surfaces have no H_1 on the census's inputs: the outcome is read with both dropped and with
both kept, and is "undecided" if the two differ (the card's pre-registered rule).
The Q0168 docstring follows.
sm2 (fam1-v1-unset-05): card Q0168 (row 1's census, A94, refiling Q0119), re-ranked with my own code from main's
frozen inputs (data/census/row1/ at ccccefbf4, each checked against main's README SHA-256). Standard library, mpmath
and python-flint.

    python3 relays/claims/banking/code/sm2_Q0168_census.py            # the census
    python3 relays/claims/banking/code/sm2_Q0168_census.py --control  # m004's crossing number read as 99: M4 must fall, exit 1

Read from the frozen files as the record (SnapPy's numbers, not recomputable at banking): isometry signatures,
orientability, cusps, tetrahedra, volumes, maximal cusp volumes, simplified presentations, the fillings' hyperbolicity,
the shape fields' |d_K| and integrality, and the objects SnapPy built for D1's and D2's 2 x 2 matrices.
Recomputed here from A94's definitions:
  * D1: every substitution on two and three letters with total image length at most 6, kept when primitive, classes up
    to permuting the letters and reversing every image; its matrix and determinant. Compared with subst.json's list.
  * D2: every primitive non-negative 2 x 2 matrix with Perron-Frobenius root below phi^2 + 1, and every primitive 3 x 3
    one with entries at most 2, up to simultaneous permutation; the root, by its minimal polynomial and a 50-digit value.
  * D3: each knot's Mahler measure from its Alexander polynomial: factored over Z (flint), cyclotomic factors 1 exactly,
    the rest from mpmath roots at 60 digits. Compared with the knots' frozen values.
  * D4: each bundle's monodromy from its name (A94 section 3 D4), its trace and determinant (checked against the file),
    lambda exactly from (|tr|, det); the genus-two and four-punctured-sphere minima from the literature, as A94 states.
  * D5: every reduced word in S, S^-1, T, T^-1 to length 12, its GL(2, Z) class by the attracting fixed point's
    continued fraction (A94 section 3 D5), each class's least length (13 beyond). Compared with words.json.
  * M7: the exceptional slopes recounted from fill.json's slope list.
Then, for each of the thirteen orderings: its domain, m004's dense and competition rank, its tie class, the
restrictions that apply (A94 section 4.2), every subset with the built-ins, the inclusion-minimal rescuing sets, the
outcome; and A94 section 6's verdict. The dating (section 5) needs main's history and is checked by
sm2_Q0168_dating.py beside this script: every restriction is after, the deciding commit being main's root.
"""
import hashlib, itertools, json, math, pathlib, sys
from fractions import Fraction as Fr
import mpmath as mp
import flint

CONTROL = "--control" in sys.argv
ROOT = pathlib.Path(__file__).resolve().parents[4]
D = ROOT / "data" / "census" / "row1"
SHA = {"arith.json": "103d24b0f08802e218b205f6a22aab58ea76e9c0f61a6f1e4553c2faded8d9b0",
       "bundles.json": "a46b52abb23b1e9ee20b54148dfaf12af23f1aad6e9632af670a1c705a8fa065",
       "c5.json": "450313cfb19f2163979ba41ef21285cc295209047c30ea74e941ae7823e60df2",
       "fill.json": "115b0d48b8cd045cd1d49eef5a70a7e1c102d805a527a05d34ad49560b433708",
       "knots_0.json": "07e1c6bf08a4fdc2e493a509a3fc5992e65309b1cadc436696f742a0b89dcaec",
       "knots_1.json": "41adb7b3dc21dcd9230786e247cd703bf5cd73c340d1191fc9778f715425907d",
       "knots_2.json": "66c1239212403029fbebef790fd5d946e4d1be8007f2d27e90eeac5cf8c6d442",
       "knots_3.json": "b7b95adb95a0b8d36a930fe074e0f9e016b51744adf5a20d9ce1fc571ac7a837",
       "subst.json": "bd3adbe679321ef5bcc47e016a05220400c68c90895f6bbcdc8967fe7731a8ad",
       "words.json": "0d5af95d682b9cb9e8dd167c69ad2f084c2c80e28d9533c224d25ef0e906ca17"}
J = {}
shas_ok = True
for f, h in SHA.items():
    raw = (D / f).read_bytes()
    shas_ok &= hashlib.sha256(raw).hexdigest() == h
    J[f] = json.loads(raw)
ok = {"inputs": shas_ok}
M004 = "cPcbbbiht"
mp.mp.dps = 60

# ===================================================================== objects: C5 and K merged by signature
C5 = J["c5.json"]["members"]
KN = sum((J["knots_%d.json" % i]["knots"] for i in range(4)), [])
CK = {k["signature"] for k in J["c5.json"]["census_knots"]}
OBJ = {}                                                  # signature -> dict
for m in C5:
    o = OBJ.setdefault(m["signature"], {"c5": [], "k": []}); o["c5"].append(m)
for k in KN:
    if k["hyperbolic"]:
        o = OBJ.setdefault(k["signature"], {"c5": [], "k": []}); o["k"].append(k)
def oname(s):
    o = OBJ[s]
    return o["c5"][0]["name"] if o["c5"] else o["k"][0]["name"]
def is_or(s): return all(m["orientable"] for m in OBJ[s]["c5"] + OBJ[s]["k"])
def is_knot(s): return bool(OBJ[s]["k"]) or s in CK
torus = sorted(k["name"] for k in KN if not k["hyperbolic"])
ok["K1 torus knots"] = torus == sorted(["K3a1", "K5a2", "K7a7", "K8n3", "K9a41", "K10n21", "K11a367"])

# ===================================================================== ranking machinery
def classes_num(vals, tol, exact_key=None):
    """values sorted, grouped by consecutive gaps; returns {member: class index}"""
    items = sorted(vals.items(), key=lambda kv: kv[1])
    cls = {}; c = 0; prev = None
    for name, v in items:
        if prev is not None:
            a, b = prev[1], v
            same = (exact_key and exact_key(prev[0]) == exact_key(name)) or abs(a - b) <= tol * max(abs(a), abs(b))
            if not same: c += 1
        cls[name] = c; prev = (name, v)
    return cls
def classes_exact(vals):
    keys = sorted(set(vals.values()))
    r = {k: i for i, k in enumerate(keys)}
    return {n: r[v] for n, v in vals.items()}

def rank_report(cls, target_members):
    """cls: member -> class index (lower better). target_members: members standing for m004."""
    best = min(cls[t] for t in target_members)
    dense = 1 + best
    comp = 1 + sum(1 for c in cls.values() if c < best)
    tie = sorted(m for m, c in cls.items() if c == best)
    first = sorted(m for m, c in cls.items() if c == 0)
    return dense, comp, len(cls), tie, first

# an ordering: members (id), value, stands-for (signature or None), predicates for the five restrictions, built-ins
RESTR = ["orientable", "knot", "unimodular", "two letters", "the sign"]
def evaluate(name, members, value_cls_fn, stands, preds, builtin, desc):
    """members: list of ids; preds[r][id] -> bool (absent restriction: not defined); stands[id] -> signature/None"""
    SPEC[name] = (members, value_cls_fn, stands, preds, builtin)
    applicable = [r for r in RESTR if r in preds and any(not preds[r][m] for m in members)]
    for b in builtin: assert b in applicable, (name, b)
    others = [r for r in applicable if r not in builtin]
    def fa(subset):
        dom = [m for m in members if all(preds[r][m] for r in subset)]
        if not dom: return False, None
        cls = value_cls_fn(dom)
        tgt = [m for m in dom if stands[m] == M004]
        if not tgt: return False, None
        first = [m for m in dom if cls[m] == 0]
        return all(stands[m] == M004 for m in first), rank_report(cls, tgt)
    rescuing = []
    for k in range(len(others) + 1):
        for sub in itertools.combinations(others, k):
            s = set(builtin) | set(sub)
            if fa(s)[0] and not any(set(r) <= s for r in rescuing): rescuing.append(tuple(sorted(s, key=RESTR.index)))
    alone_builtin = fa(set(builtin))[0]
    outcome = "first and alone with its built-ins only" if alone_builtin else ("rescued" if rescuing else "unrescued")
    rep = fa(set(builtin))[1] if fa(set(builtin))[1] else fa(set())[1]
    return dict(name=name, applicable=applicable, builtin=builtin, rescuing=[] if alone_builtin else rescuing, outcome=outcome,
                report=rep, size=len(members))

R = {}
SPEC = {}
# ===================================================================== M1, M2, M3, M5: C5 u K
SIGS = sorted(OBJ)
def val_m1(s):
    o = OBJ[s]; return min(m["tets"] for m in o["c5"]) if o["c5"] else min(k["tets"] for k in o["k"])
def val_m2(s):
    o = OBJ[s]; return float((o["c5"] or o["k"])[0]["volume"])
def val_m5(s):
    o = OBJ[s]; return min((x["presentation"]["gens"], x["presentation"]["rel_len"]) for x in o["c5"] + o["k"])
obj_preds = {"orientable": {s: is_or(s) for s in SIGS}, "knot": {s: is_knot(s) for s in SIGS}}
ident = {s: s for s in SIGS}
R["M1"] = evaluate("M1", SIGS, lambda dom: classes_exact({s: val_m1(s) for s in dom}), ident, obj_preds, [], False)
R["M2"] = evaluate("M2", SIGS, lambda dom: classes_num({s: val_m2(s) for s in dom}, 1e-9), ident, obj_preds, [], False)
one = [s for s in SIGS if all(x["cusps"] == 1 for x in OBJ[s]["c5"] + OBJ[s]["k"])]
cv = {s: (OBJ[s]["c5"] or OBJ[s]["k"])[0].get("cusp_volume") for s in one}
unranked_m3 = sorted(oname(s) for s in one if cv[s] is None)
one_r = [s for s in one if cv[s] is not None]
R["M3"] = evaluate("M3", one_r, lambda dom: classes_num({s: float(cv[s]) for s in dom}, 1e-8), ident,
                   {r: {s: obj_preds[r][s] for s in one_r} for r in obj_preds}, [], False)
R["M5"] = evaluate("M5", SIGS, lambda dom: classes_exact({s: val_m5(s) for s in dom}), ident, obj_preds, [], False)

# ===================================================================== M4, M8, D3: the knots
KH = [k for k in KN if k["hyperbolic"]]
KID = [k["name"] for k in KH]; KBY = {k["name"]: k for k in KH}
kstand = {k["name"]: k["signature"] for k in KH}
# the unrestricted domain of D3, M4, M8 is every knot to 12 crossings that is hyperbolic; "a knot complement" is built in.
# A94 section 4.3: it counts as applied; its predicate on these members is true, so it is carried as a built-in row.
kpreds = {"knot": {n: True for n in KID}, "orientable": {n: True for n in KID}}
def crossings(n): return 99 if CONTROL and n == "K4a1" else KBY[n]["crossings"]
def ev_builtin_knot(name, valfn):
    members = KID
    SPEC[name] = (KID, valfn, kstand, {"orientable": {n: True for n in KID}}, ["knot"])
    def fa(dom):
        cls = valfn(dom); tgt = [m for m in dom if kstand[m] == M004]
        first = [m for m in dom if cls[m] == 0]
        return all(kstand[m] == M004 for m in first), rank_report(cls, tgt)
    alone, rep = fa(members)
    return dict(name=name, applicable=["knot"], builtin=["knot"], rescuing=[] if alone else [], outcome=
                "first and alone with its built-ins only" if alone else "unrescued", report=rep, size=len(members))
R["M4"] = ev_builtin_knot("M4", lambda dom: classes_exact({n: crossings(n) for n in dom}))
R["M8"] = ev_builtin_knot("M8", lambda dom: classes_exact({n: 0 if n in ("K3a1", "K4a1") else 1 for n in dom}))
# D3: Mahler measures recomputed
def mahler(coeffs):
    p = flint.fmpz_poly(list(reversed(coeffs)))          # coefficients given from the top
    c, fac = p.factor()
    val = mp.mpf(abs(int(c))); exact1 = abs(int(c)) == 1
    for f, mult in fac:
        cf = [int(x) for x in f.coeffs()]
        if f.degree() == 0: continue
        cyc = abs(cf[0]) == 1 and abs(cf[-1]) == 1 and all(abs(r) <= 1 + mp.mpf(10) ** -40 for r in mp.polyroots(list(reversed(cf)), maxsteps=200, extraprec=200))
        if cyc and abs(cf[-1]) == 1: continue
        roots = mp.polyroots(list(reversed(cf)), maxsteps=300, extraprec=300)
        m_ = abs(cf[-1]) * mp.fprod(max(1, abs(r)) for r in roots)
        val *= m_ ** mult; exact1 = False
    return val, exact1
MV = {}; worst = mp.mpf(0); exact_disagree = 0
for n in KID:
    k = KBY[n]
    v, e1 = mahler(k["alexander"])
    MV[n] = (v, e1)
    fv = mp.mpf(k["mahler"]["value"])
    worst = max(worst, abs(v - fv) / fv)
    exact_disagree += (e1 != bool(k["mahler"]["exact_one"]))
ok["D3 values"] = worst < mp.mpf(10) ** -40 and exact_disagree == 0
apoly = {n: tuple(KBY[n]["alexander"]) for n in KID}
def d3cls(dom):
    vals = {n: MV[n][0] for n in dom}
    items = sorted(dom, key=lambda n: vals[n])
    cls = {}; c = 0; prev = None
    for n in items:
        if prev is not None:
            a, b = vals[prev], vals[n]
            same = apoly[prev] == apoly[n] or (MV[prev][1] and MV[n][1]) or (not MV[prev][1] and not MV[n][1] and abs(a - b) <= mp.mpf(10) ** -40 * max(abs(a), abs(b)))
            if not same: c += 1
        cls[n] = c; prev = n
    return cls
R["D3"] = ev_builtin_knot("D3", d3cls)

# ===================================================================== M6, M7: orientable C5 members
AR = [a for a in J["arith.json"]["members"] if a.get("quadratic") and a.get("integral")]
c5sig = {m["name"]: m["signature"] for m in C5}
c5or = {m["name"]: m["orientable"] for m in C5}
def ev_c5(name, members, valfn, builtin_or=True):
    stands = {n: c5sig[n] for n in members}
    preds = {"orientable": {n: True for n in members}, "knot": {n: c5sig[n] in CK for n in members}}
    SPEC[name] = (members, valfn, stands, preds, ["orientable"])
    # orientable is built in (A94 4.3): carried as applied; its predicate holds on the domain as built
    others = [r for r in ("knot",) if any(not preds[r][m] for m in members)]
    def fa(sub):
        dom = [m for m in members if all(preds[r][m] for r in sub)]
        cls = valfn(dom); tgt = [m for m in dom if stands[m] == M004]
        if not tgt: return False, None
        first = [m for m in dom if cls[m] == 0]
        return all(stands[m] == M004 for m in first), rank_report(cls, tgt)
    alone, rep = fa(())
    resc = [] if alone else [("orientable",) + s for k in range(1, len(others) + 1) for s in itertools.combinations(others, k) if fa(s)[0]]
    return dict(name=name, applicable=["orientable"] + others, builtin=["orientable"], rescuing=resc,
                outcome="first and alone with its built-ins only" if alone else ("rescued" if resc else "unrescued"), report=rep,
                size=len(members))
dk = {a["name"]: abs(a["dK"]) for a in AR}
R["M6"] = ev_c5("M6", [a["name"] for a in AR], lambda dom: classes_exact({n: dk[n] for n in dom}))
FL = J["fill.json"]["members"]
exc = {f["name"]: sum(1 for s in f["slopes"] if not s[1]) for f in FL}
ok["M7 recount"] = all(exc[f["name"]] == f["exceptional"] for f in FL) and len(FL) == sum(1 for m in C5 if m["orientable"] and m["cusps"] == 1)
R["M7"] = ev_c5("M7", [f["name"] for f in FL], lambda dom: classes_exact({n: exc[n] for n in dom}))

# ===================================================================== D4 and D5: punctured-torus bundles
Rm = ((1, 1), (0, 1)); Lm = ((1, 0), (1, 1)); Jm = ((0, 1), (1, 0))
def mul(a, b): return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def monodromy(name):
    o, s, w = name[1], name[2], name[3:]
    A = ((1, 0), (0, 1))
    for ch in w: A = mul(A, Rm if ch == "R" else Lm)
    if o == "n": A = mul(A, Jm)
    if s == "-": A = tuple(tuple(-x for x in r) for r in A)
    return A
BU = [b for b in J["bundles.json"]["bundles"] if b["hyperbolic"]]
d4ok = True
for b in BU:
    A = monodromy(b["name"]); t = A[0][0] + A[1][1]; d = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    d4ok &= (t, d) == (b["trace"], b["det"]) and b["orient_ok"] and b["h1_ok"]
ok["K2 bundles"] = d4ok
def lam_key(t, d): return (abs(t), d)
def lam(t, d): return (abs(t) + math.sqrt(t * t - 4 * d)) / 2
# classes by signature; the sign: some monodromy of the class has positive trace (the card's reading)
BC = {}
for b in BU: BC.setdefault(b["signature"], []).append(b)
d4m = []; d4val = {}; d4stand = {}; d4pred = {"orientable": {}, "knot": {}, "the sign": {}}
for s, bs in BC.items():
    keys = {lam_key(b["trace"], b["det"]) for b in bs}
    assert len(keys) == 1
    (t, d), = keys
    m = "bundle:" + s; d4m.append(m); d4val[m] = (lam(t, d), (t, d)); d4stand[m] = s
    d4pred["orientable"][m] = bs[0]["orientable"]; d4pred["knot"][m] = s == M004
    d4pred["the sign"][m] = any(b["trace"] > 0 for b in bs)
# the other surfaces (A94 section 3 D4, part two): literature minima
g2 = max(r.real for r in mp.polyroots([1, -1, -1, -1, 1]) if abs(r.imag) < 1e-30)
for m, v, key in (("genus two (Cho-Ham)", float(g2), ("g2",)), ("four-punctured sphere", lam(3, 1), ("s04",))):
    d4m.append(m); d4val[m] = (v, key); d4stand[m] = None
    d4pred["orientable"][m] = True; d4pred["knot"][m] = False; d4pred["the sign"][m] = True
def d4key(m):
    k = d4val[m][1]
    return (3, 1) if k == ("s04",) else k                 # the sphere's minimum is phi^2 exactly, (|tr|, det) = (3, 1)
def d4cls(dom):
    keys = sorted({d4key(m) for m in dom}, key=lambda k: min(d4val[m][0] for m in dom if d4key(m) == k))
    rk = {k: i for i, k in enumerate(keys)}
    return {m: rk[d4key(m)] for m in dom}
R["D4"] = evaluate("D4", d4m, d4cls, d4stand, d4pred, [], True)
# least lambda among words of length 8 (completeness, A94)
len8 = min(lam(b["trace"], b["det"]) for b in BU if len(b["name"]) - 3 == 8)
ok["D4 completeness"] = len8 > lam(3, 1)

# D5: GL(2, Z) classes by the continued fraction of the attracting fixed point
def floor_q(P, Dd, Q):
    """floor((P + sqrt(Dd)) / Q) exactly, Dd > 0 not a square"""
    s_ = math.isqrt(Dd)
    if Q > 0: return (P + s_) // Q
    return -((P + s_) // (-Q) + 1)
def cf_period(a, b, c, d):
    t = a + d; Dd = t * t - 4
    P, Q = a - d, 2 * c                                     # fixed point (P + sqrt(Dd)) / Q
    seen = {}; terms = []
    while (P, Q) not in seen:
        seen[(P, Q)] = len(terms)
        q = floor_q(P, Dd, Q)
        terms.append(q)
        P = q * Q - P; Q = (Dd - P * P) // Q
    return terms[seen[(P, Q)]:]
def cyc_key(sg, word):
    sw = word.translate(str.maketrans("RL", "LR"))
    return (sg, min(x[i:] + x[:i] for x in (word, sw, word[::-1], sw[::-1]) for i in range(len(x))))
_CC = {}
def canon_class(A):
    if A not in _CC: _CC[A] = _canon_class(A)
    return _CC[A]
def _canon_class(A):
    """GL(2, Z) class (up to the inverse) of a hyperbolic A of det 1: (sign, least cyclic word)"""
    (a, b), (c, d) = A; t = a + d
    sg = 1 if t > 0 else -1
    if sg < 0: a, b, c, d = -a, -b, -c, -d; t = -t
    per = cf_period(a, b, c, d)
    if len(per) % 2: per = per + per
    w = "".join(("R" if i % 2 == 0 else "L") * n for i, n in enumerate(per))
    W = ((1, 0), (0, 1))
    for ch in w: W = mul(W, Rm if ch == "R" else Lm)
    tw = W[0][0] + W[1][1]; Wk = W; k = 1
    while Wk[0][0] + Wk[1][1] < t: Wk = mul(Wk, W); k += 1
    assert Wk[0][0] + Wk[1][1] == t
    return cyc_key(sg, w * k)
SM = ((0, -1), (1, 0)); Si = ((0, 1), (-1, 0)); TM = ((1, 1), (0, 1)); Ti = ((1, -1), (0, 1))
GEN = {"S": SM, "s": Si, "T": TM, "t": Ti}; INV = {"S": "s", "s": "S", "T": "t", "t": "T"}
least = {}
stack = [("", ((1, 0), (0, 1)))]
while stack:
    w, A = stack.pop()
    if w:
        t = A[0][0] + A[1][1]
        if abs(t) > 2:
            key = canon_class(A)
            if key not in least or len(w) < least[key]: least[key] = len(w)
    if len(w) < 12:
        for g in "SsTt":
            if w and INV[g] == w[-1]: continue
            stack.append((w + g, mul(A, GEN[g])))
d5m = []; d5val = {}; d5stand = {}; d5pred = {"orientable": {}, "knot": {}, "the sign": {}}
domkeys = set()
for s, bs in BC.items():
    if not bs[0]["orientable"]: continue
    keys = {canon_class(monodromy(b["name"])) for b in bs}
    v = min(least.get(k, 13) for k in keys)
    m = "bundle:" + s; d5m.append(m); d5val[m] = v; d5stand[m] = s; domkeys |= keys
    d5pred["orientable"][m] = True; d5pred["knot"][m] = s == M004; d5pred["the sign"][m] = any(b["trace"] > 0 for b in bs)
# recover every orientable name's class (A94's check) against bundles.json's canon
ok["K2 classes"] = all(canon_class(monodromy(b["name"])) == cyc_key(b["canon"][0], b["canon"][1]) for b in BU if b["orientable"])
ok["D5 words"] = all(least.get(cyc_key(w[0], w[1]), 13) == w[2] for w in J["words.json"]["classes"])
m4v = d5val["bundle:" + M004]
outside = sorted((k_, v) for k_, v in least.items() if k_ not in domkeys and v <= m4v)
ok["D5 completeness"] = not outside
# "orientable" is built into D5: its unrestricted domain is D4's classes, the non-orientable ones removed
d5m_all = d5m + ["bundle:" + s for s, bs in BC.items() if not bs[0]["orientable"]]
for s, bs in BC.items():
    if bs[0]["orientable"]: continue
    m = "bundle:" + s; d5val[m] = 13; d5stand[m] = s
    d5pred["orientable"][m] = False; d5pred["knot"][m] = False; d5pred["the sign"][m] = any(b["trace"] > 0 for b in bs)
def d5cls_all(dom): return classes_exact({m: d5val[m] for m in dom})
R["D5"] = evaluate("D5", d5m_all, d5cls_all, d5stand, d5pred, ["orientable"], True)

# ===================================================================== D1 and D2: substitutions and matrices
def subst_classes():
    out = {}
    for n in (2, 3):
        letters = "abc"[:n]
        byl = {0: [""]}
        for L in range(1, 7 - n + 1): byl[L] = [w + ch for w in byl[L - 1] for ch in letters]
        def tuples(i, budget):
            if i == n: yield (); return
            for L in range(1, budget - (n - i - 1) + 1):
                for w in byl[L]:
                    for rest in tuples(i + 1, budget - L): yield (w,) + rest
        for imgs in tuples(0, 6):
            M = [[imgs[j].count(letters[i]) for j in range(n)] for i in range(n)]
            P = [row[:] for row in M]; prim = False
            for _ in range(2 * n * n):
                if all(x > 0 for r in P for x in r): prim = True; break
                P = [[sum(P[i][k] * M[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
            if not prim: continue
            keys = []
            for perm in itertools.permutations(range(n)):
                tr = {letters[i]: letters[perm[i]] for i in range(n)}
                im2 = [None] * n
                for i in range(n): im2[perm[i]] = "".join(tr[ch] for ch in imgs[i])
                for rev in (False, True):
                    keys.append(tuple(x[::-1] if rev else x for x in im2))
            out.setdefault(min(keys), imgs)
    return out
SC = subst_classes()
D1F = J["subst.json"]["d1"]
def ckey(imgs):
    n = len(imgs); letters = "abc"[:n]; keys = []
    for perm in itertools.permutations(range(n)):
        tr = {letters[i]: letters[perm[i]] for i in range(n)}
        im2 = [None] * n
        for i in range(n): im2[perm[i]] = "".join(tr[ch] for ch in imgs[i])
        for rev in (False, True): keys.append(tuple(x[::-1] if rev else x for x in im2))
    return min(keys)
fk = {ckey(tuple(x["images"])): x for x in D1F}
ok["D1 list"] = set(fk) == set(SC) and len(SC) == len(D1F)
def det(M):
    if len(M) == 2: return M[0][0] * M[1][1] - M[0][1] * M[1][0]
    return int(flint.fmpz_mat(M).det())
d1m = sorted(fk); d1val = {}; d1stand = {}; d1pred = {r: {} for r in ("orientable", "knot", "unimodular", "two letters")}
for kk in d1m:
    x = fk[kk]; n = len(kk)
    M = [[kk[j].count("abc"[i]) for j in range(n)] for i in range(n)]
    dt = det(M)
    assert dt == x["det"]
    d1val[kk] = sum(map(len, kk))
    obj = x.get("object")
    d1stand[kk] = obj["signature"] if obj else None
    d1pred["orientable"][kk] = bool(obj and obj["orientable"]); d1pred["knot"][kk] = bool(obj and obj["signature"] == M004)
    d1pred["unimodular"][kk] = abs(dt) == 1; d1pred["two letters"][kk] = n == 2
R["D1"] = evaluate("D1", d1m, lambda dom: classes_exact({m: d1val[m] for m in dom}), d1stand, d1pred, [], True)
ok["D1 bound"] = 6 > min(d1val[m] for m in d1m if d1stand[m] == M004)
# D2
PHI2p1 = (3 + math.sqrt(5)) / 2 + 1
def pf(M):
    p = flint.fmpz_mat(M).charpoly(); c, fac = p.factor()
    best = None
    for f, _ in fac:
        cf = [int(x) for x in f.coeffs()]
        if f.degree() == 0: continue
        rts = mp.polyroots(list(reversed(cf)), maxsteps=300, extraprec=300)
        r = max((abs(z) for z in rts))
        if best is None or r > best[0] + mp.mpf(10) ** -45: best = (r, tuple(cf))
    return best
def mat_classes():
    out = {}
    for M in itertools.product(range(0, 14), repeat=4):
        A = [[M[0], M[1]], [M[2], M[3]]]
        if A[0][0] > 3 or A[1][1] > 3 or A[0][1] * A[1][0] > 13: continue
        P = A; prim = False
        for _ in range(8):
            if all(x > 0 for r in P for x in r): prim = True; break
            P = [[sum(P[i][k] * A[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
        if not prim: continue
        t = A[0][0] + A[1][1]; d_ = A[0][0] * A[1][1] - A[0][1] * A[1][0]
        if (t + math.sqrt(t * t - 4 * d_)) / 2 >= PHI2p1 - 1e-12: continue
        key = min(tuple(map(tuple, A)), ((A[1][1], A[1][0]), (A[0][1], A[0][0])))
        out[key] = A
    for M in itertools.product(range(0, 3), repeat=9):
        A = [list(M[0:3]), list(M[3:6]), list(M[6:9])]
        P = A; prim = False
        for _ in range(10):
            if all(x > 0 for r in P for x in r): prim = True; break
            P = [[sum(P[i][k] * A[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
        if not prim: continue
        key = min(tuple(tuple(A[p[i]][p[j]] for j in range(3)) for i in range(3)) for p in itertools.permutations(range(3)))
        out[key] = A
    return out
MC = mat_classes()
D2F = J["subst.json"]["d2"]
def mkey(M):
    n = len(M)
    return min(tuple(tuple(M[p[i]][p[j]] for j in range(n)) for i in range(n)) for p in itertools.permutations(range(n)))
f2 = {mkey(x["matrix"]): x for x in D2F}
ok["D2 list"] = set(f2) == set(MC) and len(MC) == len(D2F)
d2m = sorted(f2); d2val = {}; d2stand = {}; d2pred = {r: {} for r in ("orientable", "knot", "unimodular", "two letters")}
pfmis = 0
for kk in d2m:
    x = f2[kk]; M = [list(r) for r in kk]
    r, mpoly = pf(M)
    d2val[kk] = (r, mpoly)
    pfmis += abs(r - mp.mpf(x["pf"])) > mp.mpf(10) ** -45 or list(mpoly) != list(reversed(x["pf_poly"])) and list(mpoly) != x["pf_poly"]
    obj = x.get("object"); d2stand[kk] = obj["signature"] if obj else None
    d2pred["orientable"][kk] = bool(obj and obj["orientable"]); d2pred["knot"][kk] = bool(obj and obj["signature"] == M004)
    d2pred["unimodular"][kk] = abs(det(M)) == 1; d2pred["two letters"][kk] = len(M) == 2
ok["D2 values"] = pfmis == 0
def d2cls(dom):
    vals = {m: d2val[m] for m in dom}
    keys = sorted({v[1] for v in vals.values()}, key=lambda p: min(vals[m][0] for m in dom if vals[m][1] == p))
    rk = {p: i for i, p in enumerate(keys)}
    return {m: rk[vals[m][1]] for m in dom}
R["D2"] = evaluate("D2", d2m, d2cls, d2stand, d2pred, [], True)

# ===================================================================== S03 (Q0169)
import sympy
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
def snf_free(M):
    if not M or not M[0]: return True
    D = smith_normal_form(sympy.Matrix(M), domain=ZZ)
    return all(abs(D[i, i]) in (0, 1) for i in range(min(D.shape)))
def pres_free(m):
    pr = m["presentation"]; gens = pr["generators"]
    M = [[r.count(g) - r.count(g.upper()) for g in gens] for r in pr["relators"]]
    if CONTROL and m["name"] == "m003": return True
    return snf_free(M) if M else True
C5BY = {m["name"]: m for m in C5}
def obj_s03(sig):
    o = OBJ.get(sig)
    if o is None: return None
    return all(pres_free(m) for m in o["c5"]) if o["c5"] else True
def bundle_free(b):
    A = monodromy(b["name"]); return snf_free([[A[0][0] - 1, A[0][1]], [A[1][0], A[1][1] - 1]])
bfree = {b["name"]: bundle_free(b) for b in BU}
k1a = all(bfree[b["name"]] == all(v == 0 for v in b["h1"]) for b in BU)
both = [b for b in BU if b["signature"] in OBJ and OBJ[b["signature"]]["c5"]]
k1b = all(bfree[b["name"]] == obj_s03(b["signature"]) for b in both)
ok["K1"] = k1a and k1b
csig = {s: bfree[bs[0]["name"]] for s, bs in BC.items()}
assert all(len({bfree[b["name"]] for b in bs}) == 1 for bs in BC.values())
sel = sorted(s for s, v in csig.items() if v)
m000 = C5BY["m000"]["signature"]
ok["K2"] = sel == sorted([M004, m000])
def s03_of(o, m):
    st = SPEC[o][2].get(m) if isinstance(SPEC[o][2], dict) else None
    if o in ("D3", "M4", "M8"): return True
    if o in ("M6", "M7"): return pres_free(C5BY[m])
    if o in ("D4", "D5"):
        return csig.get(m[len("bundle:"):]) if m.startswith("bundle:") else None
    if o in ("D1", "D2"):
        sig = st
        if sig is None: return False
        return csig[sig] if sig in csig else obj_s03(sig)
    return obj_s03(m)
def alone_with(o, keep_unknown):
    members, valfn, stands, preds, builtin = SPEC[o]
    use = set(builtin) | ({"orientable"} if "orientable" in preds else set())
    dom = []
    for m in members:
        if not all(preds[r][m] for r in use if r in preds): continue
        v = s03_of(o, m)
        if v is None and not keep_unknown: continue
        if v is False: continue
        dom.append(m)
    cls = valfn(dom); tgt = [m for m in dom if stands[m] == M004]
    if not tgt: return False, []
    first = sorted({str(stands[m]) for m in dom if cls[m] == 0})
    return all(stands[m] == M004 for m in dom if cls[m] == 0), first
def orientable_alone(o):
    members, valfn, stands, preds, builtin = SPEC[o]
    dom = [m for m in members if preds["orientable"][m]]
    cls = valfn(dom)
    return all(stands[m] == M004 for m in dom if cls[m] == 0)
ORDER = ["D1", "D2", "D3", "D4", "D5", "M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8"]
res = {}
for o in ORDER:
    drop, f1 = alone_with(o, False); keep, f2 = alone_with(o, True)
    res[o] = "yes" if drop and keep else ("no" if not drop and not keep else "undecided")
    print("%s: with 'orientable' and S03: dropping unknowns %s, keeping them %s -> %s; first step (dropping): %s"
          % (o, drop, keep, res[o], [oname(x) if x in OBJ else x for x in f1][:6]))
m6_first = alone_with("M6", False)[1]
ties6 = sorted(n for n in SPEC["M6"][0] if pres_free(C5BY[n]) and dk[n] == dk["m004"] and n != "m004")
print("M6: the members tying m004 at |d_K| = 3 with torsion-free H_1: %s, with %s cusps" % (ties6, [C5BY[n]["cusps"] for n in ties6]))
yes = [o for o in ORDER if res[o] == "yes"]
ok["outcomes"] = (yes == ["D1", "D2", "D5", "M1", "M2", "M3", "M4", "M5", "M8"] and res["M6"] == "no" and res["D4"] == "undecided"
                  and res["D3"] == "no" and res["M7"] == "no")
ok["D1, D2 by orientable alone"] = orientable_alone("D1") and orientable_alone("D2")
ok["M6 ties"] = ties6 == ["m202", "m203"] and all(C5BY[n]["cusps"] == 2 for n in ties6)
ok["checks"] = all(ok[k] for k in ("inputs", "K1 torus knots", "K2 bundles", "K2 classes", "D3 values", "M7 recount", "D4 completeness",
                                    "D5 completeness", "D5 words", "D1 list", "D1 bound", "D2 list", "D2 values"))
print("DECISIVE: the census's inputs and Q0168's checks hold: %s; K1, my H_1 from presentations, my coker(A - I) and the frozen bundles' h1 agree: %s;"
      " K2, S03 on the hyperbolic bundles selects exactly m004's and m000's classes: %s" % (ok["checks"], ok["K1"], ok["K2"]))
print("DECISIVE: with 'orientable' and S03, m004 is first and alone on %s (M4 and M8 moot: every member a knot complement); not on M6, D3, M7;"
      " D4 %s: %s" % ([o for o in yes if o not in ("M4", "M8")], res["D4"], ok["outcomes"]))
print("DECISIVE: on D1 and D2 'orientable' alone does it: %s; on M6 m202 and m203 (two cusps, torsion-free H_1, |d_K| = 3) tie m004: %s"
      % (ok["D1, D2 by orientable alone"], ok["M6 ties"]))
print("NOT CHECKED: the post hoc reading of D4 (the four-punctured sphere's mapping torus as m203, by SnapPy) and the amphicheirality reading")
good = all(ok[k] for k in ("checks", "K1", "K2", "outcomes", "D1, D2 by orientable alone", "M6 ties")) and not CONTROL
print("RESULT: %s" % ("ACCEPT: S03's census reproduces" if good else "it does not reproduce: %s"
                      % [k for k in ("checks", "K1", "K2", "outcomes", "D1, D2 by orientable alone", "M6 ties") if not ok[k]]))
sys.exit(0 if good else 1)
