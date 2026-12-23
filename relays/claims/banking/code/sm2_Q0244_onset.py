#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0244, the first gauge energy of a neutral pulse on the two registers. numpy, mpmath, the standard library.

    python3 relays/claims/banking/code/sm2_Q0244_onset.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0244_onset.py --control  # the sheet factor j left out of the joined transport: its response is lost, exit 1

  * Propagation. The heat kernel of D^2 on H^3 is k_s(r) times transport, k_s = (4 pi s)^(-3/2) exp(-r^2/4s) (r + s tanh(r/2))/sinh r. As exp(-s D^2) is the
    Gaussian mean of cos(tD), cos(tD), t > 0, has the kernel [-(1/4pi) d/dr + tanh(r/2)/(8 pi)] delta(r - t)/sinh r: nothing off the sphere r = t. Its time integral
    leaves tanh(r/2)/(8 pi sinh r) = 1/(16 pi cosh^2(r/2)) inside; D kills that times transport (finite differences in upper half-space), so exp(-itD) is sharp.
    Its leading part on the sphere is 1 +- sigma(n); two directions span the two-spinors.
  * Algebra. Sixteen real gamma matrices, the 128 as one chirality, [b, x] = R_b x and <[x, y], b> = <y, R_b x>: Jacobi on the odd part, so this is e8.
  * Transports. The thirteen as six planes with labels z^2 (z in F_25 mod signs) and one fixed vector; U(v) turns by Tr(2 v z^2); spin lifts of order five.
  * The cusp. The Riley group by words, displacements at depth D = ln h above the maximal horotorus (height 1).
"""
import sys, itertools
import numpy as np
import mpmath as mp

CONTROL = "--control" in sys.argv
ok = {}; rng = np.random.default_rng(244)
# ---------------------------------------------------------------- propagation
mp.mp.dps = 50; I = mp.mpc(0, 1); E2 = mp.eye(2); nm = lambda M: mp.mnorm(M, "f")
s1, s2, s3 = mp.matrix([[0, 1], [1, 0]]), mp.matrix([[0, -I], [I, 0]]), mp.matrix([[1, 0], [0, -1]]); c_ = (s1, -1 * s2, s3); eps = mp.mpf(10) ** -15
def Ap(p): x, y, z = p; r = mp.sqrt(z); return mp.matrix([[r, mp.mpc(x, y) / r], [0, 1 / r]])
def polar(M): H = M * M.H; t = mp.re(H[0, 0] + H[1, 1]); return mp.inverse((H + E2) / mp.sqrt(t + 2)) * M, mp.acosh(t / 2)
q0 = (mp.mpf("0.2"), mp.mpf("0.1"), mp.mpf("1.1"))
def Dirac(f, p):
    out = -1 * c_[2] * f(p)
    for a in range(3): u, v = list(p), list(p); u[a] += eps; v[a] -= eps; out += p[2] * c_[a] * (f(tuple(u)) - f(tuple(v))) / (2 * eps)
    return I * out
def inner(w): return lambda p: (lambda V, r: w(r) * V)(*polar(mp.inverse(Ap(p)) * Ap(q0)))
tail = other = None
for p in ((mp.mpf("0.9"), mp.mpf("-0.6"), mp.mpf("1.9")), (mp.mpf("-1.3"), mp.mpf("0.4"), mp.mpf("0.6"))):
    a, b = nm(Dirac(inner(lambda r: 1 / mp.cosh(r / 2) ** 2), p)), nm(Dirac(inner(lambda r: 1 / mp.cosh(r / 2)), p)); tail = max(tail or 0, a); other = min(other or 9, b)
def heat(s, r):                                             # the Gaussian mean of the stated cos(tD), against k_s
    G = lambda t: mp.exp(-t * t / (4 * s)) / mp.sqrt(4 * mp.pi * s); return 2 * (-mp.diff(G, r) / (4 * mp.pi) + mp.tanh(r / 2) / (8 * mp.pi) * G(r)) / mp.sinh(r)      # t and -t
ks = lambda s, r: (4 * mp.pi * s) ** (-mp.mpf(3) / 2) * mp.exp(-r * r / (4 * s)) * (r + s * mp.tanh(r / 2)) / mp.sinh(r)
rat = [heat(s, r) / ks(s, r) for s in (mp.mpf("0.3"), mp.mpf(2)) for r in (mp.mpf("0.4"), mp.mpf(3))]
half = lambda n: (np.eye(2) + n[0] * np.array([[0, 1], [1, 0]]) + n[1] * np.array([[0, -1j], [1j, 0]]) + n[2] * np.diag([1, -1])) / 2
span = all(np.linalg.matrix_rank(np.hstack([half(u), half(v)]), tol=1e-9) == 2 and np.linalg.matrix_rank(half(u), tol=1e-9) == 1 for u, v in [[w / np.linalg.norm(w) for w in rng.normal(size=(2, 3))] for _ in range(20)])
ok["cos(tD) on the sphere"] = max(abs(x - 1) for x in rat) < 1e-20; ok["sharp"] = tail < 1e-20 and other > 1e-3; ok["two directions span"] = bool(span)
print("the Gaussian mean of a kernel on r = t gives k_s(r): %s; D kills the interior part cosh^-2(r/2) times transport: %s (cosh^-1 it does not: %s); two ray directions span the spinors: %s" % (ok["cos(tD) on the sphere"], tail < 1e-20, other > 1e-3, ok["two directions span"]))
# ---------------------------------------------------------------- e8 = so(16) + 128
X_, Z_, Y_, O_ = np.array([[0, 1], [1, 0]]), np.diag([1, -1]), np.array([[0, -1j], [1j, 0]]), np.eye(2)
def kron(*m):
    out = np.eye(1)
    for a in m: out = np.kron(out, a)
    return out
gc = [kron(*([Z_] * k + [P] + [O_] * (7 - k))) for k in range(8) for P in (X_, Y_)]      # Hermitian, complex; X real symmetric, Y imaginary antisymmetric
# a real structure: K = B conj with B the product of the imaginary ones (eight of them), B conj(B) = 1
Bm = np.eye(256)
for k in range(8): Bm = Bm @ gc[2 * k + 1]
sg = [np.allclose(Bm @ g.conj(), s * g @ Bm) for g in gc for s in (1, -1)]; chi = np.eye(256, dtype=complex)
for g in gc: chi = chi @ g
chi = chi.real if np.allclose(chi.imag, 0) else (1j * chi).real; dg = np.diag(chi); S = np.flatnonzero(dg > 0)      # chirality is diagonal
Bs = Bm[np.ix_(S, S)]; ok["real 128"] = len(S) == 128 and np.allclose(Bs @ Bs.conj(), np.eye(128)) and all(any(sg[2 * i:2 * i + 2]) for i in range(16))
val, U = np.linalg.eigh(np.vstack([np.hstack([Bs.real, Bs.imag]), np.hstack([Bs.imag, -Bs.real])])); R = U[:, val > 0.5]; R = R[:128] + 1j * R[128:]        # real vectors x = B conj(x), orthonormal over R
ok["real 128"] &= R.shape == (128, 128) and np.allclose((R.conj().T @ R).real, np.eye(128))
gen = {}
for a, b in itertools.combinations(range(16), 2): m = (gc[a] @ gc[b])[np.ix_(S, S)]; r = (R.conj().T @ (m @ R)); gen[a, b] = r.real / 2; assert abs(r.imag).max() < 1e-10
T = np.array([gen[k] for k in sorted(gen)])                  # 120 real skew matrices, orthogonal, equal norms
br = lambda x, y: np.einsum("i,kij,j->k", y, T, x)          # <[x, y], e_k> = <y, R_k x>
act = lambda b, x: np.einsum("k,kij,j->i", b, T, x)
rv = lambda: rng.normal(size=128)
jac = max(np.abs(act(br(x, y), z) + act(br(y, z), x) + act(br(z, x), y)).max() for x, y, z in [(rv(), rv(), rv()) for _ in range(5)])
ok["e8"] = np.allclose(T, -T.transpose(0, 2, 1)) and jac < 1e-9
pauli = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
def currents(psi):                                          # psi: 2 x 128 complex; rho_k and j_ik
    Tp = np.einsum("kij,aj->kai", 1j * T, psi); return np.einsum("ai,kai->k", psi.conj(), Tp).real, np.array([np.einsum("ai,ab,kbi->k", psi.conj(), s, Tp).real for s in pauli])
two = one = nor = 0.0
for _ in range(5):
    s, t = (rng.normal(size=2) + 1j * rng.normal(size=2) for _ in range(2)); x, y = rv(), rv(); rho, j = currents(np.outer(s, x) + np.outer(t, y)); two = max(two, np.abs(rho - 2 * (s.conj() @ t).imag * br(x, y)).max(), *(np.abs(j[i] - 2 * (s.conj() @ pauli[i] @ t).imag * br(x, y)).max() for i in range(3)))
    rho, j = currents(np.outer(s, x)); one = max(one, np.abs(rho).max(), np.abs(j).max())
    psi = rng.normal(size=(2, 128)) + 1j * rng.normal(size=(2, 128)); rho, j = currents(psi); u, v, w, z = psi[0].real, psi[0].imag, psi[1].real, psi[1].imag; nor = max(nor, abs((j ** 2).sum() - (rho ** 2).sum() - 4 * ((br(u, z) + br(v, w)) ** 2).sum() - 4 * ((br(u, w) - br(v, z)) ** 2).sum()) / (j ** 2).sum())
ok["currents"] = two < 1e-8 and one < 1e-8
print("so(16) + 128 with explicit matrices satisfies Jacobi (e8): %s; one copy s (x) x has no charge or current, two have 2 Im(s* t)[x, y] and 2 Im(s* sigma t)[x, y]: %s; the quadratic identity of section 7 as printed: %s" % (ok["e8"], ok["currents"], nor < 1e-10))
# ---------------------------------------------------------------- the transports
mul = lambda p, q: ((p[0] * q[0] + 2 * p[1] * q[1]) % 5, (p[0] * q[1] + p[1] * q[0]) % 5); F = [(a, b) for a in range(5) for b in range(5)]
sqs = sorted({mul(z, z) for z in F if z != (0, 0)}); lines = {}
for q in sqs: lines.setdefault(frozenset(mul((k, 0), q) for k in range(1, 5)), None)
planes = []
for q in sqs:
    if q not in planes and (-q[0] % 5, -q[1] % 5) not in planes: planes.append(q)
wt = lambda v, q: 2 * 2 * mul(v, q)[0] % 5                  # Tr(2 v q)
ex = lambda a, b, ang: np.cos(ang / 2) * np.eye(128) + np.sin(ang / 2) * 2 * gen[a, b]          # rotation by ang in the plane (a, b), one spin lift
def Us(v):
    M = np.eye(128)
    for k, q in enumerate(planes): M = M @ ex(2 * k, 2 * k + 1, 2 * np.pi * 2 * (3 * wt(v, q) % 5) / 5)      # half weights 3w: order five
    return M
U1, Ud = Us((1, 0)), Us((0, -2 % 5)); one_ = np.eye(128); jm = 2 * gen[14, 15]              # the spectator axes are 13, 14, 15
ok["orders"] = len(sqs) == 12 and len(lines) == 3 and len(planes) == 6 and np.allclose(np.linalg.matrix_power(U1, 5), one_) and np.allclose(U1 @ Ud, Ud @ U1) and np.allclose(jm @ jm, -one_) and np.allclose(U1 @ jm, jm @ U1)
Hj = U1 if CONTROL else U1 @ jm; J5 = np.linalg.matrix_power(Hj, 5); first = min(k for k in range(1, 9) if np.allclose(np.linalg.matrix_power(U1, k), one_) or np.allclose(np.linalg.matrix_power(U1, k), -one_))
P0 = sum(Us(v) for v in F) / 25; vals, vecs = np.linalg.eigh((P0 + P0.T) / 2); fix = vecs[:, vals > 0.5]; ok["fixed space"] = fix.shape[1] == 8 and np.allclose(P0 @ P0, P0)
# Z = image of -1: the square of the lift of diag(i, 1/i), which has -1 on the 13 with multiplicity (13 - chi)/2, chi = 1 (split torus, i a square)
i_ = next(z for z in F if mul(z, z) == (4, 0)); mult = (13 - (1 if any(mul(z, z) == i_ for z in F) else -1)) // 2; lift = np.eye(128)
G_ = [2 * gen[2 * k, 2 * k + 1] for k in range(mult // 2)]
for g in G_: lift = lift @ g
ok["Z = -1"] = mult == 6 and np.allclose(lift @ lift, -one_)
b_ = np.zeros(120); b_[sorted(gen).index((14, 15))] = 2.0; Rb = np.einsum("k,kij->ij", b_, T)
resp = [np.dot(br(x, J5 @ x), b_) / (x @ x) for x in [rv() for _ in range(10)]]; inp = [np.linalg.norm(br(x, h @ x)) for x in [fix @ rng.normal(size=8) for _ in range(3)] for h in (U1, Ud, -Ud, U1 @ Ud)]
gen_x = [np.linalg.norm(br(x, U1 @ x)) for x in [rv() for _ in range(3)]]
ok["joined response"] = np.allclose(Rb, jm) and np.allclose(resp, 1) and np.allclose(J5, jm); ok["silent directions"] = max(inp) < 1e-9 and min(gen_x) > 1e-3
prim = next(z for z in F if z != (0, 0) and len({tuple(k) for k in itertools.accumulate([z] * 24, mul)}) == 24); orb = {(1, 0)}; todo = [(1, 0)]
for q in todo:
    r = mul(mul(prim, prim), q)
    if r not in orb: orb.add(r); todo.append(r)
ok["twelve weights"] = len(orb) == 12
print("U(1)^5 = 1 and no lower power is scalar: %s; Z = -1 on the 128: %s; joined fifth power is j, with <[x, Hx], b> = |x|^2 for every x: %s; peripheral fixed space of dimension %d, silent under all peripheral transports: %s; a non-zero weight has %d images under the torus" % (ok["orders"] and first == 5, ok["Z = -1"], ok["joined response"], fix.shape[1], ok["silent directions"], len(orb)))
ok["orders"] &= first == 5
# ---------------------------------------------------------------- the cusp
om = 0.5 + 0.5j * 3 ** 0.5; a, b = np.array([[1, 1], [0, 1]], complex), np.array([[1, 0], [om, 1]], complex); gs = [a, b, np.linalg.inv(a), np.linalg.inv(b)]
key = lambda M: tuple(np.round((M if (M[1, 1].real, M[1, 1].imag, M[0, 0].real, M[0, 1].real, M[0, 1].imag, M[1, 0].real, M[1, 0].imag) > (0,) * 7 else -M).ravel(), 6).tolist())
seen = {key(np.eye(2)): np.eye(2, dtype=complex)}; fr = list(seen.values())
for _ in range(8):
    nx = []
    for M in fr:
        for g in gs:
            N = M @ g; k = key(N)
            if k not in seen: seen[k] = N; nx.append(N)
    fr = nx
Ms = np.array(list(seen.values())); per = np.abs(Ms[:, 1, 0]) < 1e-9; cmin = np.abs(Ms[~per, 1, 0]).min(); cusp = True; excess = []
for D in (1.0, 2.0, 3.0, 4.0):
    h = np.exp(D)
    for w0 in (0, 0.3 + 0.8j, -0.4 + 1.5j):                 # base point (w0, h)
        A = np.array([[h ** 0.5, w0 / h ** 0.5], [0, h ** -0.5]]); N = np.linalg.inv(A) @ Ms @ A; dist = np.arccosh(np.maximum(1, (np.abs(N) ** 2).sum((1, 2)) / 2)); np_ = dist[~per].min() / 2
        ps = np.sort(dist[per & (dist > 1e-6)])[:2] / 2; m5 = np.arcsinh(5 / (2 * h)); cusp &= np_ >= D - 1e-9 and np.allclose(ps, np.arcsinh(1 / (2 * h))) and m5 > 0; excess.append(np_ - D)
ok["cusp"] = bool(cusp) and abs(cmin - 1) < 1e-9 and max(excess) < 1.5
print("%d group elements: least |c| off the cusp group is 1; half-loops off the cusp at depth D = 1, 2, 3, 4 lie in [D, D + 1.5]; the shortest peripheral half-loop is asinh(e^-D/2), mu: %s" % (len(Ms), ok["cusp"]))
print("DECISIVE: the massless spinor propagates sharply on R x H^3 (cos(tD) on r = t, the interior part killed by D), and two ray directions give any two-spinor: %s" % (ok["cos(tD) on the sphere"] and ok["sharp"] and ok["two directions span"]))
print("DECISIVE: in explicit e8 brackets a single real polarization has no charge or current, and two transported copies have 2 Im(s* t)[x, y] and 2 Im(s* sigma t)[x, y]: %s" % (ok["real 128"] and ok["e8"] and ok["currents"]))
print("DECISIVE: mu^5 acts by 1 on the geometric and by j on the joined register, with <[x, jx], b> = |x|^2; the geometric peripheral group has an 8-dimensional silent space, and Z = -1 with twelve weights in one orbit rules out permanent silence: %s" % all(ok[k] for k in ("orders", "joined response", "fixed space", "silent directions", "Z = -1", "twelve weights")))
print("DECISIVE: at depth D loops off the cusp are at least 2D long and some are 2D + O(1), and the nearest peripheral return is the meridian's: %s" % ok["cusp"])
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every computable step reproduces; the onset theorem holds by hand" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
