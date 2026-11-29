#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0102: an own recomputation of what the claim card defines, sharing nothing with the
producer's code. Derivation only: no value is compared with a measured one.
  E1 the group-ring identity on reduced words C^a sigma C^b and its sector values; the 2-adic orbits, Fix(C), the groups on
     O_2 and O_4; O_5, its charges, its group, and the overlap of the neutral and charged spectra of W_norm; Weil(5, 1) and
     the tensor dims with [26, 23, 23].
  E2 the stated R_{K,1}, R_{K,2}, Q_K: expansions, irreducibility, Newton cubic sums.
  E4 kappa(J_Theta(omega)) and exp(n pi sqrt 3), n = 1, 2, 3, with their brackets.
  (The Clifford-Mackey summands, B_{0,1}^act and the action of Y_1, Y_2 on them are not defined on the card; not computed.)
    python3 relays/claims/banking/q0102_own.py               the decisive run
    python3 relays/claims/banking/q0102_own.py --control     the failing control: X replaced by C^2 sigma C in W_6
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
import re as _re
_print = print
def _stable(s):
    """decisive lines free of machine noise: a number at or below 1e-9 in scientific notation prints as ~0, and a decimal
    with nine or more places as nine significant digits"""
    s = _re.sub(r"(?<![<>=] )-?\d+(?:\.\d+)?e([-+])(\d+)",
                lambda m: "~0" if float(m.group(0)) == 0 or (m.group(1) == "-" and int(m.group(2)) >= 9) else m.group(0), s)
    return _re.sub(r"-?\d+\.\d{9,}", lambda m: "%.9g" % float(m.group(0)), s)
def print(*a, **k):
    if a and isinstance(a[0], str) and a[0].startswith("DECISIVE:"):
        a = (_stable(a[0]),) + a[1:]
    _print(*a, **k)
from collections import Counter, deque
import numpy as np
import sympy as sp
import mpmath as mp
from sympy.combinatorics import Permutation, PermutationGroup

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False

# E1 group ring of Z/3 * Z/2: reduced words as tuples of ("c", a) and ("s",)
def reduce(w):
    out = []
    for t in w:
        if t[0] == "c" and t[1] % 3 == 0:
            continue
        if out and out[-1][0] == t[0]:
            prev = out.pop()
            if t[0] == "c":
                a = (prev[1] + t[1]) % 3
                if a:
                    out.append(("c", a))
            continue                                   # sigma sigma = 1
        out.append(t if t[0] == "s" else ("c", t[1] % 3))
    return tuple(out)
def mul(*ws):
    return reduce(sum((list(w) for w in ws), []))
c = lambda a: (("c", a % 3),) if a % 3 else ()
s = (("s",),)
Rw, Lw = mul(s, c(1)), mul(s, c(2))
Xw = mul(c(2), s, c(1)) if CONTROL else mul(c(1), s, c(1))
inv = lambda w: reduce([("c", -t[1] % 3) if t[0] == "c" else t for t in reversed(w)])
Wp = [Lw, Xw, inv(Rw)]
Wm = [Rw, inv(Lw), inv(Xw)]
inv_ok = inv(Rw) == mul(c(2), s) and inv(Lw) == mul(c(1), s) and inv(Xw) == mul(c(2), s, c(2)) and mul(Rw, inv(Rw)) == ()
lhs = Counter(Wp + Wm)
rhs = Counter({mul(c(a), s, c(b)): 1 for a in range(3) for b in range(3)})
for r in range(3):
    rhs[mul(c(r), s, c(-r))] -= 1
rhs = +rhs
ring_ok = lhs == rhs
w3 = np.exp(2j * np.pi / 3)
def ab(wd):
    a = wd[0][1] if wd[0][0] == "c" else 0
    b = wd[-1][1] if wd[-1][0] == "c" else 0
    assert sum(1 for t in wd if t[0] == "s") == 1
    return a, b
def sector(words, q):
    return complex(sum(w3 ** (q * sum(ab(wd))) for wd in words))
sec = [round(sector(Wp + Wm, q).real / (2 if q == 0 else 1), 9) + 0.0 for q in range(3)]
secpm = [round(sector(Wp, 0).real, 9), round(sector(Wm, 0).real, 9)]

vL = lambda v, n: (v[0], v[2], (v[0] * v[2] - v[1]) % n)
vR = lambda v, n: (v[2], v[1], (v[1] * v[2] - v[0]) % n)
vC = lambda v, n: (v[1], v[2], v[0])
vCi = lambda v, n: (v[2], v[0], v[1])
sig = lambda v, n: vR(vCi(v, n), n)                     # sigma = R C^-1
def orbit(n):
    st = (3 % n,) * 3; seen = {st}; q = deque([st])
    while q:
        v = q.popleft()
        for f in (vL, vR):
            u = f(v, n)
            if u not in seen:
                seen.add(u); q.append(u)
    return sorted(seen)
def group(O, n):
    ix = {v: i for i, v in enumerate(O)}
    return PermutationGroup([Permutation([ix[f(v, n)] for v in O]) for f in (vL, vR)])
two = {}
for n in (2, 4, 8, 16):
    O = orbit(n)
    two[n] = (len(O), sum(1 for v in O if vC(v, n) == v))
grp = {}
for n in (2, 4):
    G = group(orbit(n), n)
    grp[n] = (G.order(), G.is_transitive(), all(g.is_even for g in G.generators))
n = 5; O5 = orbit(5); ix = {v: i for i, v in enumerate(O5)}
def P(f):
    A = np.zeros((40, 40))
    for v in O5:
        A[ix[f(v)], ix[v]] = 1
    return A
PC, Ps = P(lambda v: vC(v, 5)), P(lambda v: sig(v, 5))
consist = np.allclose(P(lambda v: vL(v, 5)), Ps @ PC @ PC) and np.allclose(P(lambda v: vR(v, 5)), Ps @ PC)
def word_op(wd):
    A = np.eye(40)
    for t in wd:
        A = A @ (np.linalg.matrix_power(PC, t[1]) if t[0] == "c" else Ps)
    return A
W6 = sum(word_op(wd) for wd in Wp + Wm)
Pi = [sum(w3 ** (-q * j) * np.linalg.matrix_power(PC, j) for j in range(3)) / 3 for q in range(3)]
def basis(Pq):
    U, sv, _ = np.linalg.svd(Pq)
    return U[:, sv > 0.5]
B = [basis(Pq) for Pq in Pi]
dims5 = [b.shape[1] for b in B]
neu = np.linalg.eigvals(B[0].conj().T @ (0.5 * W6) @ B[0])
chg = np.linalg.eigvals(B[1].conj().T @ W6 @ B[1])
unhalved = sum(1 for x in chg if np.abs(neu - x).min() > 1e-6)
G5 = group(O5, 5)
G5o = G5.order()
z = np.exp(2j * np.pi / 5); j = np.arange(5)
G_5 = np.sum(z ** ((-3 * j * j) % 5))
L5 = np.diag(z ** ((3 * j * j) % 5)); S5 = z ** (np.outer(j, j) % 5) / G_5
S52 = S5 @ S5
Pinv = np.array([[1.0 if (a + b) % 5 == 0 else 0.0 for b in range(5)] for a in range(5)])
C5 = S5.conj().T @ L5.conj().T
def charges(Pr):
    Bq = basis(Pr)
    ev = np.linalg.eigvals(Bq.conj().T @ C5 @ Bq)
    return [sum(1 for e in ev if abs(e - w3 ** q) < 1e-8) for q in range(3)]
ch_p, ch_m = charges((np.eye(5) + S52) / 2), charges((np.eye(5) - S52) / 2)
conv = lambda d, e: [sum(d[a] * e[(q - a) % 3] for a in range(3)) for q in range(3)]
tens = [conv([26, 23, 23], ch_p), conv([26, 23, 23], ch_m)]
weil_ok = abs(G_5 ** 2 - 5) < 1e-12 and np.allclose(S52, Pinv) and abs(np.trace(S52) - 1) < 1e-12 and \
    np.allclose(np.linalg.matrix_power(C5, 3), np.eye(5))
show("E1 W_6 = 9 Pi_0 sigma Pi_0 - sum C^r sigma C^-r on reduced words (inverses as written); W_norm on q = 0, 1, 2 and "
     "Pi_0 W_+- Pi_0 in units of Pi_q sigma Pi_q; (|O_M|, |Fix C|) for M = 2, 4, 8, 16; <v_L, v_R> on O_2, O_4 (order, "
     "transitive, even); O_5: L = sigma C^2, R = sigma C as maps, |O_5|, charges, |<v_L, v_R>| on O_5, charged W_norm roots "
     "off the neutral spectrum (numerical, 1e-6); Weil(5, 1): G^2 = 5, S^2 = P_inv, tr 1, C_5^3 = I; charges on Pi_+, Pi_-; "
     "tensor dims with [26, 23, 23]",
     (bool(inv_ok), bool(ring_ok), sec, secpm, two, grp, bool(consist), len(O5), dims5, G5o, unhalved,
      bool(weil_ok), ch_p, ch_m, tens),
     inv_ok and ring_ok and sec == [3.0, -3.0, -3.0] and secpm == [3.0, 3.0] and
     [two[m][0] for m in (2, 4, 8, 16)] == [4, 4, 16, 64] and all(grp[m] == (12, True, True) for m in grp) and consist and
     len(O5) == 40 and dims5 == [14, 13, 13] and unhalved == 13 and weil_ok and ch_p == [1, 1, 1] and ch_m == [0, 1, 1]
     and tens == [[72, 72, 72], [46, 49, 49]])

# E2 arithmetic on the stated polynomials
x = sp.symbols("x")
RK1 = sp.Poly(x ** 2 * (x - 81) * (x ** 2 + 81 * x - 2187), x)
RK2 = sp.Poly(x * (x ** 2 - 1458) ** 2, x)
QK = sp.Poly(x ** 6 - 6318 * x ** 4 + 34263 * x ** 3 + 3700404 * x ** 2 - 30114990 * x - 167935356, x)
def p3(poly):
    a = poly.all_coeffs(); n_ = poly.degree()
    a += [0] * 4
    e1, e2, e3 = -a[1], a[2], -a[3]
    return e1 ** 3 - 3 * e1 * e2 + 3 * e3
QKm = sp.Poly(QK.as_expr().subs(x, -x), x)
irr = len(sp.factor_list(QK.as_expr())[1]) == 1 and sp.factor_list(QK.as_expr())[1][0][1] == 1
show("E2 (the card's stated polynomials) R_{K,1}, R_{K,2} coefficients; Newton cubic sums of their roots; Q_K irreducible over Q; "
     "cubic sums of Q_K(x)^3 and Q_K(-x)^3 and their total",
     (RK1.all_coeffs(), RK2.all_coeffs(), int(p3(RK1)), int(p3(RK2)), irr, int(3 * p3(QK)), int(3 * p3(QKm)),
      int(3 * p3(QK) + 3 * p3(QKm))),
     RK1.all_coeffs() == [1, 0, -8748, 177147, 0, 0] and RK2.all_coeffs() == [1, 0, -2916, 0, 2125764, 0] and
     p3(RK1) == -531441 and p3(RK2) == 0 and irr and 3 * p3(QK) + 3 * p3(QKm) == 0)

# E4
mp.mp.dps = 50
om = (-1 + mp.sqrt(3) * 1j) / 2
u = mp.exp(mp.pi * 1j * om / 3)
J = mp.matrix(3, 3)
for m in range(3):
    for r in range(3):
        J[m, r] = mp.fsum(mp.mpf(k) ** r * u ** (k * k) for k in range(-40, 41) if k % 3 == m)
sv = sorted([abs(t) for t in mp.svd_c(J, compute_uv=False)])
kap = sv[-1] / sv[0]
br = lambda v, sc: [int(mp.floor(v * sc)), int(mp.floor(v * sc)) + 1]
nome = [br(mp.exp(k * mp.pi * mp.sqrt(3)), 1) for k in (1, 2, 3)]
show("E4 kappa(J_Theta(omega)): its 10^6 bracket and kappa < 3; exp(n pi sqrt 3) = |q_mod(omega)|^-n brackets, n = 1, 2, 3 "
     "(kappa(Y_a|_q) not computed: Y_a acts on the undefined B_{0,1}^act)",
     (br(kap, 10 ** 6), bool(kap < 3), nome),
     br(kap, 10 ** 6) == [2423250, 2423251] and kap < 3 and nome == [[230, 231], [53252, 53253], [12288743, 12288744]])
sys.exit(0 if not CONTROL else (1 if not ok else 0))
