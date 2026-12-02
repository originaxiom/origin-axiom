#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0169: an own recomputation, sharing nothing with the producer's code, built on this
seat's q0168_own.py (its loading of main's frozen row-1 files and its recomputed values kept). S03, torsion-free H_1, is
computed here by abelianising each member's presentation (Smith normal form) for C5 members and knots, and from
|det(A - I)| = 1 for torus bundles outside C5; the checks K1 and K2; then, on each ordering under its own built-ins, with
"orientable" and S03 and no knot restriction beyond the built-ins, whether m004 is first and alone (D4 with its two
literature surfaces kept and dropped, the card's pre-registered rule).
    python3 relays/claims/banking/q0169_own.py             the decisive run
    python3 relays/claims/banking/q0169_own.py --control   the failing control: m003's H_1 read as torsion-free
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import hashlib, itertools, json, pathlib, re, sys
import mpmath as mp
import sympy as sp

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True
mp.mp.dps = 60


def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False


SHA = {"arith": "103d24b0f08802e218b205f6a22aab58ea76e9c0f61a6f1e4553c2faded8d9b0",
       "bundles": "a46b52abb23b1e9ee20b54148dfaf12af23f1aad6e9632af670a1c705a8fa065",
       "c5": "450313cfb19f2163979ba41ef21285cc295209047c30ea74e941ae7823e60df2",
       "fill": "115b0d48b8cd045cd1d49eef5a70a7e1c102d805a527a05d34ad49560b433708",
       "knots_0": "07e1c6bf08a4fdc2e493a509a3fc5992e65309b1cadc436696f742a0b89dcaec",
       "knots_1": "41adb7b3dc21dcd9230786e247cd703bf5cd73c340d1191fc9778f715425907d",
       "knots_2": "66c1239212403029fbebef790fd5d946e4d1be8007f2d27e90eeac5cf8c6d442",
       "knots_3": "b7b95adb95a0b8d36a930fe074e0f9e016b51744adf5a20d9ce1fc571ac7a837",
       "subst": "bd3adbe679321ef5bcc47e016a05220400c68c90895f6bbcdc8967fe7731a8ad",
       "words": "0d5af95d682b9cb9e8dd167c69ad2f084c2c80e28d9533c224d25ef0e906ca17"}


ROOT = pathlib.Path(__file__).resolve().parents[3]                # the frozen files, at main's ccccefbf4, in this tree
D = {}
sha_ok = True
for f, h in SHA.items():
    b = (ROOT / "data" / "census" / "row1" / ("%s.json" % f)).read_bytes()
    sha_ok &= hashlib.sha256(b).hexdigest() == h
    D[f] = json.loads(b)
show("the ten frozen files read (A94's twelve less the closed census, which is information only) match their SHA-256", sha_ok, sha_ok)

C5 = [m for m in D["c5"]["members"]]
CK = {k["signature"] for k in D["c5"]["census_knots"]}
KN = [k for f in ("knots_0", "knots_1", "knots_2", "knots_3") for k in D[f]["knots"]]
M004 = next(m["signature"] for m in C5 if m["name"] == "m004")
KSIG = CK | {k["signature"] for k in KN if k.get("signature")}


def is_knot(sig):
    return sig is not None and sig in KSIG


# ---------------- recomputed values ----------------
x = sp.Symbol("x")


def mahler(coeffs):
    P = sp.Poly(list(reversed(coeffs)) if False else coeffs, x)
    val = mp.mpf(1); exact_one = True
    lc = abs(P.LC())
    val *= lc
    for fac, mult in sp.factor_list(P.as_expr())[1]:
        F = sp.Poly(fac, x)
        if F.degree() == 0:
            continue
        if F.is_cyclotomic:
            continue
        exact_one = False
        roots = mp.polyroots([int(c) for c in F.all_coeffs()], maxsteps=400, extraprec=400)
        m = abs(int(F.LC()))
        for r in roots:
            m *= max(1, abs(r))
        val *= m ** mult
    return (mp.mpf(1) if exact_one and lc == 1 else val), exact_one


def torus_alex(p, q):
    t = sp.Symbol("t")
    e = sp.cancel((t ** (p * q) - 1) * (t - 1) / ((t ** p - 1) * (t ** q - 1)))
    return [int(c) for c in sp.Poly(e, t).all_coeffs()]


def norm_poly(c):
    c = list(c)
    while c and c[0] == 0:
        c.pop(0)
    while c and c[-1] == 0:
        c.pop()
    if c and c[0] < 0:
        c = [-v for v in c]
    return c


# D3 / M4 / M8 domain: hyperbolic knots with a valid polynomial
nonhyp = sorted([k["name"] for k in KN if not k["hyperbolic"]], key=lambda n: (int(re.match(r"K(\d+)", n).group(1)), n))
want_torus = [(3, 2, 3), (5, 2, 5), (7, 2, 7), (8, 3, 4), (9, 2, 9), (10, 3, 5), (11, 2, 11)]
tor_ok = len(nonhyp) == 7
for nm, (cr, p, q) in zip(nonhyp, want_torus):
    k = next(k for k in KN if k["name"] == nm)
    tor_ok &= int(re.match(r"K(\d+)", nm).group(1)) == cr and (nm[len(str(cr)) + 1] == ("n" if cr in (8, 10) else "a"))
    tor_ok &= norm_poly(k["alexander"]) == norm_poly(torus_alex(p, q))
show("D3's torus-knot check: the seven non-hyperbolic knots and their torus polynomials", (nonhyp, tor_ok), tor_ok)
KH = []
bad_poly = []
for k in KN:
    if not k["hyperbolic"]:
        continue
    a = norm_poly(k["alexander"]) if k["alexander"] else None
    if k["alexander_failure"] or not a or a != list(reversed(a)) or abs(sum(a)) != 1:
        bad_poly.append(k["name"]); continue
    KH.append(k)
mvals = {}
for k in KH:
    mvals[k["name"]] = mahler(norm_poly(k["alexander"]))

# D1: total image length, recomputed from the images
d1 = D["subst"]["d1"]
for r in d1:
    r["_len"] = sum(len(w) for w in r["images"])
# D2: the Perron-Frobenius root from the matrix
d2 = D["subst"]["d2"]
for r in d2:
    M = sp.Matrix(r["matrix"])
    cp = M.charpoly(x)
    roots = mp.polyroots([int(c) for c in cp.all_coeffs()], maxsteps=400, extraprec=400)
    r["_pf"] = max(mp.re(z) for z in roots if abs(mp.im(z)) < mp.mpf(10) ** -30)
    r["_det"] = int(M.det())
# D4: the dilatation from the name, A = s W (o) or s W J (n)
R2 = sp.Matrix([[1, 1], [0, 1]]); L2 = sp.Matrix([[1, 0], [1, 1]]); J2 = sp.Matrix([[0, 1], [1, 0]])
bund = [b for b in D["bundles"]["bundles"]]
name_ok = True
for b in bund:
    m = re.fullmatch(r"b([on])([+-])([RL]+)", b["name"])
    A = sp.eye(2)
    for ch in m.group(3):
        A = A * (R2 if ch == "R" else L2)
    if m.group(1) == "n":
        A = A * J2
    A = A * (1 if m.group(2) == "+" else -1)
    t, dt = int(A.trace()), int(A.det())
    b["_lam"] = (abs(t) + mp.sqrt(mp.mpf(t * t - 4 * dt))) / 2 if t * t - 4 * dt > 0 else mp.mpf(1)
    b["_sign"] = 1 if m.group(2) == "+" else -1
    b["_ori"] = m.group(1) == "o"
    name_ok &= (b["_ori"] == b["orientable"]) and t == b["trace"] and dt == b["det"]
show("D4: every bundle name's matrix agrees with the file's trace, determinant and orientability", name_ok, name_ok)
# M7: exceptional slopes recounted
fill = D["fill"]["members"]
for f in fill:
    f["_exc"] = sum(1 for s in f["slopes"] if s[1] is False)
show("M7: the recount of exceptional slopes agrees with the file on every member", all(f["_exc"] == f["exceptional"] for f in fill),
     all(f["_exc"] == f["exceptional"] for f in fill))


# ---------------- the ranking machinery ----------------
def classes(vals, tol):
    """vals: list of (value, idx); returns a dense class index per idx (A94 section 2.4's chains)"""
    srt = sorted(vals, key=lambda v: v[0])
    cls = {}; c = 0
    for i, (v, idx) in enumerate(srt):
        if i:
            a = srt[i - 1][0]
            same = (v == a) if tol == 0 else abs(v - a) <= tol * max(abs(v), abs(a))
            if not same:
                c += 1
        cls[idx] = c
    return cls


def evaluate(members, tol, preds, restr):
    """members: dicts with 'v', 'sig' (the object it stands for, or None), and predicate values; restr: the set in force"""
    dom = [m for m in members if all(m["p"].get(r, True) for r in restr)]
    if not dom:
        return False, None, 0
    cls = classes([(m["v"], i) for i, m in enumerate(dom)], tol)
    first = [dom[i] for i in cls if cls[i] == 0]
    mine = [i for i, m in enumerate(dom) if m["sig"] == M004]
    if not mine:
        return False, None, len(dom)
    rank = 1 + min(cls[i] for i in mine)
    tie = sum(1 for i in cls if cls[i] == rank - 1)
    return all(m["sig"] == M004 for m in first), (rank, tie), len(dom)


ALLR = ["orientable", "knot", "unimodular", "two letters", "the sign"]


def run_ordering(name, members, tol, builtin, defined):
    # A94 section 4.3: a built-in restriction applies (its unrestricted domain holds members it removes)
    applicable = [r for r in defined if r in builtin or any(not m["p"].get(r, True) for m in members)]
    free = [r for r in applicable if r not in builtin]
    rescuing = []
    for k in range(len(free) + 1):
        for sub in itertools.combinations(free, k):
            S = set(builtin) | set(sub)
            fa, _, _ = evaluate(members, tol, None, S)
            if fa and not any(set(r) <= S for r in rescuing):
                rescuing.append(tuple(sorted(S)))
    fa0, rt0, n0 = evaluate(members, tol, None, set(builtin))
    outcome = "built-ins only" if fa0 else ("rescued" if rescuing else "unrescued")
    return dict(name=name, applicable=applicable, builtin=builtin, rescuing=rescuing, outcome=outcome, rank=rt0, n=n0)


def obj_p(ori, sig):
    return {"orientable": bool(ori), "knot": is_knot(sig)}


def desc_p(obj, det=None, letters=None):
    p = {"orientable": bool(obj and obj["orientable"]), "knot": bool(obj and is_knot(obj["signature"]))}
    if det is not None:
        p["unimodular"] = abs(det) == 1
    if letters is not None:
        p["two letters"] = letters == 2
    return p


ORD = {}
# D1
ORD["D1"] = run_ordering("D1", [dict(v=r["_len"], sig=(r.get("object") or {}).get("signature"),
                                     p=desc_p(r.get("object"), det=r["det"], letters=r["letters"])) for r in d1], 0, [],
                         ["orientable", "knot", "unimodular", "two letters"])
# D2
ORD["D2"] = run_ordering("D2", [dict(v=r["_pf"], sig=(r["object"] or {}).get("signature"),
                                     p=desc_p(r["object"], det=r["_det"], letters=r["size"])) for r in d2], mp.mpf(10) ** -40, [],
                         ["orientable", "knot", "unimodular", "two letters"])
# D3
ORD["D3"] = run_ordering("D3", [dict(v=mvals[k["name"]][0], sig=k["signature"], p={"orientable": True, "knot": True}) for k in KH],
                         mp.mpf(10) ** -40, ["knot"], ["orientable", "knot"])
# D4: classes by signature, hyperbolic; plus the two other surfaces (never knots, orientable, kept by the sign)
byc = {}
for b in bund:
    if b["hyperbolic"]:
        byc.setdefault(b["signature"], []).append(b)
lam_ok = all(abs(max(c["_lam"] for c in v) - min(c["_lam"] for c in v)) < mp.mpf(10) ** -40 for v in byc.values())
d4m = [dict(v=v[0]["_lam"], sig=s, p={"orientable": v[0]["_ori"], "knot": is_knot(s) and s == M004 or (is_knot(s) and s == M004),
                                      "the sign": v[0]["_sign"] > 0}) for s, v in byc.items()]
g2 = max(mp.re(z) for z in mp.polyroots([1, -1, -1, -1, 1]) if abs(mp.im(z)) < 1e-30)
phi2 = (3 + mp.sqrt(5)) / 2
d4m += [dict(v=g2, sig="genus two", p={"orientable": True, "knot": False, "the sign": True}),
        dict(v=phi2, sig="four-punctured sphere", p={"orientable": True, "knot": False, "the sign": True})]
ORD["D4"] = run_ordering("D4", d4m, mp.mpf(10) ** -40, [], ["orientable", "knot", "the sign"])
# D5: D4's once-punctured torus classes; the least S, T word length from the frozen words, else 13
wl = {(c[0], c[1]): c[2] for c in D["words"]["classes"]}
d5m = []
for s, v in byc.items():
    cn = next((c["canon"] for c in v if c.get("canon")), None)
    val = wl.get((cn[0], cn[1]), 13) if cn else 13
    d5m.append(dict(v=val, sig=s, p={"orientable": v[0]["_ori"], "knot": s == M004, "the sign": v[0]["_sign"] > 0}))
ORD["D5"] = run_ordering("D5", d5m, 0, ["orientable"], ["orientable", "knot", "the sign"])
# the object side: C5 and K merged by signature
objs = {}
for m in C5:
    if m["hyperbolic"]:
        objs.setdefault(m["signature"], dict(sig=m["signature"], ori=m["orientable"], c5=m, kn=None))
for k in KN:
    if k["hyperbolic"] and k.get("signature"):
        o = objs.setdefault(k["signature"], dict(sig=k["signature"], ori=k["orientable"], c5=None, kn=k))
        if o["kn"] is None:
            o["kn"] = k
OB = list(objs.values())
ORD["M1"] = run_ordering("M1", [dict(v=(o["c5"] or o["kn"])["tets"], sig=o["sig"], p=obj_p(o["ori"], o["sig"])) for o in OB], 0, [],
                         ["orientable", "knot"])
ORD["M2"] = run_ordering("M2", [dict(v=float((o["c5"] or o["kn"])["volume"]), sig=o["sig"], p=obj_p(o["ori"], o["sig"])) for o in OB],
                         1e-9, [], ["orientable", "knot"])
m3 = []
for o in OB:
    src = o["c5"] or o["kn"]
    if int(src["cusps"]) == 1 and src.get("cusp_volume") not in (None, "None"):
        m3.append(dict(v=float(src["cusp_volume"]), sig=o["sig"], p=obj_p(o["ori"], o["sig"])))
ORD["M3"] = run_ordering("M3", m3, 1e-8, [], ["orientable", "knot"])
ORD["M4"] = run_ordering("M4", [dict(v=k["crossings"], sig=k["signature"], p={"orientable": True, "knot": True}) for k in KH], 0,
                         ["knot"], ["orientable", "knot"])
m5 = []
for o in OB:
    pres = [s["presentation"] for s in (o["c5"], o["kn"]) if s]
    m5.append(dict(v=min((p_["gens"], p_["rel_len"]) for p_ in pres), sig=o["sig"], p=obj_p(o["ori"], o["sig"])))
ORD["M5"] = run_ordering("M5", m5, 0, [], ["orientable", "knot"])
c5sig = {m["name"]: m["signature"] for m in C5}
c5ori = {m["name"]: m["orientable"] for m in C5}
# M6: the frozen file holds the orientable arithmetic members of C5; orientable is built in
m6 = [dict(v=abs(a["dK"]), sig=c5sig[a["name"]], p=obj_p(c5ori[a["name"]], c5sig[a["name"]]))
      for a in D["arith"]["members"] if a["quadratic"] and a["integral"]]
ORD["M6"] = run_ordering("M6", m6, 0, ["orientable"], ["orientable", "knot"])
m7 = [dict(v=(-f["_exc"] if CONTROL else f["_exc"]), sig=c5sig[f["name"]], p=obj_p(c5ori[f["name"]], c5sig[f["name"]])) for f in fill]
ORD["M7"] = run_ordering("M7", m7, 0, ["orientable"], ["orientable", "knot"])
ORD["M8"] = run_ordering("M8", [dict(v=0 if k["name"] in ("K3a1", "K4a1") else 1, sig=k["signature"],
                                     p={"orientable": True, "knot": True}) for k in KH], 0, ["knot"], ["orientable", "knot"])


# ---------------- S03: torsion-free H_1 ----------------
from sympy.matrices.normalforms import smith_normal_form


def h1_torsion_free(pres):
    gens = pres["generators"]; rels = pres["relators"]
    if not rels:
        return True
    rows = []
    for r in rels:
        row = [0] * len(gens)
        for ch in r:
            i = gens.index(ch.lower())
            row[i] += 1 if ch.islower() else -1
        rows.append(row)
    snf = smith_normal_form(sp.Matrix(rows), domain=sp.ZZ)
    diag = [abs(int(snf[i, i])) for i in range(min(snf.shape))]
    return all(d in (0, 1) for d in diag)


def det_rule(Mx):
    A = sp.Matrix(Mx)
    return abs(int((A - sp.eye(2)).det())) == 1


C5TF = {}
for m in C5:
    tf = h1_torsion_free(m["presentation"])
    if CONTROL and m["name"] == "m003":
        tf = True
    C5TF[m["signature"]] = tf
KTF = {k["signature"]: h1_torsion_free(k["presentation"]) for k in KN if k.get("signature")}


def bundle_matrix(name):
    m = re.fullmatch(r"b([on])([+-])([RL]+)", name)
    A = sp.eye(2)
    for ch in m.group(3):
        A = A * (R2 if ch == "R" else L2)
    if m.group(1) == "n":
        A = A * J2
    return A * (1 if m.group(2) == "+" else -1)


# K1: on the C5 objects that are census torus bundles, the presentation's H_1 against |det(A - I)| = 1
k1 = {}
for s, v in byc.items():
    if s in C5TF:
        k1[s] = (C5TF[s], det_rule(bundle_matrix(v[0]["name"])))
k1_ok = all(a == b for a, b in k1.values())
show("K1: C5 objects that are census torus bundles; the presentation's H_1 agrees with |det(A - I)| = 1 on all",
     (len(k1), k1_ok), k1_ok)


def s03_sig(sig, mat=None):
    if sig in C5TF:
        return C5TF[sig]
    if sig in byc:
        return det_rule(bundle_matrix(byc[sig][0]["name"]))
    if sig in KTF:
        return KTF[sig]
    if mat is not None and len(mat) == 2:
        return det_rule(mat)
    return False


sel = sorted({s for s in byc if s03_sig(s)})
m000 = next(m["signature"] for m in C5 if m["name"] == "m000")
k2_ok = set(sel) == {M004, m000}
show("K2: S03 on the census's hyperbolic torus bundle classes selects exactly m004's and m000's",
     (len(sel), k2_ok), k2_ok)


def fa(members, tol, restr):
    return evaluate(members, tol, None, restr)[0]


def withs03(members):
    for m in members:
        m["p"]["S03"] = bool(m.get("_s03", False))
    return members


res = {}
D1m = [dict(v=r["_len"], sig=(r.get("object") or {}).get("signature"), _s03=bool(r.get("object")) and
            s03_sig(r["object"]["signature"], r["matrix"]), p=desc_p(r.get("object"))) for r in d1]
D2m = [dict(v=r["_pf"], sig=(r["object"] or {}).get("signature"), _s03=bool(r["object"]) and
            s03_sig(r["object"]["signature"], r["matrix"]), p=desc_p(r["object"])) for r in d2]
res["D1"] = (fa(withs03(D1m), 0, {"orientable", "S03"}), fa(D1m, 0, {"orientable"}))
res["D2"] = (fa(withs03(D2m), mp.mpf(10) ** -40, {"orientable", "S03"}), fa(D2m, mp.mpf(10) ** -40, {"orientable"}))
D4b = [dict(v=v[0]["_lam"], sig=s, _s03=s03_sig(s), p={"orientable": v[0]["_ori"]}) for s, v in byc.items()]
lit = [dict(v=g2, sig="genus two", _s03=True, p={"orientable": True}),
       dict(v=phi2, sig="four-punctured sphere", _s03=True, p={"orientable": True})]
kept = fa(withs03(D4b + lit), mp.mpf(10) ** -40, {"orientable", "S03"})
dropped = fa(withs03(D4b), mp.mpf(10) ** -40, {"orientable", "S03"})
res["D4"] = ("first and alone" if kept and dropped else ("undecided" if dropped else "no"), kept, dropped)
D5m = [dict(v=d["v"], sig=d["sig"], _s03=s03_sig(d["sig"]), p={"orientable": d["p"]["orientable"]}) for d in d5m]
res["D5"] = fa(withs03(D5m), 0, {"orientable", "S03"})
def objs_s03(lst):
    return withs03([dict(v=m["v"], sig=m["sig"], _s03=s03_sig(m["sig"]), p={"orientable": m["p"]["orientable"]}) for m in lst])
M1m = [dict(v=(o["c5"] or o["kn"])["tets"], sig=o["sig"], p={"orientable": o["ori"]}) for o in OB]
M2m = [dict(v=float((o["c5"] or o["kn"])["volume"]), sig=o["sig"], p={"orientable": o["ori"]}) for o in OB]
res["M1"] = fa(objs_s03(M1m), 0, {"orientable", "S03"})
res["M2"] = fa(objs_s03(M2m), 1e-9, {"orientable", "S03"})
res["M3"] = fa(objs_s03(m3), 1e-8, {"orientable", "S03"})
res["M5"] = fa(objs_s03(m5), 0, {"orientable", "S03"})
M6m = objs_s03(m6)
res["M6"] = fa(M6m, 0, {"orientable", "S03"})
names = {m["signature"]: m["name"] for m in C5}
dom6 = [m for m in M6m if m["p"]["orientable"] and m["p"]["S03"]]
best = min(m["v"] for m in dom6)
tie6 = sorted(names.get(m["sig"], m["sig"]) for m in dom6 if m["v"] == best)
res["M7"] = fa(objs_s03(m7), 0, {"orientable", "S03"})
KHm = [dict(v=mvals[k["name"]][0], sig=k["signature"], p={"orientable": True}) for k in KH]
res["D3"] = fa(objs_s03(KHm), mp.mpf(10) ** -40, {"orientable", "S03"})
for nm in ("D1", "D2", "D4", "D5", "M1", "M2", "M3", "M5", "M6", "M7", "D3"):
    show("%s: m004 first and alone with 'orientable' and S03 (D1, D2: and with 'orientable' alone; D4: rule, kept, dropped)"
         % nm, res[nm], True)
show("M6: the members tied first with 'orientable' and S03", tie6, "m202" in tie6 and "m203" in tie6)
want = res["D1"] == (True, True) and res["D2"] == (True, True) and res["D4"][0] == "undecided" and \
    all(res[n] for n in ("D5", "M1", "M2", "M3", "M5")) and not res["M6"] and not res["M7"] and not res["D3"]
show("the card's outcome: S03 with 'orientable' on D1, D2, D5, M1, M2, M3, M5; not M6; D4 undecided; D3, M7 not; K1, K2",
     want and k1_ok and k2_ok, want and k1_ok and k2_ok)
sys.exit((1 if not ok else 0) if CONTROL else 0)
