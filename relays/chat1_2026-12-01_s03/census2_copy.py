#!/usr/bin/env python3
"""Row 1's census, refiled on M104 (refiles Q0119): the decisive script of relays/chat1_2026-11-29_row1_census/census.py
(run 5, 978a44f0e) with three changes, written before this script's run.
  1. Its inputs are main's frozen files. The thirteen data files are read from this seat's out/ folder, whose files are
     byte for byte those main froze in data/census/row1/ at ccccefbf4 (their git blob ids equal; this seat does not
     open data/); each is checked against its SHA-256, pinned below, before it is used. A94, the definitions, is
     main's data/census/row1/A94_THE_ROW_1_CENSUS_DESIGN.md at ccccefbf4, byte for byte this seat's A94 relay.
  2. The dates are A94 section 5's scan rerun over main's full history (dates_full.py, this folder): the first scans
     ran in a shallow clone whose cut-off commits looked like two roots (M104). dates_full.json replaces dates.json;
     its SHA-256 is pinned below in a commit that changes nothing else, after the scan's output is committed.
  3. Nothing else: the orderings, restrictions, pass rule, checks K1 to K5, the control and every printed line are
     run 5's. K5 reads the new dates; the dates' information lines print the windowed line (no neighbouring lines are
     stored any more); one information line is added: the scan's earliest figure-eight mention anywhere (a pattern
     A94 does not use), beside the deciding commit, so a reader sees how far the proxies sit from it.
The census's verdict is its finding; this script exits 0 if and only if K1 to K5 hold, as before.

    python3 relays/chat1_2026-12-01_row1_refile/census2.py            # the census; exits 0 when its checks hold
    python3 relays/chat1_2026-12-01_row1_refile/census2.py --control  # planted inputs; exits 1 when each is caught

THE ORIGINAL DOCSTRING (run 5), kept:
Row 1's census, the decisive script (A94, sealed at dd9b784d8). Standard library only; it reads the extraction's
files in out/ (written by extract.py, committed before this script) and computes nothing from SnapPy or git itself.

WHAT IT DOES. A94's thirteen orderings (D1-D5, M1-M8), its five restrictions and its pass rule, as sealed. For each
ordering and every subset of its applicable restrictions, m004's dense and competition ranks, the domain's size, the
tie class and the first step; each ordering's outcome (first and alone with its built-ins only, rescued with every
inclusion-minimal set marked before or after, or unrescued); and the overall verdict (robust, conditional, or
unrescued on some orderings), stated relative to each ordering's domain conditions. Information lines follow A94.

THE CONDITION, written before this script's run. The census's verdict is its finding, not a pass or fail of this
script. The script exits 0 if and only if every consistency check A94 names holds:
  K1. the torus-knot check (A94 § 3 D3): exactly seven of D3's knots are not hyperbolic, one each with crossing numbers
      3, 5, 7, 8, 9, 10, 11, alternating except at 8 and 10, with the Alexander polynomials of T(2,3), T(2,5), T(2,7),
      T(3,4), T(2,9), T(3,5), T(2,11) in that order; every other knot has an Alexander polynomial and a signature;
  K2. the bundle checks (A94 § 3 D4): every bundle's orientability agrees with its name, its H_1 torsion is
      |det(A - I)|, and every orientable name's class is recovered from its matrix; the names of one isometry class
      share trace and determinant [corrected after run 2: share |trace| and determinant, and the trace's sign for
      determinant +1; for determinant -1 a class holds A and A^-1, of opposite traces, and "the sign" keeps it];
  K3. completeness (A94 § 3 D1, D4, D5): D1's bound 6 exceeds m004's best D1 value; the least lambda among D4's words
      of length 8 exceeds phi^2; no D5 class outside D4's domain has a value at or below m004's;
  K4. m004, and every description standing for m004, meets every predicate defined for it (A94 § 4.4);
  K5. the dating scan found its two proxies and recorded every restriction's first matches, none or up to three
      (A94 § 5); a restriction with no match is stated after.
THE CONTROL plants three inputs: m004's M4 value made worse (4 -> 99), which must change M4's outcome; the first match
of one restriction moved across the deciding date, which must flip its mark; one torus knot's polynomial changed, which
must fail K1. It exits 1 if all three are caught. [Revised after run 3, on a referee's read (A94 § 10 asks for one
plant per check): it also plants one bundle's orientability flag (K2), m004's best D1 value at the bound (K3), a
description of m004 with determinant 2 (K4) and a missing code proxy (K5); it exits 1 if all seven are caught.
The same revision prints what A94 asks and run 3 left out (the reading of the rest beside the verdict, values and gaps,
the first steps' objects, D4 under the cover map, the removed torus knots, the completeness values, the dates' lines
and their marks), and an information line for D4 with "the sign" as run 2 read it.]

PRIOR (A94 § 7, written before any run): unrescued on D3 and M7, the rest conditional, mostly on "a knot complement
in S^3".
"""
import hashlib
import itertools
import json
import pathlib
import sys
from decimal import Decimal, getcontext

getcontext().prec = 80
HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "chat1_2026-11-29_row1_census" / "out"
CONTROL = "--control" in sys.argv
RESTR = ["orientable", "knot complement", "unimodular", "two letters", "the sign"]
PINS = {   # SHA-256 of main's frozen files in data/census/row1/ at ccccefbf4 (byte for byte these)
    "arith": "103d24b0f08802e218b205f6a22aab58ea76e9c0f61a6f1e4553c2faded8d9b0",
    "bundles": "a46b52abb23b1e9ee20b54148dfaf12af23f1aad6e9632af670a1c705a8fa065",
    "c5": "450313cfb19f2163979ba41ef21285cc295209047c30ea74e941ae7823e60df2",
    "closed_0": "289e0e4a0fc2f642d939f8b29ee31f90a51f9f5d3e110119abea7bdf287cc310",
    "closed_1": "7b272528819504adc3d0c791ea447792dcc418f31b5b4ef80ac134cb1f6734ea",
    "fill": "115b0d48b8cd045cd1d49eef5a70a7e1c102d805a527a05d34ad49560b433708",
    "knots_0": "07e1c6bf08a4fdc2e493a509a3fc5992e65309b1cadc436696f742a0b89dcaec",
    "knots_1": "41adb7b3dc21dcd9230786e247cd703bf5cd73c340d1191fc9778f715425907d",
    "knots_2": "66c1239212403029fbebef790fd5d946e4d1be8007f2d27e90eeac5cf8c6d442",
    "knots_3": "b7b95adb95a0b8d36a930fe074e0f9e016b51744adf5a20d9ce1fc571ac7a837",
    "subst": "bd3adbe679321ef5bcc47e016a05220400c68c90895f6bbcdc8967fe7731a8ad",
    "words": "0d5af95d682b9cb9e8dd167c69ad2f084c2c80e28d9533c224d25ef0e906ca17",
}
DATES_SHA = "a2e377daf6c9023f273d3ae106dd9a75ae168517923dd7e536504e752d48b2ee"  # dates_full.json, after its commit


def load(name):
    if name == "dates":
        raw = (HERE.parent / "chat1_2026-12-01_row1_refile" / "dates_full.json").read_bytes()  # copy: change 1 of 2
        want = DATES_SHA
    else:
        raw = (OUT / (name + ".json")).read_bytes()
        want = PINS[name]
    if hashlib.sha256(raw).hexdigest() != want:
        sys.exit("input %s does not match its pinned SHA-256" % name)
    return json.loads(raw)


def say(text):
    print("DECISIVE: " + text, flush=True)


# ---------------------------------------------------------------- matrices (copied from extract.py, pure Python)
R_ = ((1, 1), (0, 1))
L_ = ((1, 0), (1, 1))
J_ = ((0, 1), (1, 0))


def mm(a, b):
    return ((a[0][0] * b[0][0] + a[0][1] * b[1][0], a[0][0] * b[0][1] + a[0][1] * b[1][1]),
            (a[1][0] * b[0][0] + a[1][1] * b[1][0], a[1][0] * b[0][1] + a[1][1] * b[1][1]))


def word_matrix(w):
    A = ((1, 0), (0, 1))
    for ch in w:
        A = mm(A, {"R": R_, "L": L_}[ch])
    return A


def lam_dec(t, d):
    """the spectral radius (|t| + sqrt(t^2 - 4 d)) / 2"""
    return (abs(t) + (Decimal(t * t - 4 * d)).sqrt()) / 2


def root_dec(coeffs, lo, hi):
    """the root in [lo, hi] of a polynomial (highest degree first) by bisection"""
    f = lambda x: sum(Decimal(c) * x ** (len(coeffs) - 1 - i) for i, c in enumerate(coeffs))
    lo, hi = Decimal(lo), Decimal(hi)
    for _ in range(300):
        mid = (lo + hi) / 2
        if (f(lo) < 0) == (f(mid) < 0):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def bundle_matrix(name):
    o, s, W = name[1], name[2], name[3:]
    A = word_matrix(W)
    if o == "n":
        A = mm(A, J_)
    if s == "-":
        A = ((-A[0][0], -A[0][1]), (-A[1][0], -A[1][1]))
    return A


def neg(A):
    return ((-A[0][0], -A[0][1]), (-A[1][0], -A[1][1]))


def floor_qi(P, D, Q):
    """floor((P + sqrt(D)) / Q) exactly (copied from extract.py)"""
    import math
    s = math.isqrt(D)

    def le(m):
        x = m * Q - P
        if Q > 0:
            return x <= 0 or x * x <= D
        return x >= 0 and x * x >= D

    m = (P + s) // Q if Q > 0 else -((P + s) // -Q) - 1
    while not le(m):
        m -= 1
    while le(m + 1):
        m += 1
    return m


def least_rotation_class(w):
    sw = w.translate(str.maketrans("RL", "LR"))
    cands = []
    for v in (w, sw, w[::-1], sw[::-1]):
        cands += [v[i:] + v[:i] for i in range(len(v))]
    return min(cands)


def canon(A):
    """(copied from extract.py) GL(2, Z)-conjugacy up to inverse of a hyperbolic determinant-1 matrix"""
    t = A[0][0] + A[1][1]
    if abs(t) <= 2 or A[0][0] * A[1][1] - A[0][1] * A[1][0] != 1:
        return None
    sgn = 1 if t > 0 else -1
    B = A if sgn > 0 else neg(A)
    a, b, c, d = B[0][0], B[0][1], B[1][0], B[1][1]
    D = (a + d) ** 2 - 4
    P, Q = (a - d, 2 * c) if c > 0 else (d - a, -2 * c)
    seen, terms, k = {}, [], 0
    while (P, Q) not in seen:
        seen[(P, Q)] = k
        q = floor_qi(P, D, Q)
        terms.append(q)
        P = q * Q - P
        Q = (D - P * P) // Q
        k += 1
    per = terms[seen[(P, Q)]:]
    if len(per) % 2:
        per = per + per
    w0 = "".join(("R" if i % 2 == 0 else "L") * x for i, x in enumerate(per))
    w = w0
    while word_matrix(w)[0][0] + word_matrix(w)[1][1] < a + d:
        w += w0
    if word_matrix(w)[0][0] + word_matrix(w)[1][1] != a + d:
        return None
    return (sgn, least_rotation_class(w))


# ---------------------------------------------------------------- ranking (A94 § 2.4, § 2.5)
def classes(members, key, equal, rel_tol=None):
    """members sorted by key and grouped: exact by `equal`, or by consecutive relative gaps within rel_tol"""
    ms = sorted(members, key=key)
    out = []
    for m in ms:
        if out:
            prev = out[-1][-1]
            if rel_tol is None:
                same = equal(prev, m)
            else:
                a, b = key(prev), key(m)
                same = equal(prev, m) or abs(a - b) <= Decimal(rel_tol) * max(abs(a), abs(b))
            if same:
                out[-1].append(m)
                continue
        out.append([m])
    return out


def report(members, key, equal, m004_of, rel_tol=None):
    """members: dicts with 'obj' (an object id or None) and a value; m004_of(member) -> bool"""
    if not members:
        return {"present": False, "size": 0}
    cl = classes(members, key, equal, rel_tol)
    pos = [i for i, c in enumerate(cl) if any(m004_of(m) for m in c)]
    if not pos:
        return {"present": False, "size": len(members), "first": [m["label"] for m in cl[0]][:8]}
    i = pos[0]
    dense = i + 1
    comp = 1 + sum(len(c) for c in cl[:i])
    alone = i == 0 and all(m004_of(m) for m in cl[0])
    near = [key(cl[i - 1][-1]) if i > 0 else None, key(cl[i][0]), key(cl[i + 1][0]) if i + 1 < len(cl) else None]
    return {"present": True, "size": len(members), "dense": dense, "competition": comp, "tie": len(cl[i]),
            "tie_labels": [m["label"] for m in cl[i]][:8], "first": [m["label"] for m in cl[0]][:8],
            "first_size": len(cl[0]), "first_objects": sorted({NAME(m.get("obj")) for m in cl[0]})[:8],
            "first_objects_n": len({NAME(m.get("obj")) for m in cl[0]}),
            "first_alone": alone, "near": near}


# ---------------------------------------------------------------- the data
c5 = load("c5")
knots = [k for i in range(4) for k in load("knots_%d" % i)["knots"]]
bundles = load("bundles")["bundles"]
words = load("words")["classes"]
subst = load("subst")
arith = load("arith")["members"]
fill = load("fill")["members"]
closed = [x for i in range(2) for x in load("closed_%d" % i)["closed"]]
dates = load("dates")

by_name = {m["name"]: m for m in c5["members"]}
NAMES = {}
for m in c5["members"]:
    NAMES.setdefault(m["signature"], m["name"])
for k in load("knots_0")["knots"] + load("knots_1")["knots"] + load("knots_2")["knots"] + load("knots_3")["knots"]:
    if k.get("signature"):
        NAMES.setdefault(k["signature"], k["name"])
for b in sorted(load("bundles")["bundles"], key=lambda b: (len(b["name"]), b["name"])):
    NAMES.setdefault(b["signature"], b["name"])


def NAME(sig):
    if sig is None:
        return "none"
    return NAMES.get(sig, sig if str(sig).startswith("lit:") else "an object outside the census")
M004 = by_name["m004"]["signature"]
KC = {k["signature"] for k in c5["census_knots"] if k["signature"]} | {k["signature"] for k in knots
                                                                         if k.get("signature")}
orient = {}
for m in c5["members"]:
    orient[m["signature"]] = m["orientable"]
for k in knots:
    if k.get("signature"):
        orient[k["signature"]] = True
for b in bundles:
    if b["signature"]:
        orient.setdefault(b["signature"], b["orientable"])


def pred(r, m, ordering):
    """A94 § 4.1, on a member m of an ordering; True keeps it"""
    obj = m.get("obj")
    if r == "orientable":
        return obj is not None and m.get("orientable", orient.get(obj, False))
    if r == "knot complement":
        return obj is not None and m.get("kc", obj in KC)
    if r == "unimodular":
        return abs(m["det"]) == 1 if ordering in ("D1", "D2") else True
    if r == "two letters":
        return m["letters"] == 2 if ordering in ("D1", "D2") else True
    if r == "the sign":
        return m["trace"] > 0 if ordering in ("D4", "D5") and "trace" in m else True
    raise ValueError(r)


checks = {}

# ---------------------------------------------------------------- the orderings' members
ORD = {}
def pmul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def pdiv(a, b):
    """exact division of integer polynomials, lowest degree first"""
    a = list(a)
    q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        q[i] = a[i + len(b) - 1] // b[-1]
        for j, y in enumerate(b):
            a[i + j] -= q[i] * y
    assert not any(a), "not exact"
    return q


def tm1(n):
    return [-1] + [0] * (n - 1) + [1]          # t^n - 1


def torus_alexander(p, q):
    return pdiv(pmul(tm1(p * q), tm1(1)), pmul(tm1(p), tm1(q)))


TORUS = [(c, alt, torus_alexander(p, q)) for c, alt, p, q in
         ((3, True, 2, 3), (5, True, 2, 5), (7, True, 2, 7), (8, False, 3, 4), (9, True, 2, 9), (10, False, 3, 5),
          (11, True, 2, 11))]
nonhyp = sorted([k for k in knots if not k["hyperbolic"]], key=lambda k: k["crossings"])
if CONTROL:
    nonhyp[0] = dict(nonhyp[0], alexander=[1, -2, 1])                     # planted (K1)
k1 = len(nonhyp) == 7 and all(k["crossings"] == c and k["alternating"] == a and k["alexander"] == p
                              for k, (c, a, p) in zip(nonhyp, TORUS))
k1 = k1 and all(k["alexander"] and k.get("signature") for k in knots if k["hyperbolic"])
checks["K1"] = k1
hyp_knots = [k for k in knots if k["hyperbolic"]]

# D1 and D2
d1 = []
for r in subst["d1"]:
    r = dict({"object": None, "cover": None}, **r)       # three-letter rows carry no object (a fix after run 1)
    obj = (r["object"] or {}).get("signature") if r["object"] else None
    d1.append({"label": "+".join(r["images"]), "value": r["length"], "obj": obj, "det": r["det"],
               "letters": r["letters"], "cover": (r["cover"] or {}).get("signature") if r.get("cover") else None,
               "orientable": bool(r["object"] and r["object"]["orientable"]), "kc": obj is not None and obj == M004})
d2 = []
for r in subst["d2"]:
    obj = (r["object"] or {}).get("signature") if r["object"] else None
    d2.append({"label": str(r["matrix"]), "value": Decimal(r["pf"]), "poly": tuple(r["pf_poly"]), "obj": obj,
               "det": r["det"], "letters": r["size"], "cover": (r["cover"] or {}).get("signature")
               if r.get("cover") else None, "orientable": bool(r["object"] and r["object"]["orientable"]),
               "kc": obj is not None and obj == M004})
ORD["D1"] = (d1, lambda m: m["value"], lambda a, b: a["value"] == b["value"], None)
ORD["D2"] = (d2, lambda m: m["value"], lambda a, b: a["poly"] == b["poly"], None)

# D3
d3 = []
for k in hyp_knots:
    mh = k["mahler"]
    d3.append({"label": k["name"], "value": Decimal(1) if mh["exact_one"] else Decimal(mh["value"]),
               "one": mh["exact_one"], "alex": tuple(k["alexander"]), "obj": k["signature"], "orientable": True,
               "kc": True})
ORD["D3"] = (d3, lambda m: m["value"], lambda a, b: a["alex"] == b["alex"] or (a["one"] and b["one"]), "1e-40")

# D4: classes by signature, with the literature's surfaces
cls = {}
k2 = True
if CONTROL:
    bundles[0] = dict(bundles[0], orient_ok=False)                     # planted (K2)
for b in bundles:
    k2 = k2 and b["orient_ok"] and b["h1_ok"] and (b["canon_ok"] is not False)
    c = cls.setdefault(b["signature"], {"names": [], "td": set(), "orientable": b["orientable"]})
    c["names"].append(b["name"])
    c["td"].add((abs(b["trace"]) * (1 if b["trace"] > 0 else -1), b["det"]))
d4 = []
for sig, c in cls.items():
    tds = {(t, d) for t, d in c["td"]}
    # corrected after run 2 (K2 failed as first written): a bundle's monodromy is defined up to inverse, and for
    # determinant -1, tr(A^-1) = -tr(A), so a class holds both signs there; the sign is shared only for determinant +1
    k2 = k2 and len({(abs(t), d) for t, d in tds}) == 1 and (len({t > 0 for t, d in tds}) == 1 or
                                                            {d for t, d in tds} == {-1})
    t, d = sorted(tds)[0]
    if d == -1:
        t = abs(t)          # a monodromy of positive trace exists, so "the sign" keeps the class
    d4.append({"label": min(c["names"], key=lambda n: (len(n), n)), "value": lam_dec(t, d),
               "poly": (1, -abs(t), d), "obj": sig, "orientable": c["orientable"], "kc": sig == M004, "trace": t,
               "det": d, "chi": 1})
checks["K2"] = k2
G2 = root_dec([1, -1, -1, -1, 1], "1.5", "2")
d4.append({"label": "genus-two minimum (Cho-Ham)", "value": G2, "poly": (1, -1, -1, -1, 1), "obj": "lit:S_2",
           "orientable": True, "kc": False, "chi": 2})
d4.append({"label": "four-punctured sphere minimum", "value": lam_dec(3, 1), "poly": (1, -3, 1), "obj": "lit:S_0,4",
           "orientable": True, "kc": False, "chi": 2})
ORD["D4"] = (d4, lambda m: m["value"], lambda a, b: a["poly"] == b["poly"], None)

# D5: D4's orientable classes, keyed by their canonical class
canon_sig = {}
for b in bundles:
    if b["canon"]:
        canon_sig[(b["canon"][0], b["canon"][1])] = b["signature"]
wlen = {(w[0], w[1]): w[2] for w in words}
d5 = []
for key, sig in canon_sig.items():
    d5.append({"label": ("+" if key[0] > 0 else "-") + key[1], "value": wlen.get(key, 13), "obj": sig,
               "orientable": True, "kc": sig == M004, "trace": key[0]})
ORD["D5"] = (d5, lambda m: m["value"], lambda a, b: a["value"] == b["value"], None)

# the object side: C5 and K merged by signature
objs = {}
for m in c5["members"]:
    o = objs.setdefault(m["signature"], {"names": [], "c5": None, "knot": None})
    o["names"].append(m["name"])
    o["c5"] = m
for k in hyp_knots:
    o = objs.setdefault(k["signature"], {"names": [], "c5": None, "knot": None})
    o["names"].append(k["name"])
    o["knot"] = k


def objmember(sig, o, value):
    base = o["c5"] or o["knot"]
    return {"label": "/".join(o["names"][:2]), "value": value, "obj": sig, "orientable": base["orientable"],
            "kc": sig in KC, "cusps": base["cusps"]}


m1, m2, m3, m5 = [], [], [], []
for sig, o in objs.items():
    tets = o["c5"]["tets"] if o["c5"] else o["knot"]["tets"]
    m1.append(objmember(sig, o, tets))
    vol = (o["c5"] or o["knot"])["volume"]
    m2.append(objmember(sig, o, Decimal(vol)))
    base = o["c5"] or o["knot"]
    if base["cusps"] == 1 and base.get("cusp_volume") and not str(base["cusp_volume"]).startswith("failed"):
        m3.append(objmember(sig, o, Decimal(base["cusp_volume"])))
    pres = [x["presentation"] for x in (o["c5"], o["knot"]) if x]
    m5.append(objmember(sig, o, min((p["gens"], p["rel_len"]) for p in pres)))
m3_failed = []
for sig, o in objs.items():
    x = o["c5"] or o["knot"]
    if x["cusps"] == 1 and (not x.get("cusp_volume") or str(x["cusp_volume"]).startswith("failed")):
        m3_failed.append(o["names"][0])
# the theorem's knot-complement predicate on D1 and D2's bundle objects, against the data's (printed)
kc_disagree = [m["label"] for m in d1 + d2 if m["obj"] is not None and (m["obj"] in KC) != (m["obj"] == M004)]
ORD["M1"] = (m1, lambda m: m["value"], lambda a, b: a["value"] == b["value"], None)
ORD["M2"] = (m2, lambda m: m["value"], lambda a, b: False, "1e-9")
ORD["M3"] = (m3, lambda m: m["value"], lambda a, b: False, "1e-8")
m4 = [{"label": k["name"], "value": k["crossings"], "obj": k["signature"], "orientable": True, "kc": True}
      for k in hyp_knots]
if CONTROL:
    for m in m4:
        if m["obj"] == M004:
            m["value"] = 99                                                # planted (control 1)
ORD["M4"] = (m4, lambda m: m["value"], lambda a, b: a["value"] == b["value"], None)
ORD["M5"] = (m5, lambda m: m["value"], lambda a, b: a["value"] == b["value"], None)
ar = {a["name"]: a for a in arith}
m6 = []
m6_listed = []
for a in arith:
    if a.get("quadratic") and a.get("gluing_exact") and a.get("integral"):
        sig = by_name[a["name"]]["signature"]
        m6.append({"label": a["name"], "value": a["dK"], "obj": sig, "orientable": True, "kc": sig in KC})
    elif a.get("quadratic"):
        m6_listed.append(a["name"])
ORD["M6"] = (m6, lambda m: m["value"], lambda a, b: a["value"] == b["value"], None)
m7 = [{"label": f["name"], "value": f["exceptional"], "obj": by_name[f["name"]]["signature"], "orientable": True,
       "kc": by_name[f["name"]]["signature"] in KC} for f in fill]
ORD["M7"] = (m7, lambda m: m["value"], lambda a, b: a["value"] == b["value"], None)
m8 = [{"label": k["name"], "value": 0 if k["crossings"] == 4 else 1, "obj": k["signature"], "orientable": True,
       "kc": True} for k in hyp_knots]
ORD["M8"] = (m8, lambda m: m["value"], lambda a, b: a["value"] == b["value"], None)
BUILT = {"D3": ["knot complement"], "M4": ["knot complement"], "M8": ["knot complement"], "D5": ["orientable"],
         "M6": ["orientable"], "M7": ["orientable"]}
CONDITIONS = {"D1": "the bound", "D2": "the 3 x 3 entry bound", "D3": "hyperbolic; the crossing bound",
              "D4": "chi < 0, |chi| <= 2, pseudo-Anosov, the word bound", "D5": "the bounds",
              "M1": "cusped; the bounds", "M2": "cusped; the bounds", "M3": "one cusp; the bounds",
              "M4": "hyperbolic; the crossing bound", "M5": "cusped; the bounds", "M6": "arithmetic; the bounds",
              "M7": "one cusp; the bounds", "M8": "hyperbolic; the crossing bound"}

# ---------------------------------------------------------------- K3, K4
d1_m004 = min([m["value"] for m in d1 if m["obj"] == M004] or [99])
len8 = [b for b in bundles if len(b["name"]) - 3 == 8]
min8 = min(lam_dec(b["trace"], b["det"]) for b in len8)
phi2 = lam_dec(3, 1)
v5 = min([m["value"] for m in d5 if m["obj"] == M004] or [13])
outside = [(w[0], w[1], w[2]) for w in words if (w[0], w[1]) not in canon_sig]
if CONTROL:
    d1_m004 = 6                                                        # planted (K3)
k3 = d1_m004 < 6 and min8 > phi2 and all(w[2] > v5 for w in outside)
checks["K3"] = k3
mine = [(o, m) for o in ORD for m in ORD[o][0] if m.get("obj") == M004]
if CONTROL:
    mine.append(("D2", dict(mine[0][1], det=2, letters=2)))             # planted (K4)
k4 = all(pred(r, m, o) for o, m in mine for r in RESTR)
checks["K4"] = k4
k5 = bool(dates.get("arc") and dates.get("code")) and all(r in dates["patterns"] for r in RESTR)
if CONTROL:
    dates = dict(dates, code=None)                                     # planted (K5): the code proxy dropped
    k5 = bool(dates.get("arc") and dates.get("code")) and all(r in dates["patterns"] for r in RESTR)
checks["K5"] = k5

# ---------------------------------------------------------------- dates (A94 § 5)
decide = min([x for x in (dates.get("arc"), dates.get("code")) if x], key=lambda x: x["date"])
first = {r: (dates["patterns"].get(r) or [None])[0] for r in RESTR}
if CONTROL:
    r0 = next(r for r in RESTR if first[r])
    first[r0] = dict(first[r0], date=(decide["date"] + 1 if first[r0]["date"] < decide["date"]
                                      else decide["date"] - 1))          # planted (control 2)
mark = {r: ("before" if first[r] and first[r]["date"] < decide["date"] else "after") for r in RESTR}

# ---------------------------------------------------------------- the census
results = {}
for o, (mem, key, eq, tol) in ORD.items():
    built = BUILT.get(o, [])
    dom0 = [m for m in mem if all(pred(r, m, o) for r in built)]
    appl = [r for r in RESTR if r not in built and any(not pred(r, m, o) for m in dom0)]
    rows = {}
    for k in range(len(appl) + 1):
        for S in itertools.combinations(appl, k):
            dom = [m for m in dom0 if all(pred(r, m, o) for r in S)]
            rows[S] = report(dom, key, eq, lambda m: m.get("obj") == M004, tol)
    good = [S for S, r in rows.items() if r.get("first_alone")]
    minimal = [S for S in good if not any(set(T) < set(S) for T in good)]
    if () in good:
        outcome = "first and alone with its built-ins only"
    elif minimal:
        outcome = "rescued"
    else:
        outcome = "unrescued"
    results[o] = {"applicable": appl, "built": built, "rows": rows, "minimal": minimal, "outcome": outcome}

# ---------------------------------------------------------------- printing
print("the deciding commit for 'm004 taken in hand': %s (%s), %s; root %s; position by date %s of %s; arcs sharing "
      "it %s, of which naming m004 %s"
      % (decide["commit"][:12], "arc " + decide.get("arc", "") if "arc" in decide else "code", decide["date"],
         decide.get("is_root"), decide.get("position_by_date"), dates.get("commits"),
         decide.get("arcs_sharing_commit"), decide.get("m004_arcs_sharing_commit")))
print("  the arc proxy: %s at %s; the code proxy: %s at %s; roots %s"
      % (dates["arc"]["commit"][:12], dates["arc"]["date"], (dates.get("code") or {}).get("commit", "none")[:12],
         (dates.get("code") or {}).get("date"),
         [r[:12] for r in dates["roots"]]))
for r in RESTR:
    f = first[r]
    print("  %s: %s (first match %s, %s)" % (r, mark[r], f["commit"][:12] if f else "none", f["date"] if f else "-"))
for o, res in results.items():
    print("\n== %s (built in: %s; applicable: %s; domain conditions: %s)"
          % (o, res["built"] or "none", res["applicable"] or "none", CONDITIONS[o]))
    for S, r in res["rows"].items():
        lab = "+".join(S) if S else "(built-ins only)"
        if not r["present"]:
            print("  %-45s m004 absent; size %s" % (lab, r["size"]))
            continue
        lb = " (a lower bound)" if o == "D2" and not S else ""
        print("  %-45s dense %s, competition %s%s of %s; tie %s (up to 4 shown) %s; first %s of %s, standing for %s"
              " (%s of %s objects shown)"
              % (lab, r["dense"], r["competition"], lb, r["size"], r["tie"], r["tie_labels"][:4],
                 "m004 alone" if r["first_alone"] else r["first"][:4], r["first_size"], r["first_objects"],
                 len(r["first_objects"]), r["first_objects_n"]))
        if o in ("D3", "M2", "M3"):
            fmt = ".15g" if o == "D3" else ".12g"
            a, v, b = r["near"]
            gap = lambda x, y: format(abs(x - y) / max(abs(x), abs(y)), ".3g") if x is not None else "-"
            print("  %-45s values: the nearest member above %s (relative gap %s), m004's %s, the class below %s "
                  "(relative gap %s)" % ("", format(a, fmt) if a is not None else "-", gap(a, v), format(v, fmt),
                                         format(b, fmt) if b is not None else "-", gap(b, v)))
    sets = ["{%s}" % ", ".join("%s (%s)" % (x, mark[x]) for x in (list(S) + res["built"])) for S in res["minimal"]]
    say("%s: %s%s" % (o, res["outcome"], (" by " + " or ".join(sets)) if res["outcome"] == "rescued" else
                      (" (built-ins: %s)" % ", ".join("%s %s" % (x, mark[x]) for x in res["built"])
                       if res["built"] and res["outcome"] != "unrescued" else "")))

unres = [o for o, r in results.items() if r["outcome"] == "unrescued"]


def all_before(o):
    res = results[o]
    cand = [()] if res["outcome"].startswith("first") else res["minimal"]
    return any(all(mark[x] == "before" for x in list(S) + res["built"]) for S in cand)


robust = not unres and all(all_before(o) for o in results)
verdict = "robust" if robust else ("conditional" if not unres else "unrescued on %s" % ", ".join(unres))
say("VERDICT: row 1 is %s (relative to each ordering's domain conditions)" % verdict)
rest = [o for o in results if o not in unres]
say("the rest (%s) reads: %s" % (", ".join(rest), "robust" if all(all_before(o) for o in rest) else "conditional"))

# information lines
print("\n(information) D1, D2, D4 under the cover map:")
for o, mem in (("D1", d1), ("D2", d2)):
    cov = [dict(m, obj=m["cover"]) for m in mem]
    r = report(cov, ORD[o][1], ORD[o][2], lambda m: m.get("obj") == M004)
    print("  %s: first %s; m004 alone %s" % (o, r.get("first", [])[:4], r.get("first_alone")))
cov4 = []
for m in d4:
    obj = m["obj"]
    if m.get("det") == -1:
        c = canon(mm(bundle_matrix(m["label"]), bundle_matrix(m["label"])))
        obj = canon_sig.get(c) if c else None
    cov4.append(dict(m, obj=obj))
r = report(cov4, ORD["D4"][1], ORD["D4"][2], lambda m: m.get("obj") == M004)
print("  D4: first %s; m004 alone %s" % (r.get("first", [])[:4], r.get("first_alone")))
sign2 = [m for m in d4 if m.get("det") != -1 and pred("the sign", m, "D4")]
r = report(sign2, ORD["D4"][1], ORD["D4"][2], lambda m: m.get("obj") == M004)
print("(information) D4 with 'the sign' as run 2 read it on determinant -1 classes (every monodromy positive, so "
      "removed): size %s, first %s, m004 alone %s" % (r["size"], r["first"][:4], r["first_alone"]))
print("(information) D3's removed knots: %s" % [k["name"] for k in nonhyp])
print("(information) completeness: m004's best D1 value %s (bound 6); least lambda among D4's length-8 words %s; "
      "D5 classes outside D4's domain %d, at lengths %s (m004's D5 value %s)"
      % (d1_m004, str(min8)[:12], len(outside), sorted({w[2] for w in outside}), v5))
outc5 = [m for m in m1 if not objs[m["obj"]]["c5"]]
print("(information) M1: %d knots outside C5, their counts upper bounds, the least %s" %
      (len(outc5), min(m["value"] for m in outc5)))
cl5 = sorted((x["presentation"]["gens"], x["presentation"]["rel_len"]) for x in closed if "presentation" in x)
print("(information) M5 with the closed census: the least %s; m004's %s" % (cl5[0], min(m["value"] for m in m5
                                                                                     if m["obj"] == M004)))
noq = [a["name"] for a in arith if not a.get("quadratic")]
print("(information) M6: %d members with no quadratic relation found (not proved of higher degree)" % len(noq))
print("(information) D4 normalised lambda^|chi|: genus two %s, four-punctured sphere %s, m004 %s"
      % (str(G2 ** 2)[:12], str(phi2 ** 2)[:12], str(phi2)[:12]))
vols = sorted(Decimal(x["volume"]) for x in closed if x.get("solution") == "all tetrahedra positively oriented")
print("(information) M2 with the closed census: least closed volume %s; m004's %s" % (str(vols[0])[:14],
                                                                                  by_name["m004"]["volume"][:14]))
r7 = report([dict(m, value=-m["value"]) for m in m7], lambda m: m["value"], lambda a, b: a["value"] == b["value"],
            lambda m: m.get("obj") == M004)
print("(information) M7 reversed (most first): first %s; m004 alone %s" % (r7.get("first", [])[:4],
                                                                         r7.get("first_alone")))
proxy = [k["name"] for k in hyp_knots if k["alexander"] and k["alexander"][0] in (1, -1) and len(k["alexander"]) == 3]
print("(information) M8's proxy (monic, span 2): %d knots: %s" % (len(proxy), proxy[:6]))
print("(information) M6 listed, quadratic but not certified arithmetic: %s; M3 not ranked: %s" % (m6_listed,
                                                                                                m3_failed))
for k, v in dates["patterns"].items():
    mk = ("before" if v and v[0]["date"] < decide["date"] else "after") if v else "after (no match)"
    print("(information) dates, %s (%s): %s" % (k, mk, [(x["commit"][:10], x["date"], x["path"]) for x in v]))
    for x in v[:1]:
        print("    matched %r in: %s" % (x.get("match"), x["line"][:300]))
fe = dates.get("figure_eight_anywhere (information)") or []
print("(information) earliest figure-eight mention anywhere (not an A94 proxy): %s; the deciding commit %s at %s"
      % ([(x["commit"][:10], x["date"], x["path"]) for x in fe[:1]] or "none", decide["commit"][:10], decide["date"]))
for x in fe[:1]:
    print("    matched %r in: %s" % (x.get("match"), x["line"][:300]))
print("(information) bundle objects of D1 and D2 where the data's knot-complement set and the theorem differ: %s"
      % kc_disagree[:6])
print("(information) checks: %s" % checks)

if CONTROL:
    caught = [results["M4"]["outcome"] != "first and alone with its built-ins only",
              mark[r0] != ("before" if (dates["patterns"].get(r0) or [None])[0]["date"] < decide["date"] else "after"),
              not checks["K1"], not checks["K2"], not checks["K3"], not checks["K4"], not checks["K5"]]
    print("CONTROL: planted inputs caught: %s" % caught)
    sys.exit(1 if all(caught) else 0)
say("CHECKS: K1 %s, K2 %s, K3 %s, K4 %s, K5 %s" % tuple(checks[k] for k in ("K1", "K2", "K3", "K4", "K5")))
if __name__ == "__main__":  # census2_copy.py: change 2 of 2 (the exit only as a script)
    sys.exit(0 if all(checks.values()) else 1)
