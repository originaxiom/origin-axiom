#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0103 (the refiling of Q0028). The cusp shears and systoles on P^1(F_p); mirror pairing and golden kernels
of W_{6,omega} on Vecs(p), Rays(p), P^1(F_p) for p in {2..23}; the Jacobian at (3,3,3); the diagonal bundle O_27 x Leg(5) and its unpaired
roots; the two SOS identities on the Bloch sphere of E_{phi^2}. numpy, sympy, the standard library.

    python3 relays/claims/banking/code/sm2_Q0103_twocounts.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0103_twocounts.py --control  # Legendre signs dropped on Leg(5) (plain line permutations): the unpaired roots must move
"""
import cmath, math, sys
from collections import Counter
import numpy as np
CONTROL = "--control" in sys.argv
ok = {}
om = cmath.exp(2j * math.pi / 3)
mm = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
inv = lambda A: ((A[1][1], -A[0][1]), (-A[1][0], A[0][0]))
L, R = ((1, 1), (0, 1)), ((1, 0), (1, 1))
Cw = mm(L, inv(R)); C3 = ((0, -1), (1, -1)); tau = ((0, 1), (1, 0))
P1, P2, P3 = L, mm(mm(Cw, L), inv(Cw)), mm(mm(mm(Cw, Cw), L), inv(mm(Cw, Cw)))
shears = P2 == inv(R) and P3 == ((0, 1), (-1, 2)) and C3 == mm(mm(mm(Cw, Cw), Cw), Cw) and mm(mm(Cw, Cw), Cw) == ((-1, 0), (0, -1))
U1 = mm(L, R); U2 = mm(mm(Cw, U1), inv(Cw)); U3 = mm(mm(mm(Cw, Cw), U1), inv(mm(Cw, Cw)))
app = lambda M, v, p: ((M[0][0] * v[0] + M[0][1] * v[1]) % p, (M[1][0] * v[0] + M[1][1] * v[1]) % p)
def P1F(p):
    reps = [(1, 0), (0, 1)] + [(1, b) for b in range(1, p)]
    def norm(v):
        if v[0] % p: inv_ = pow(v[0], -1, p); return (1, v[1] * inv_ % p)
        return (0, 1)
    return reps, norm
fix_ok = True; trip, exact = [], []
for p in (2, 3, 5, 7, 11, 13, 17, 19, 23):
    reps, norm = P1F(p)
    Tc = {(1, 0), (0, 1), (1, 1)}
    fix_ok &= norm(app(P1, (1, 0), p)) == (1, 0) and norm(app(P2, (0, 1), p)) == (0, 1) and norm(app(P3, (1, 1), p)) == (1, 1)
    Rp = [r for r in reps if r not in Tc]
    if len(Rp) == 3 and {norm(app(Cw, Rp[0], p)), norm(app(Cw, norm(app(Cw, Rp[0], p)), p))} | {Rp[0]} == set(Rp): trip.append(p)
    I2 = ((1, 0), (0, 1))
    def parab(U):
        Um = tuple(tuple(x % p for x in r) for r in U)
        if Um in (tuple(tuple(x % p for x in r) for r in I2), tuple(tuple((-x) % p for x in r) for r in I2)): return False
        for s in (1, -1):
            D = tuple(tuple((U[i][j] + s * (i == j)) for j in range(2)) for i in range(2))
            if all(x % p == 0 for r in mm(D, D) for x in r): return True
        return False
    if all(parab(U) for U in (U1, U2, U3)):
        fixed = set()
        for U in (U1, U2, U3):
            f = [r for r in reps if norm(app(U, r, p)) == r]
            if len(f) != 1: break
            fixed |= set(f)
        else:
            if fixed == set(Rp): exact.append(p)
# the 3 x 3 Jacobian of W_{6,tr} at (3,3,3)
dL = np.array([[1, 0, 0], [0, 0, 1], [3, -1, 3]], float); dR = np.array([[0, 0, 1], [0, 1, 0], [-1, 3, 3]], float)
Pc = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]], float)
Wj = sum(np.linalg.matrix_power(Pc, j) @ (dL + dR) @ np.linalg.matrix_power(Pc, -j) for j in range(3))
jac = sorted(np.round(np.linalg.eigvals(Wj).real, 9), reverse=True)
print("DECISIVE: shears and C_omega relations %s, each shear fixes its cusp line for p in 2..23 %s; one C_omega-triplet R_p at p in %s; "
      "parabolic systoles matching R_p exactly at p in %s; Jacobian eigenvalues of W_{6,tr} at (3,3,3) %s" % (shears, fix_ok, trip, exact, jac))
ok["shears"] = shears and fix_ok and trip == [5] and exact == [5] and jac == [14, 5, 5]
# W_{6,omega} on Vecs, Rays, P^1
def space(p, kind):
    V = [(a, b) for a in range(p) for b in range(p) if (a, b) != (0, 0)]
    if kind == "vecs": key = lambda v: v
    elif kind == "rays": key = lambda v: min(v, ((-v[0]) % p, (-v[1]) % p))
    else:
        def key(v):
            return min(((s * v[0]) % p, (s * v[1]) % p) for s in range(1, p))
    pts = sorted({key(v) for v in V}); ix = {v: i for i, v in enumerate(pts)}
    perm = lambda M: np.array([ix[key(app(M, v, p))] for v in pts])
    return pts, perm
def W6(perm, n):
    A = np.zeros((n, n))
    gs = []
    Cp = [((1, 0), (0, 1)), Cw, mm(Cw, Cw)]
    for j in range(3):
        for M in (L, R):
            gs.append(mm(mm(Cp[j], M), inv(Cp[j])))
    for g in gs:
        pg = perm(g); A[pg, np.arange(n)] += 1
    return A
pair_ok = True; gold = {}
phi2 = (3 + 5 ** 0.5) / 2
for p in (2, 3, 5, 7, 11, 13, 17, 19, 23):
    for kind in ("vecs", "rays", "p1"):
        pts, perm = space(p, kind); n = len(pts)
        A = W6(perm, n); pc = perm(C3)
        Cm = np.zeros((n, n)); Cm[pc, np.arange(n)] = 1
        ce, cv = np.linalg.eig(Cm)
        spec = {}
        for q in (1, 2):
            idx = [i for i in range(n) if abs(ce[i] - om ** q) < 1e-6]
            if not idx: spec[q] = np.array([]); continue
            Q, _ = np.linalg.qr(cv[:, idx]); H = Q.conj().T @ A @ Q
            spec[q] = np.sort_complex(np.linalg.eigvals(H))
        pair_ok &= len(spec[1]) == len(spec[2]) and (len(spec[1]) == 0 or np.allclose(np.sort_complex(spec[1]), np.sort_complex(spec[2].conj()), atol=1e-6)
                                                    or np.allclose(spec[1], spec[2], atol=1e-6))
        Mg = A @ A - 3 * A + np.eye(n)
        gold[(p, kind)] = n - np.linalg.matrix_rank(Mg, tol=1e-8)
golden = [p for p in (2, 3, 5, 7, 11, 13, 17, 19, 23) if gold[(p, "vecs")] > 0]
pure = [p for p in (2, 3, 5, 7, 11, 13, 17, 19, 23) if gold[(p, "p1")] == 0 and gold[(p, "rays")] > 0]
print("DECISIVE: mirror charged pairing on Vecs, Rays, P^1 for p in 2..23: %s; golden primes (kernel of W^2 - 3W + I on Vecs) %s; pure-cover "
      "golden primes (zero on P^1, nonzero on Rays) %s" % (pair_ok, golden, pure))
ok["golden"] = pair_ok and pure == [5]
# Leg(5) and the bundle O_27 x Leg(5)
p = 5
lines = [(1, 0), (0, 1), (1, 1), (1, 2), (1, 3), (1, 4)]
leg = lambda s: 1 if s % 5 in (1, 4) else -1                    # the Legendre symbol (s/5)
def legmat(M):
    out = np.zeros((6, 6))
    for i, l in enumerate(lines):
        v = app(M, l, 5)
        for j, m in enumerate(lines):
            for s in range(1, 5):
                if ((s * m[0]) % 5, (s * m[1]) % 5) == v: out[j, i] = 1 if CONTROL else leg(s)
    return out
def orbit27():
    N = 27
    f = (lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N),
         lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]), lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0]))
    O = {(3, 3, 3)}; st = [(3, 3, 3)]
    while st:
        v = st.pop()
        for g in f:
            u = g(v)
            if u not in O: O.add(u); st.append(u)
    O = sorted(O); ix = {v: i for i, v in enumerate(O)}
    return O, np.array([ix[f[0](v)] for v in O]), np.array([ix[f[1](v)] for v in O]), np.array([ix[(v[1], v[2], v[0])] for v in O])
O, pLt, pRt, pCt = orbit27(); n = len(O)
pm = lambda pp: np.eye(n)[pp].T
Ltr, Rtr, Ctr = pm(pLt), pm(pRt), pm(pCt)
S = mm(mm(L, inv(R)), L); C0 = mm(inv(R), L)
negC0 = tuple(tuple(-x for x in r) for r in C0)
gC = np.kron(Ctr, legmat(negC0)); gCi = np.linalg.inv(gC)
Ld, Rd = np.kron(Ltr, legmat(L)), np.kron(Rtr, legmat(R))
Wd = sum(np.linalg.matrix_power(gC, j) @ (Ld + Rd) @ np.linalg.matrix_power(gCi, j) for j in range(3))
ce, cv = np.linalg.eig(gC)
def sector(q):
    idx = [i for i in range(len(ce)) if abs(ce[i] - om ** q) < 1e-6]
    Q, _ = np.linalg.qr(cv[:, idx]); H = Q.conj().T @ Wd @ Q
    return np.linalg.eigvals(H)
e0, e1 = sector(0), sector(1)
r4 = lambda x: (round(x.real, 6) + 0.0, round(x.imag, 6) + 0.0)
neu = Counter(r4(x) for x in e0); chg = Counter(r4(2 * x) for x in e1)
unp = sorted((chg - neu).elements())
want = sorted(Counter(r4(complex(x)) for x in [3 + 5 ** 0.5, 3 - 5 ** 0.5, -3 + 5 ** 0.5, -3 - 5 ** 0.5] * 2).elements())
print("DECISIVE: O_27 x Leg(5): dims (d_0, d_1) = (%d, %d); unpaired roots of P_2,chg against P_neu: %s; equal to the roots of "
      "(y^2 - 6y + 4)^2 (y^2 + 6y + 4)^2: %s" % (len(e0), len(e1), [x[0] for x in unp], unp == want))
ok["bundle"] = unp == want
# the Bloch sphere of E_{phi^2} in Leg(5)
Wl = sum(legmat(mm(mm(cp, M), inv(cp))) for cp in [((1, 0), (0, 1)), Cw, mm(Cw, Cw)] for M in (L, R))
Tl = legmat(tau)
ev, evec = np.linalg.eig(Wl)
idx = [i for i in range(6) if abs(ev[i] - phi2) < 1e-8]
E = evec[:, idx]
if len(idx) == 2:
    # W_{6,omega} is not symmetric, so its eigenvectors are not orthonormal: take e_+ and e_- as the T_leg = +1 and -1 projections of E_{phi^2}
    Pp_, Pm_ = (np.eye(6) + Tl) / 2, (np.eye(6) - Tl) / 2
    cand_p = (Pp_ @ E).real; cand_m = (Pm_ @ E).real
    ep = cand_p[:, np.argmax(np.linalg.norm(cand_p, axis=0))]; em = cand_m[:, np.argmax(np.linalg.norm(cand_m, axis=0))]
    ep /= np.linalg.norm(ep); em /= np.linalg.norm(em)
    if ep[5] < 0: ep = -ep
    if em[3] < 0: em = -em
    rng = np.random.default_rng(5)
    sos = 0.0; ratio = []
    for _ in range(400):
        th, al = rng.uniform(0, math.pi), rng.uniform(-math.pi, math.pi)
        ps = abs(math.cos(th) * ep + cmath.exp(1j * al) * math.sin(th) * em) ** 2
        I4, I6 = sum(ps ** 2), sum(ps ** 3)
        d4 = 0.3 - I4 - 0.1 * math.sin(al) ** 2 * math.sin(2 * th) ** 2
        d6 = 11 / 90 - I6 - ((1 / 45) * (math.sin(th) * (4 * math.cos(th) ** 2 - 1)) ** 2 + (2 / 15) * (math.sin(al) * math.sin(th) * math.cos(th)) ** 2
                             + (4 / 15) * (math.sin(al) * math.sin(th) ** 2 * math.cos(th)) ** 2)
        sos = max(sos, abs(d4), abs(d6))
        ratio.append(sum(ps[3:]) / sum(ps[:3]))
    inE = all(np.linalg.norm(Wl @ v - phi2 * v) < 1e-9 for v in (ep, em))
else:
    inE, sos, ratio, em = False, float("inf"), [float("inf")], np.zeros(6)
print("DECISIVE: E_{phi^2} in Leg(5) has dimension %d, e_+ and e_- in it %s, e_- with e_4 = e_5: %s; over 400 random Bloch states the two SOS identities hold to %.1e; "
      "W_sys/W_cusp = phi^2 at every state: %s" % (len(idx), inE, abs(em[3] - em[4]) < 1e-9, sos, max(abs(r - phi2) for r in ratio) < 1e-9))
ok["sos"] = len(idx) == 2 and inE and sos < 1e-9 and max(abs(r - phi2) for r in ratio) < 1e-9
print("NOT COMPUTED: the bundles O_27 x Fiber_p for p = 2, 3, 7 and their categories (only Leg(5)'s unpaired factor is decisive)")
print("RESULT: %s" % ", ".join("%s %s" % (k, "holds" if v else "fails") for k, v in ok.items()))
sys.exit(0 if all(ok.values()) and not CONTROL else 1)
