#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): what card Q0022 lets a banking seat recompute: its V1 (SM-R384's lines) and its V3 (SM-R635's
H^1 of ad Q_8, as in my Q0034 code, written out here, not loaded). sympy and the standard library, exact.

    python3 relays/claims/banking/code/sm2_Q0022_v1v3.py            # V1 and V3
    python3 relays/claims/banking/code/sm2_Q0022_v1v3.py --control  # P = I in phi* and u = 1 in V1: both must fail
"""
import itertools, sys
from fractions import Fraction as Fr
from math import gcd
import sympy as sp

CONTROL = "--control" in sys.argv
# ---------------- V1: the lines
def lines(n_max):
    out = {}
    for N in range(1, n_max + 1):
        for A in range(N):
            for B in range(N):
                if gcd(gcd(A, B), N) != 1 and not (N == 1): continue
                v = (Fr(A, N), Fr(B, N)); w = ((-v[0]) % 1, (-v[1]) % 1)
                key = min(v, w)
                if key not in out: out[key] = N
    return out
L12 = lines(12)
ordn = lambda v: max(1, (v[0].denominator * v[1].denominator) // gcd(v[0].denominator, v[1].denominator))
assert all(ordn(v) == n for v, n in L12.items())
o10 = [v for v, n in L12.items() if n == 10]
norm = lambda v: min((v[0] % 1, v[1] % 1), ((-v[0]) % 1, (-v[1]) % 1))
K = {norm((Fr(2, 5), Fr(k, 10))) for k in (1, 3, 5, 7, 9)}
T = lambda v: norm((v[0], v[1] - v[0]))
orbitT = {next(iter(K))}; fr = list(orbitT)
while fr:
    nx = []
    for v in fr:
        for w in (T(v), norm((-v[0], -v[1]))):
            if w not in orbitT: orbitT.add(w); nx.append(w)
    fr = nx
u = 1 if CONTROL else 3
Kp = {norm((u * a, u * b)) for a, b in K}
closure = {norm((t * a, t * b)) for a, b in K for t in (1, 3, 7, 9)}
lvl = next(N for N in range(5, 200, 5) if not any((-3 - 2 * lam) % N == 0 and (6 - lam) % N == 0 for lam in range(N)))
Pi = {v for v in o10 if norm(((3 * v[0]) % 1, 0))[0] in (Fr(1, 5), Fr(4, 5)) or (3 * v[0]) % 1 in (Fr(1, 5), Fr(4, 5))}
Pinv = {v for v in o10 if ((3 * v[0]) % 1) * 5 % 1 == 0 and (3 * v[0]) % 1 != 0}
v1 = (len(L12), len(o10), len(K), orbitT == K, Kp == {norm((Fr(1, 5), Fr(k, 10))) for k in (1, 3, 5, 7, 9)}, len(closure), lvl, Pi == K, len(Pinv))
print("DECISIVE: V1: lines of order <= 12: %d; of order 10: %d; |K| = %d; K one <T, -I>-cusp: %s; 3K = K': %s; unit closure %d; "
      "least_level %d; Pi = K: %s; |Pi_inv| = %d" % v1)
# ---------------- V3: H^1 of ad Q_8 (my Q0034 code)

def qm(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return (a0*b0 - a1*b1 - a2*b2 - a3*b3, a0*b1 + a1*b0 + a2*b3 - a3*b2,
            a0*b2 - a1*b3 + a2*b0 + a3*b1, a0*b3 + a1*b2 - a2*b1 + a3*b0)
def qc(a): return (a[0], -a[1], -a[2], -a[3])
def qinv(a):
    a = tuple(sp.sympify(x) for x in a)
    n = sp.simplify(sum(x * x for x in a)); return tuple(sp.simplify(x / n) for x in qc(a))
ONE, I, J, K = [tuple(sp.Integer(x) for x in t) for t in ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))]
def Ad(q):
    qi = qinv(q)
    cols = [qm(qm(q, e), qi)[1:] for e in (I, J, K)]
    return sp.Matrix(3, 3, lambda r, c: sp.nsimplify(cols[c][r]))
rho = {"a": I, "b": J}
def word_rho(w, rh):
    out = ONE
    for ch in w: out = qm(out, rh[ch] if ch.islower() else qinv(rh[ch.lower()]))
    return out
def cocycle_eval(w, ua, ub, rh=rho):
    """u(w) for the cocycle with u(a) = ua, u(b) = ub (3-vectors), by the cocycle rule"""
    u = sp.zeros(3, 1); pref = ONE
    for ch in w:
        g = rh[ch.lower()]
        val = (ua if ch.lower() == "a" else ub)
        if ch.isupper(): val = -Ad(qinv(g)) * val; g = qinv(g)
        u = u + Ad(pref) * val; pref = qm(pref, g)
    return u
c = "abAB"
assert word_rho(c, rho) == (-1, 0, 0, 0)
X = sp.symbols("x0:6"); ua = sp.Matrix(X[:3]); ub = sp.Matrix(X[3:])
uc = cocycle_eval(c, ua, ub)
Mc = sp.Matrix([[sp.diff(uc[i], x) for x in X] for i in range(3)])          # u -> u(c), 3 x 6
Bm = sp.Matrix.vstack(Ad(rho["a"]) - sp.eye(3), Ad(rho["b"]) - sp.eye(3))   # v -> ((Ad a - 1)v, (Ad b - 1)v), 6 x 3
H0 = 3 - Bm.rank(); dB = Bm.rank()
closed = 6 - Mc.rank() - dB
free = 6 - dB
AdC = Ad(word_rho(c, rho)); held_target = AdC - sp.eye(3)
held = (sp.Matrix.hstack(Mc, -held_target).nullspace().__len__() - (3 - held_target.rank())) - dB
print("   H^0 = %d; H^1 closed torus %d, boundary free %d, boundary held %d" % (H0, closed, free, held))
# the lines: trivial coefficients
la, lb = sp.symbols("la lb"); lines_uc = sp.simplify(la + lb - la - lb)
# the family and its tangent cocycles
s1, s2, s3 = sp.symbols("s1 s2 s3")
ex = lambda s, Xq: tuple(sp.cos(s) * o + sp.sin(s) * x for o, x in zip(ONE, Xq))
A = qm(qm(I, ex(s1, I)), ex(s3, K)); B = qm(J, ex(s2, J))
rs = {"a": A, "b": B}
cq = word_rho(c, rs)
kappa = sp.simplify(2 * cq[0])
at0 = {s1: 0, s2: 0, s3: 0}
Hess = sp.hessian(kappa, (s1, s2, s3)).subs(at0)
pd = all(m > 0 for m in [Hess[:k, :k].det() for k in (1, 2, 3)])
tang = []
for s in (s1, s2, s3):
    cols = []
    for g in ("a", "b"):
        d = [sp.diff(x, s).subs(at0) for x in rs[g]]
        t = qm(tuple(d), qinv(tuple(x.subs(at0) for x in rs[g])))
        cols.append(sp.Matrix(t[1:]))
    tang.append(cols)
restr = sp.Matrix.hstack(*[cocycle_eval(c, ta, tb) for ta, tb in tang])
tvec = sp.Matrix.hstack(*[sp.Matrix.vstack(ta, tb) for ta, tb in tang])
indep = sp.Matrix.hstack(tvec, Bm).rank() - dB
print("DECISIVE: H^1 dimensions 0/3/0 (closed, free, held): %s; the lines' restriction to the boundary 0: %s"
      % ((closed, free, held) == (0, 3, 0), lines_uc == 0))
print("DECISIVE: the family's three directions span H^1 (rank %d mod B^1), their restriction to the boundary has rank %d; "
      "kappa(0) = %s, its Hessian at 0 %s, positive definite %s" % (indep, restr.rank(), kappa.subs(at0), list(Hess), pd))
# the monodromy phi: a -> ab, b -> bab
phi = {"a": "ab", "b": "bab"}
rho_phi = {g: word_rho(w, rho) for g, w in phi.items()}
Ps = []
for perm in itertools.permutations(range(3)):
    for sg in itertools.product((1, -1), repeat=3):
        P = sp.zeros(3, 3)
        for r_, c_ in enumerate(perm): P[r_, c_] = sg[r_]
        if P.det() != 1: continue
        if all(P * Ad(rho_phi[g]) * P.T == Ad(rho[g]) for g in ("a", "b")): Ps.append(P)
if CONTROL: Ps = [sp.eye(3)]
kers, cps = [], []
for P in Ps:
    cols = []
    for x in X:
        e = [1 if y == x else 0 for y in X]
        e_a, e_b = sp.Matrix(e[:3]), sp.Matrix(e[3:])
        cols.append(sp.Matrix.vstack(P * cocycle_eval(phi["a"], e_a, e_b), P * cocycle_eval(phi["b"], e_a, e_b)))
    Phi = sp.Matrix.hstack(*cols)
    sol = sp.Matrix.hstack(Phi - sp.eye(6), -Bm).nullspace()
    kers.append(len(sol) - dB)
    # the characteristic polynomial of phi* on H^1: phi* on a complement of B^1 in R^6, modulo B^1
    comp = [sp.Matrix([1 if i == j else 0 for i in range(6)]) for j in range(6)]
    basis = sp.Matrix.hstack(Bm, *comp)
    keep = [Bm.shape[1] + j for j in range(6) if sp.Matrix.hstack(Bm, *[basis[:, k] for k in range(Bm.shape[1], Bm.shape[1] + j + 1)]).rank() > sp.Matrix.hstack(Bm, *[basis[:, k] for k in range(Bm.shape[1], Bm.shape[1] + j)]).rank()]
    Q = sp.Matrix.hstack(Bm, *[basis[:, k] for k in keep])          # columns: B^1, then a complement
    Mq = Q.inv() * Phi * Q
    cps.append(sp.factor(Mq[dB:, dB:].charpoly(sp.Symbol("t")).as_expr()))
print("   intertwiners P in SO(3) (signed permutations): %d; dim ker(phi* - 1) on H^1 for each: %s" % (len(Ps), kers))
print("DECISIVE: dim H^1(m004; ad) = dim ker(phi* - 1) = %s" % sorted(set(kers)))
print("   the characteristic polynomial of phi* on H^1, for each P: %s" % cps)
ok3 = (closed, free, held) == (0, 3, 0) and lines_uc == 0 and indep == 3 and restr.rank() == 3 and pd and \
      kappa.subs(at0) == -2 and set(kers) == {1}
t = sp.Symbol("t")
cp_ok = all(sp.expand(c - (t ** 3 - 1)) == 0 for c in cps)
print("DECISIVE: V3: 0/3/0, restriction rank 3, lines 0, Hessian 8 I, dim ker(phi* - 1) = 1 for every P: %s; charpoly t^3 - 1 "
      "for every P: %s" % (ok3, cp_ok))
print("NOT COMPUTED: V2 (the E_6 identification of chi, psi, Y and the fields, by reference to B1303); V1's 0/14 rules (not listed)")
ok = v1 == (266, 36, 5, True, True, 10, 10, True, 10) and ok3 and cp_ok and not CONTROL
print("RESULT: V1 and V3 %s; the card is not decidable as filed" % ("hold" if ok else "do not come out"))
sys.exit(0 if ok else 1)
