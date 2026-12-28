"""K4: is three forced?  -chi(SL(2,Z); V) for V pulled back along sl2 -> g, over a declared menu.
Two independent routes: (A) Brown's orbifold formula over the finite-order classes of SL(2,Z);
(B) Eichler-Shimura: H^1(SL2Z; Sym^n) = M_{n+2} + S_{n+2} (n even >= 2), H^0 = Q for n = 0, odd n -> 0.
numpy only. Run: python3 -I k4_three_menu.py out.json"""
import sys, json, itertools
import numpy as np
from fractions import Fraction as Fr
from collections import Counter

# ---------- sl2 characters: multiset of h-eigenvalues ----------
def sym(n):  # Sym^n of the standard rep
    return Counter({n - 2*k: 1 for k in range(n + 1)})
def add(*cs):
    out = Counter()
    for c in cs:
        for k, v in c.items(): out[k] += v
    return out
def tensor(a, b):
    out = Counter()
    for x, m in a.items():
        for y, n in b.items(): out[x + y] += m * n
    return out
def scale(c, k):
    return Counter({x: v * k for x, v in c.items()})
def decompose(c):
    """multiplicities of Sym^n in an sl2 character"""
    c = Counter({k: v for k, v in c.items() if v})
    assert all(c[k] == c[-k] for k in c), "not symmetric"
    dec = {}
    for n in sorted({k for k in c if k >= 0}, reverse=True):
        m = c[n] - c.get(n + 2, 0)
        assert m >= 0
        if m: dec[n] = m
    return dec

# ---------- route A: Brown / orbifold Euler characteristic ----------
def trace_sym(n, theta):
    if abs(np.sin(theta)) < 1e-12:  # +-1
        return (np.cos(theta) ** n) * (n + 1)
    return np.sin((n + 1) * theta) / np.sin(theta)
def chi_brown_sym(n):
    # classes: +1, -1 (centraliser SL2Z, chi~ = -1/12); S^{+-1} (order 4, 1/4 each);
    # order-3 pair (1/6 each); order-6 pair (1/6 each)
    v = (-1/12) * (trace_sym(n, 0) + trace_sym(n, np.pi)) \
        + (1/4) * 2 * trace_sym(n, np.pi/2) \
        + (1/6) * 2 * trace_sym(n, 2*np.pi/3) \
        + (1/6) * 2 * trace_sym(n, np.pi/3)
    r = round(v)
    assert abs(v - r) < 1e-9, (n, v)
    return r
# ---------- route B: Eichler-Shimura ----------
def dim_M(k):
    if k < 0 or k % 2: return 0
    if k % 12 == 2: return k // 12
    return k // 12 + 1
def dim_S(k):
    if k < 12 or k % 2: return 0
    return dim_M(k) - 1
def minus_chi_ES_sym(n):
    if n == 0: return -1          # H^0 = Q, H^1 = 0
    if n % 2: return 0            # -1 acts by -1: no cohomology
    return dim_M(n + 2) + dim_S(n + 2)

def minus_chi(dec, route):
    f = (lambda n: -chi_brown_sym(n)) if route == "A" else minus_chi_ES_sym
    return sum(m * f(n) for n, m in dec.items())

# ---------- root systems ----------
def cartan(typ, r):
    C = 2 * np.eye(r, dtype=int)
    if typ == "A":
        for i in range(r - 1): C[i, i+1] = C[i+1, i] = -1
    elif typ == "D":
        for i in range(r - 2): C[i, i+1] = C[i+1, i] = -1
        C[r-3, r-1] = C[r-1, r-3] = -1
    elif typ == "E":   # Bourbaki: 1-3-4-5-6(-7-8), 2 attached to 4
        edges = [(0, 2), (2, 3), (3, 4), (1, 3)] + [(i, i+1) for i in range(4, r - 1)]
        for i, j in edges: C[i, j] = C[j, i] = -1
    return C

def orbit(C, hw):
    """Weyl orbit of a weight in Dynkin labels (simply laced, integral)."""
    seen = {tuple(hw)}; stack = [np.array(hw)]
    while stack:
        w = stack.pop()
        for i in range(len(w)):
            if w[i] != 0:
                w2 = w - w[i] * C[i]
                t = tuple(w2)
                if t not in seen: seen.add(t); stack.append(w2)
    return [np.array(t) for t in seen]

def roots(C):
    r = len(C)
    # highest root: orbit of the adjoint highest weight; compute via simple roots' orbit instead
    rts = set()
    for i in range(r):
        for w in orbit(C, C[i]): rts.add(tuple(w))
    return [np.array(t) for t in rts]  # in Dynkin labels

def weights(C, kind, hw=None):
    if kind == "adj": return roots(C) + [np.zeros(len(C), dtype=int)] * len(C)
    return orbit(C, hw)

def to_root_coords(C, w):  # Dynkin labels -> simple-root coefficients
    return np.linalg.solve(C.astype(float), w.astype(float))

def principal_char(C, ws):
    out = Counter()
    for w in ws:
        h = 2 * to_root_coords(C, w).sum()
        hr = int(round(h)); assert abs(h - hr) < 1e-9
        out[hr] += 1
    return out

def levi_char(C, ws, subset):
    """principal sl2 of the Levi with simple roots `subset`: h = 2 rho_L^vee, <mu, 2rho_L> via C^{-1}."""
    if not subset: return Counter({0: len(ws)})
    pos = [r for r in roots(C) if (to_root_coords(C, r) > -1e-9).all()]
    supp = lambda r: {i for i, x in enumerate(to_root_coords(C, r)) if abs(x) > 1e-9}
    posL = [r for r in pos if supp(r) <= set(subset)]
    two_rho = sum(to_root_coords(C, r) for r in posL)  # in root coords
    out = Counter()
    for w in ws:
        h = float(w @ two_rho)  # (mu, beta) = sum_i a_i(mu) c_i(beta) in simply laced normalisation
        hr = int(round(h)); assert abs(h - hr) < 1e-9
        out[hr] += 1
    return out

res = {"menu": [], "checks": {}, "levi_supplement": {}}

# route agreement on Sym^n
agree = all(-chi_brown_sym(n) == minus_chi_ES_sym(n) for n in range(0, 61))
res["checks"]["brown_equals_eichler_shimura_n_le_60"] = agree
res["checks"]["chi_trivial"] = chi_brown_sym(0)

E6, E7, E8 = cartan("E", 6), cartan("E", 7), cartan("E", 8)
D5, A4, A5, A2, A1 = cartan("D", 5), cartan("A", 4), cartan("A", 5), cartan("A", 2), cartan("A", 1)

def fund(r, i):
    v = np.zeros(r, dtype=int); v[i] = 1; return v

def cell(name, ch, dim_expect):
    assert sum(ch.values()) == dim_expect, (name, sum(ch.values()))
    dec = decompose(ch)
    a, b = minus_chi(dec, "A"), minus_chi(dec, "B")
    assert a == b
    res["menu"].append({"cell": name, "dim": dim_expect,
                        "decomposition": {f"Sym{n}": m for n, m in sorted(dec.items(), reverse=True)},
                        "minus_chi": a})
    return ch

# group / rep cells under each group's principal sl2
w27 = weights(E6, "min", fund(6, 0))
cell("E6 27, principal E6", principal_char(E6, w27), 27)
cell("E6 78, principal E6", principal_char(E6, weights(E6, "adj")), 78)
cell("E7 56, principal E7", principal_char(E7, weights(E7, "min", fund(7, 6))), 56)
cell("E8 248, principal E8", principal_char(E8, weights(E8, "adj")), 248)
c16 = principal_char(D5, weights(D5, "min", fund(5, 4)))
c10 = principal_char(D5, weights(D5, "min", fund(5, 0)))
cell("SO(10) 16, principal", c16, 16)
cell("SO(10) 10, principal", c10, 10)
cell("SU(5) 5, principal", principal_char(A4, weights(A4, "min", fund(4, 0))), 5)
cell("SU(5) 10, principal", principal_char(A4, weights(A4, "min", fund(4, 1))), 10)
cell("SU(3) 3, principal", sym(2), 3)
cell("SU(3) 8, principal", principal_char(A2, weights(A2, "adj")), 8)

# the 27 under six sl2 embeddings
triv = lambda d: Counter({0: d})
cell("E6 27 via principal SO(10) (16+10+1)", add(c16, c10, triv(1)), 27)
c6 = principal_char(A5, weights(A5, "min", fund(5, 4)))   # 6bar
c15 = principal_char(A5, weights(A5, "min", fund(5, 1)))  # Lambda^2 6
cell("E6 27 via principal SU(6), SU(2) trivial", add(tensor(c6, triv(2)), c15), 27)
cell("E6 27 via diagonal principal SU(6)xSU(2)", add(tensor(c6, sym(1)), c15), 27)
s3 = sym(2)
cell("E6 27 via diagonal principal trinification", scale(tensor(s3, s3), 3), 27)
cell("E6 27 via minimal A1 (SU(2) factor)", add(tensor(triv(6), sym(1)), triv(15)), 27)

# sanity: principal E6 on 27 is Sym16 + Sym8 + Sym0
res["checks"]["E6_27_principal_is_16_8_0"] = decompose(principal_char(E6, w27)) == {16: 1, 8: 1, 0: 1}

# supplementary (post hoc, labelled; not in the kill criterion): every Levi-principal sl2 of E6 on the 27
seen = {}
for k in range(0, 7):
    for S in itertools.combinations(range(6), k):
        dec = decompose(levi_char(E6, w27, S))
        key = tuple(sorted(dec.items()))
        if key not in seen:
            seen[key] = {"example_levi": list(S), "minus_chi": minus_chi(dec, "A"),
                         "decomposition": {f"Sym{n}": m for n, m in sorted(dec.items(), reverse=True)}}
dist = Counter(v["minus_chi"] for v in seen.values())
res["levi_supplement"] = {"distinct_sl2_classes": len(seen), "distribution_minus_chi": dict(sorted(dist.items())),
                          "classes": list(seen.values())}

vals = [c["minus_chi"] for c in res["menu"]]
res["summary"] = {"cells": len(vals), "cells_equal_3": sum(v == 3 for v in vals),
                  "distribution": dict(sorted(Counter(vals).items()))}
res["verdict_K4b"] = "FORCED" if all(v == 3 for v in vals) else "ALLOWED FROM A MENU"
json.dump(res, open(sys.argv[1], "w"), indent=1)
for c in res["menu"]: print(f'{c["minus_chi"]:>4}  {c["cell"]}  {c["decomposition"]}')
print(res["summary"], res["verdict_K4b"]); print("Levi supplement:", res["levi_supplement"]["distribution_minus_chi"], res["levi_supplement"]["distinct_sl2_classes"])
print(res["checks"])
