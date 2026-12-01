#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0168: an own re-ranking of A94's thirteen orderings from main's frozen row-1
files (data/census/row1/ at ccccefbf4, read through git and checked against their SHA-256), sharing nothing with the
producer's code. Recomputed here: D1's lengths, D2's Perron-Frobenius roots, D3's Mahler measures (and the seven torus
knots), D4's dilatations from the bundle names, M7's exceptional counts; read as the producer's SnapPy data: tetrahedra,
volumes, cusp volumes, presentations, signatures, hyperbolicity, D5's word lengths, M6's fields. Then every subset of the
applicable restrictions, the minimal rescuing sets, A94 section 6's verdict, and the dating's deciding commit.
    python3 relays/claims/banking/q0168_own.py             the decisive run
    python3 relays/claims/banking/q0168_own.py --control   the failing control: M7 ranked most first
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import hashlib, itertools, json, re, subprocess, sys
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


FROZEN = "ccccefbf46ad8fe086d9e4754d38c10ff7ecba5d"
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


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, check=True).stdout


D = {}
sha_ok = True
for f, h in SHA.items():
    b = git("show", "%s:data/census/row1/%s.json" % (FROZEN, f))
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

for nm in ("D1", "D2", "D3", "D4", "D5", "M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8"):
    o = ORD[nm]
    show("%s: applicable %s, built in %s; m004's (dense rank, tie class) with built-ins only %s of %d; outcome %s; minimal rescuing sets %s"
         % (nm, o["applicable"], o["builtin"], o["rank"], o["n"], o["outcome"], o["rescuing"]), "", True)

# ---------------- the dating ----------------
HEAD = "150453c4d"
root = git("rev-list", "--max-parents=0", HEAD).decode().split()
ncom = int(git("rev-list", "--count", HEAD).decode()); nnm = int(git("rev-list", "--count", "--no-merges", HEAD).decode())
LEFT = re.compile(r"(?i)(mass|target|data)")
def kept(p):
    segs = p.split("/")
    if any(LEFT.search(s) for s in segs):
        return False
    if p.startswith("queue/") or re.match(r"frontier/B201[3-7]", p) or "blind_predictions_" in p:
        return False
    if "agy_" in p or "FRAMING_LEDGER" in p or "LOOK_LEDGER" in p or re.search(r"B1637.*received/", p):
        return False
    return p.endswith(".py") or p.endswith(".json")
hits = []
if len(root) == 1:
    out = subprocess.run(["git", "grep", "-l", "-E", r"\bm004\b", root[0], "--", "frontier", "scripts"], capture_output=True).stdout
    hits = [l.split(":", 1)[1] for l in out.decode().split("\n") if l and kept(l.split(":", 1)[1])]
# the arc proxy: arcs at 150453c4d whose arc_verdict.json claim_one_line names m004, the figure-eight or 4_1; is the arc's
# directory already in the root (then its first commit adding a file under it is the root)?
PAT = re.compile(r"(?i)m004|figure[- ]eight|\b4_1\b")
names = git("ls-tree", "-r", "--name-only", HEAD, "--", "frontier").decode().split("\n")
arcs = sorted({n.rsplit("/", 1)[0] for n in names if re.fullmatch(r"frontier/[^/]+/arc_verdict\.json", n)})
arc_hits = []
for a in arcs:
    if not kept(a + "/arc_verdict.json"):
        continue
    try:
        cl = json.loads(git("show", "%s:%s/arc_verdict.json" % (HEAD, a))).get("claim_one_line", "")
    except Exception:
        continue
    if isinstance(cl, str) and PAT.search(cl):
        arc_hits.append(a)
in_root = [a for a in arc_hits if git("ls-tree", "--name-only", root[0], "--", a + "/").strip()] if len(root) == 1 else []
show("dating: root of main at 150453c4d, its commits and non-merges; root files (.py, .json under frontier/, scripts/) "
     "with \\bm004\\b; arcs whose claim names m004, and how many of them the root already holds",
     (root[0][:9] if root else None, ncom, nnm, len(hits), len(arc_hits), len(in_root)),
     bool(root) and root[0].startswith("517783f2f") and (ncom, nnm) == (4687, 3953))
deciding_is_root = len(hits) > 0 or len(in_root) > 0

# ---------------- the verdict (A94 section 6) ----------------
unres = [n for n, o in ORD.items() if o["outcome"] == "unrescued"]
robust = (not unres) and False                                   # nothing is strictly older than the root
verdict = ("unrescued on " + " and ".join(unres)) if unres else ("robust" if robust else "conditional")
want = {"M4": "built-ins only", "M8": "built-ins only", "D3": "unrescued", "M7": "unrescued"}
outs_ok = all(ORD[n]["outcome"] == want.get(n, "rescued") for n in ORD)
knot_ok = all(any(set(s) == set(ORD[n]["builtin"]) | {"knot"} for s in ORD[n]["rescuing"])
              for n in ("D1", "D2", "D4", "D5", "M1", "M2", "M3", "M5", "M6"))
ori_ok = all(("orientable",) in ORD[n]["rescuing"] for n in ("D1", "D2"))
sign_ok = ("orientable", "the sign") in ORD["D5"]["rescuing"]
show("A94 section 6: verdict; outcomes as the card's; 'a knot complement' rescues the nine; 'orientable' alone D1 and D2; "
     "'the sign' D5; the deciding commit the root (the before-test empty)",
     (verdict, outs_ok, knot_ok, ori_ok, sign_ok, deciding_is_root),
     verdict == "unrescued on D3 and M7" and outs_ok and knot_ok and ori_ok and sign_ok and deciding_is_root)
print("excluded from D3 for their polynomial: %d; D4 classes consistent: %s" % (len(bad_poly), lam_ok))
sys.exit((1 if not ok else 0) if CONTROL else 0)
