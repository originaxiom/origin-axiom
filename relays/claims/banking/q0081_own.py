#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0081: an own recomputation from the card's definitions, sharing nothing with the
producer's code (the O_81 group and O_243 closure code is this seat's own from Q0064).
  G O_81, |G_81|, the torus <L^2, R^2>, L^18 (3,3,3); the honeycomb map (par, a, b) -> L^(2a) R^(2b) r_par: bijective, and
    the four transition rules exactly.
  B M_10, M_01(phi) as written: det(mu I - M_01 M_10) symbolically (t = e^(i phi)) against (mu - 1)^2 (mu^2 - (1 + 4 cos
    phi) mu + 4)^2; sqrt(max |mu|) at phi = pi/9. The six wavevectors' parity under (a, b) -> (a + 9, b + 9). Whether
    1.915298165 is an eigenvalue modulus of L + R on O_81.
  Q V_3 mod 3 on {1, 2}^3; O_243's classes under the normal closure of (LR)^3 and (R^-1 L)^3; L + R on the omega-twisted
    functions of the dilation-28 cosets: its largest singular value and eigenvalue modulus.
  M S_2, S_cov, the rotation average, the neutral-to-charged ratio (sympy); real circulants' q = 1, 2 moduli; H_chiral at
    (3,3,3) and its C-sector eigenvalues (sympy).
    python3 relays/claims/banking/q0081_own.py                  the decisive run
    python3 relays/claims/banking/q0081_own.py --plant-weight   the failing control: M_01's first weight exp(+i phi q_1),
                                                                which must take the determinant off the formula
Exit 0 when every recomputed value comes out as this seat's verdict states; 1 otherwise."""
import sys
import re as _re
_print = print
def _stable(s):
    """decisive lines free of machine noise: a number at or below 1e-9 in scientific notation prints as ~0, and a decimal
    with nine or more places as nine significant digits (M71 point 4)"""
    s = _re.sub(r"(?<![<>=] )-?\d+(?:\.\d+)?e([-+])(\d+)",
                lambda m: "~0" if float(m.group(0)) == 0 or (m.group(1) == "-" and int(m.group(2)) >= 9) else m.group(0), s)
    return _re.sub(r"-?\d+\.\d{9,}", lambda m: "%.9g" % float(m.group(0)), s)
def print(*a, **k):
    if a and isinstance(a[0], str) and a[0].startswith("DECISIVE:"):
        a = (_stable(a[0]),) + a[1:]
    _print(*a, **k)
from collections import deque, Counter
import numpy as np
import sympy as sp

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-weight"]):
    print("usage: no argument, or --plant-weight"); sys.exit(2)
PLANT = ARGS == ["--plant-weight"]
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False

def mv(n):
    return dict(L=lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n), R=lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n),
                Li=lambda v: (v[0], (v[0] * v[1] - v[2]) % n, v[1]), Ri=lambda v: ((v[0] * v[1] - v[2]) % n, v[1], v[0]))
def orbit(n):
    m = mv(n); seen = {(3, 3, 3)}; q = deque([(3, 3, 3)])
    while q:
        v = q.popleft()
        for f in m.values():
            u = f(v)
            if u not in seen:
                seen.add(u); q.append(u)
    return sorted(seen)
comp = lambda a, b: tuple(a[b[i]] for i in range(len(a)))
def inverse(p):
    out = [0] * len(p)
    for i, v in enumerate(p):
        out[v] = i
    return tuple(out)

# G
n = 81
O = orbit(n); ix = {v: i for i, v in enumerate(O)}; m = mv(n)
pL = tuple(ix[m["L"](v)] for v in O); pR = tuple(ix[m["R"](v)] for v in O)
def gen(gens):
    e = tuple(range(len(O))); seen = {e}; q = deque([e])
    while q:
        a = q.popleft()
        for g in gens:
            b = comp(g, a)
            if b not in seen:
                seen.add(b); q.append(b)
    return seen
G = gen([pL, pR])
L2, R2 = comp(pL, pL), comp(pR, pR)
T = gen([L2, R2])
abelian = comp(L2, R2) == comp(R2, L2)
normal = all(comp(comp(g, t), inverse(g)) in T for g in (pL, pR) for t in (L2, R2))
v18 = (3, 3, 3)
for _ in range(18):
    v18 = m["L"](v18)
def apply(f, v, e):
    for _ in range(e):
        v = f(v)
    return v
r = [(3, 3, 3), m["L"]((3, 3, 3))]
phi_map = {}
for par in (0, 1):
    for a in range(18):
        for b in range(18):
            phi_map[(par, a, b)] = apply(m["L"], apply(m["R"], r[par], 2 * b), 2 * a)
bij = len(set(phi_map.values())) == 648 and set(phi_map.values()) == set(O)
rules = all(m["L"](phi_map[(0, a, b)]) == phi_map[(1, (a + b) % 18, (-b) % 18)] and
            m["R"](phi_map[(0, a, b)]) == phi_map[(1, (-a) % 18, (a + b) % 18)] and
            m["L"](phi_map[(1, a, b)]) == phi_map[(0, (a + b + 1) % 18, (-b) % 18)] and
            m["R"](phi_map[(1, a, b)]) == phi_map[(0, (-a) % 18, (a + b + 1) % 18)] for a in range(18) for b in range(18))
show("G O_81 points; |G_81|; |<L^2, R^2>|, abelian, normal; L^18 (3,3,3) mod 81; the honeycomb map a bijection onto O_81; "
     "the four transition rules", (len(O), len(G), len(T), abelian, normal, v18, bij, rules),
     len(O) == 648 and len(G) == 1944 and len(T) == 324 and abelian and normal and v18 == (3, 78, 78) and bij and rules)

# B
ks = [(1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1)]
t, mu = sp.symbols("t mu")
def ex(k):            # exp(-i phi k) with t = exp(i phi)
    return t ** (-k)
M10 = sp.zeros(6, 6); M01 = sp.zeros(6, 6)
for j, (q1, q2) in enumerate(ks):
    qL, qR = (q1, q1 - q2), (q2 - q1, q2)
    M10[ks.index(qL), j] += 1; M10[ks.index(qR), j] += 1
    M01[ks.index(qL), j] += (t ** q1 if PLANT else ex(q1)); M01[ks.index(qR), j] += ex(q2)
W2 = M01 * M10
det = sp.factor(sp.simplify((mu * sp.eye(6) - W2).det()))
target = (mu - 1) ** 2 * (mu ** 2 - (1 + 2 * (t + 1 / t)) * mu + 4) ** 2
same = sp.simplify(det - target) == 0
w9 = (1 + 4 * np.cos(np.pi / 9)) / 2
lam = float(np.sqrt(w9 + np.sqrt(w9 * w9 - 4)))
Wn = np.array(W2.subs(t, sp.exp(sp.I * sp.pi / 9)).evalf(), dtype=complex)
lam_num = float(np.sqrt(np.abs(np.linalg.eigvals(Wn)).max()))
show("B det(mu I - W_+^2(phi)) equal to (mu - 1)^2 (mu^2 - (1 + 4 cos phi) mu + 4)^2 symbolically; sqrt(w_9 + sqrt(w_9^2 - 4)); "
     "sqrt(max |mu|) of the shell at phi = pi/9", (same, "%.9f" % lam, "%.9f" % lam_num),
     same and abs(lam - 1.915298165) < 1e-9 and abs(lam_num - lam) < 1e-9)
parity = [(-1) ** (q1 + q2) for q1, q2 in ks]
N = len(O)
LR = np.zeros((N, N))
for u in O:
    LR[ix[m["L"](u)], ix[u]] += 1; LR[ix[m["R"](u)], ix[u]] += 1
ev = np.linalg.eigvals(LR)
close = float(np.min(np.abs(np.abs(ev) - lam)))
show("B the six wavevectors' sign under (a, b) -> (a + 9, b + 9) (the card calls all six odd); odd ones; L + R on O_81: the eigenvalue modulus nearest "
     "1.915298165 and its distance; the largest modulus", (parity, parity.count(-1), "%.9f" % float(np.abs(ev)[np.argmin(np.abs(np.abs(ev) - lam))]),
     "%.1e" % close, "%.6f" % float(np.abs(ev).max())),
     parity.count(-1) == 4 and close < 1e-8)

# Q
V3 = [(a * (c * c - b * b), b * (a * a - c * c), c * (b * b - a * a)) for a in (1, 2) for b in (1, 2) for c in (1, 2)]
V3ok = all(x % 3 == 0 for v in V3 for x in v)
O3 = orbit(243); m3 = mv(243); i3 = {u: i for i, u in enumerate(O3)}
p3 = {k: tuple(i3[m3[k](u)] for u in O3) for k in ("L", "R")}
lr = comp(p3["L"], p3["R"]); lr3 = comp(lr, comp(lr, lr))
rl = comp(inverse(p3["R"]), p3["L"]); rl3 = comp(rl, comp(rl, rl))
conj, front = {lr3, rl3}, [lr3, rl3]
while front:
    nxt = []
    for h in front:
        for g in (p3["L"], p3["R"]):
            k = comp(comp(g, h), inverse(g))
            if k not in conj:
                conj.add(k); nxt.append(k)
    front = nxt
par_ = list(range(len(O3)))
def fnd(a):
    while par_[a] != a:
        par_[a] = par_[par_[a]]; a = par_[a]
    return a
for g in conj:
    for i in range(len(O3)):
        a, b = fnd(i), fnd(g[i])
        if a != b:
            par_[a] = b
classes = len({fnd(i) for i in range(len(O3))})
dil = lambda v: tuple((28 * c) % 243 for c in v)
on = all(dil(v) in i3 for v in O3)
commute = all(dil(m3["L"](v)) == m3["L"](dil(v)) and dil(m3["R"](v)) == m3["R"](dil(v)) for v in O3)
rep, cos = {}, []
for v in O3:
    if v in rep:
        continue
    c3_ = [v, dil(v), dil(dil(v))]
    for j, u in enumerate(c3_):
        rep[u] = (len(cos), j)
    cos.append(c3_)
om = np.exp(2j * np.pi / 3)
rates = {}
for qq in (1, 2):
    A = np.zeros((len(cos), len(cos)), dtype=complex)
    for c, c3_ in enumerate(cos):
        # basis f_c = sum_j om^(-qq j) delta_{28^j v_c}; (L + R) f_c = sum_j om^(-qq j) delta_{g 28^j v_c}
        for f in (m3["L"], m3["R"]):
            d, j2 = rep[f(c3_[0])]
            A[d, c] += om ** (qq * j2) if False else om ** (-qq * 0) * om ** (qq * j2)
    sv = np.linalg.svd(A, compute_uv=False).max()
    evm = np.abs(np.linalg.eigvals(A)).max()
    rates[qq] = ("%.7f" % sv, "%.7f" % evm)
show("Q V_3 = 0 mod 3 on {1, 2}^3; O_243 classes under the normal closure of (LR)^3 and (R^-1 L)^3; dilation by 28 on O_243 "
     "and commuting with L, R; cosets; L + R on the omega^q-twisted functions, q = 1, 2: (largest singular value, largest "
     "eigenvalue modulus)", (V3ok, classes, on and commute, len(cos), rates),
     V3ok and classes == 648 and on and commute and len(cos) == 1944)

# M
x, y, z, s = sp.symbols("x y z s", real=True)
Cp = sp.Matrix([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
def S2(p):
    X_, Y_, Z_ = p
    return sp.Matrix([[1, 0, 1], [0, 1, 1], [Z_ - 1, Z_ - 1, X_ + Y_]])
def Scov(p):
    return sum((Cp ** k * S2(p) * Cp ** (-k) for k in range(3)), sp.zeros(3, 3))
Aavg = (Scov((x, y, z)) + Scov((y, z, x)) + Scov((z, x, y))) / 3
wq = sp.exp(2 * sp.pi * sp.I / 3)
F = sp.Matrix(3, 3, lambda a, b: wq ** (a * b)) / sp.sqrt(3)
D = (F.H * Aavg * F).applyfunc(lambda e: sp.simplify(sp.expand_complex(sp.expand(e))))
neutral, charged = sp.simplify(D[0, 0]), sp.simplify(D[1, 1])
ratio = sp.simplify((neutral / charged).subs(z, s - x - y))
offdiag = all(sp.simplify(D[a, b]) == 0 for a in range(3) for b in range(3) if a != b)
rng = np.random.default_rng(81)
Cn = np.array(Cp, dtype=float)
Fn = np.array(F.evalf(), dtype=complex)
split = 0.0
for _ in range(5):
    Mr = rng.normal(size=(3, 3))
    circ = sum(np.linalg.matrix_power(Cn, k) @ Mr @ np.linalg.matrix_power(Cn, -k) for k in range(3))
    Dn = Fn.conj().T @ circ @ Fn
    split = max(split, abs(abs(Dn[1, 1]) - abs(Dn[2, 2])))
JL = sp.Matrix([[1, 0, 0], [0, 0, 1], [3, -1, 3]]); JR = sp.Matrix([[0, 0, 1], [0, 1, 0], [-1, 3, 3]])
K = JL + sp.I * JR
H = sum((Cp ** k * K * K.H * Cp ** (-k) for k in range(3)), sp.zeros(3, 3))
DH = (F.H * H * F).applyfunc(lambda e: sp.simplify(sp.expand_complex(sp.expand(e))))
hv = [sp.nsimplify(sp.simplify(DH[i, i])) for i in range(3)]
show("M the rotation-averaged S_cov diagonal in C's Fourier basis; neutral / charged in s = x + y + z; its limit; real "
     "circulants' largest |q = 1| - |q = 2| over 5 draws; H_chiral at (3,3,3): its C-sector eigenvalues",
     (offdiag, str(ratio), str(sp.limit(ratio, s, sp.oo)), "%.1e" % split, [str(h) for h in hv]),
     offdiag and sp.simplify(ratio - (4 * s + 6) / (s + 6)) == 0 and split < 1e-12 and
     sorted(hv, key=lambda e: float(e)) == sorted([sp.Integer(66), 30 + 7 * sp.sqrt(3), 30 - 7 * sp.sqrt(3)], key=lambda e: float(e)))
sys.exit(0 if ok else 1)
