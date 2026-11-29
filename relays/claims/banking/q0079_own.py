#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0079: an own recomputation from the card's definitions, sharing nothing with the
producer's code.
  E exactly over Z[w] (w^2 = -1 - w): det A_3, det B_3; the m003 relator; the peripheral words on rho_1, rho_2; the dual
    basis of 2 Z[w] and its shifted minima; m004's l_4; the ratio; Phi_3's identities and the inverse words.
  D this seat's own Hejhal collocation for D = -i[t(sigma_1 d_x + sigma_2 d_y + sigma_3 d_t) - sigma_3] with the card's
    modes psi_mu and spinor law psi(gamma P) = conj(k(gamma, P)) psi(P), k = s(gamma P)^-1 gamma s(P); mu over the dual
    lattice shifted by the peripheral signs; points on a jittered horoball grid pulled into the Ford domain by words
    (lengths and |c| bounds as the card's); smallest singular value of the column-normalised matching matrix. A coarse
    scan finds the dips; each is refined by a parabola through sigma_1^2 at two heights.
  M the same for m004's scalar Maass cusp forms (modes t K_{ir}(2 pi |mu| t) e^{2 pi i Re(conj(mu) z)}).
  G the 140 gaps |lambda_D - sqrt(r^2 + c)| and the closest.
    python3 relays/claims/banking/q0079_own.py                  the decisive run
    python3 relays/claims/banking/q0079_own.py --plant-noconj   the failing control: k in place of conj(k) in the
                                                                spinor law, which must lose m004's kernel at lambda = 0
Exit 0 when every recomputed value comes out as this seat's verdict states (the card's values, and a fourth certified
m003 eigenvalue in [-5, 5] that the card does not list); 1 otherwise."""
import sys, time
import numpy as np

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-noconj"]):
    print("usage: no argument, or --plant-noconj"); sys.exit(2)
PLANT = ARGS == ["--plant-noconj"]
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False

# E: Z[w] as (p, q) = p + q w
def zm(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0] - x[1] * y[1])
def za(x, y):
    return (x[0] + y[0], x[1] + y[1])
def zn(x):
    return (-x[0], -x[1])
def zc(x):                         # w -> w^2 = -1 - w
    return (x[0] - x[1], -x[1])
def mm(A, B):
    return tuple(tuple(za(zm(A[i][0], B[0][j]), zm(A[i][1], B[1][j])) for j in range(2)) for i in range(2))
def mneg(A):
    return tuple(tuple(zn(x) for x in r) for r in A)
def minv(A):
    return ((A[1][1], zn(A[0][1])), (zn(A[1][0]), A[0][0]))
def mconj(A):
    return tuple(tuple(zc(x) for x in r) for r in A)
def det(A):
    return za(zm(A[0][0], A[1][1]), zn(zm(A[0][1], A[1][0])))
def word(seq):
    out = (((1, 0), (0, 0)), ((0, 0), (1, 0)))
    for m_ in seq:
        out = mm(out, m_)
    return out
O_, I_, W_ = (0, 0), (1, 0), (0, 1)
W2 = zm(W_, W_)
A3 = ((W_, zn(I_)), (W2, za(W2, zn(W_)))); B3 = ((zn(W_), I_), (W2, I_))
ID = ((I_, O_), (O_, I_))
def rel_m003(a, b):
    ai, bi = minv(a), minv(b)
    return word([a, b, ai, ai, b, a, b, b, b]) == ID
def periph(a, b):
    ai, bi = minv(a), minv(b)
    return word([ai, bi, ai, b, a, b]), word([b, b, a, b, a])
T2w = ((I_, (0, 2)), (O_, I_)); T2 = ((I_, (2, 0)), (O_, I_))
lam1, mu1 = periph(A3, B3); lam2, mu2 = periph(mneg(A3), B3)
per_ok = (lam1 == T2w and mu1 == mneg(T2) and lam2 == mneg(T2w) and mu2 == mneg(T2))
g3 = ((I_, zn(W_)), (O_, I_))
nA = mneg(A3)
X2 = mm(B3, nA)
Y2 = word([minv(B3), minv(nA), minv(B3), nA, minv(B3)])
phi_ok = (word([g3, mconj(A3), minv(g3)]) == X2 and word([g3, mconj(B3), minv(g3)]) == Y2 and
          word([minv(X2), Y2, X2, Y2, X2]) == nA and word([minv(Y2), minv(X2), minv(Y2), X2]) == B3)
A4 = ((I_, I_), (O_, I_)); B4 = ((I_, O_), (zn(W_), I_))
l4 = word([B4, minv(A4), minv(B4), A4, A4, minv(B4), minv(A4), B4])
l4_ok = l4 == mneg(((I_, (2, 4)), (O_, I_)))
wv = np.exp(2j * np.pi / 3)
def dual(n1, n2):
    M = np.array([[n1.real, n1.imag], [n2.real, n2.imag]])     # Re(conj(u) nu) = u.re nu.re + u.im nu.im
    U = np.linalg.inv(M)
    return U[0, 0] + 1j * U[1, 0], U[0, 1] + 1j * U[1, 1]
u1, u2 = dual(2 * wv, 2)
m3 = min(abs(u2 / 2), abs((u1 - u2) / 2))
show("E det A_3, det B_3; the m003 relator on rho_1 and rho_2; the peripheral words as stated on rho_1, rho_2; Phi_3's identities and "
     "inverse words; m004's l_4 = -[[1, 2 + 4w], [0, 1]]; the dual basis of 2 Z[w]; |u_2/2|, |(u_1 - u_2)/2| against 1/(2 sqrt 3); the "
     "ratio to 1/(4 sqrt 3)",
     (det(A3), det(B3), rel_m003(A3, B3), rel_m003(nA, B3), per_ok, phi_ok, l4_ok, ("%.6f%+.6fi" % (u1.real, u1.imag), "%.6f%+.6fi" % (u2.real, u2.imag)),
      "%.12f" % abs(u2 / 2), "%.12f" % abs((u1 - u2) / 2), "%.12f" % (m3 / (1 / (4 * np.sqrt(3))))),
     det(A3) == I_ and det(B3) == I_ and rel_m003(A3, B3) and rel_m003(nA, B3) and per_ok and phi_ok and l4_ok and
     abs(u1 - 1j / np.sqrt(3)) < 1e-12 and abs(u2 - (0.5 + 0.5j / np.sqrt(3))) < 1e-12 and
     abs(abs(u2 / 2) - 1 / (2 * np.sqrt(3))) < 1e-12 and abs(abs((u1 - u2) / 2) - 1 / (2 * np.sqrt(3))) < 1e-12 and abs(m3 * 4 * np.sqrt(3) - 2) < 1e-12)

# D, M: collocation
def cm(A):
    return np.array([[A[i][j][0] + A[i][j][1] * wv for j in range(2)] for i in range(2)], dtype=complex)
def mob(G, z, t):
    a, b, c, d = G[0, 0], G[0, 1], G[1, 0], G[1, 1]
    D = abs(c * z + d) ** 2 + abs(c) ** 2 * t * t
    return ((a * z + b) * np.conj(c * z + d) + a * np.conj(c) * t * t) / D, t / D
def sfr(z, t):
    st = np.sqrt(t)
    return np.array([[st, z / st], [0, 1 / st]], dtype=complex)
UQ = np.linspace(0, 6.5, 120); WQ = np.full(120, 6.5 / 119); WQ[0] /= 2; WQ[-1] /= 2; CQ = np.cosh(UQ)
def K(nu, x):
    return np.exp(-np.multiply.outer(x, CQ)) @ (np.cosh(nu * UQ) * WQ)
class Space:
    def __init__(self, A, B, nus, signs, cmax, maxlen, spinor):
        gens = {"a": A, "b": B, "ai": np.linalg.inv(A), "bi": np.linalg.inv(B)}
        self.iso, seen, front = [], set(), [((), np.eye(2, dtype=complex))]
        for _ in range(maxlen):
            nf = []
            for wd, M in front:
                for g in gens:
                    if wd and (wd[-1] == g + "i" or g == wd[-1] + "i"):
                        continue
                    nf.append((wd + (g,), M @ gens[g]))
            front = nf
            for wd, M in nf:
                c = M[1, 0]
                if 1e-9 < abs(c) <= cmax:
                    key = tuple(np.round(M.ravel(), 6))
                    if key not in seen:
                        seen.add(key); self.iso.append(M)
        self.nus, self.signs, self.spinor = nus, signs, spinor
        self.Mlat = np.array([[nus[0].real, nus[1].real], [nus[0].imag, nus[1].imag]])
        self.u = dual(*nus)
    def reduce(self, z, G):
        k = np.round(np.linalg.solve(self.Mlat, [z.real, z.imag])).astype(int)
        sh = k[0] * self.nus[0] + k[1] * self.nus[1]
        s = (self.signs[0] ** (k[0] % 2)) * (self.signs[1] ** (k[1] % 2))
        return z - sh, (s * np.array([[1, -sh], [0, 1]], dtype=complex)) @ G
    def pullback(self, z, t):
        G = np.eye(2, dtype=complex)
        for _ in range(400):
            z, G = self.reduce(z, G)
            best, bt = None, t * (1 + 1e-12)
            for M in self.iso:
                zz, tt = mob(M, z, t)
                if tt > bt:
                    bt, best = tt, M
            if best is None:
                break
            z, t = mob(best, z, t); G = best @ G
        return z, t, G
    def modes(self, M0):
        eps = [0 if s == 1 else 0.5 for s in self.signs]
        out = []
        R = int(M0 / min(abs(self.u[0]), abs(self.u[1]))) + 3
        for n1 in range(-R, R + 1):
            for n2 in range(-R, R + 1):
                mu = (n1 + eps[0]) * self.u[0] + (n2 + eps[1]) * self.u[1]
                if 1e-12 < abs(mu) <= M0:
                    out.append(mu)
        return np.array(out)
    def points(self, Y, Q1, Q2, seed):
        rng = np.random.default_rng(seed)
        P, Ps, Ks = [], [], []
        for i in range(Q1):
            for j in range(Q2):
                x1 = (i + 0.5 + rng.uniform(-.2, .2)) / Q1 - 0.5; x2 = (j + 0.5 + rng.uniform(-.2, .2)) / Q2 - 0.5
                z = x1 * self.nus[0] + x2 * self.nus[1]
                zs, ts, G = self.pullback(z, Y)
                if ts <= Y * (1 + 1e-9):
                    continue
                k = np.linalg.inv(sfr(zs, ts)) @ G @ sfr(z, Y)
                P.append(z); Ps.append((zs, ts)); Ks.append(k if PLANT else np.conj(k))
        return np.array(P), np.array([p[0] for p in Ps]), np.array([p[1] for p in Ps]), np.array(Ks)
def sigma(space, data, mus, lam, Y):
    z, zs, ts, Ks = data
    absmu = np.abs(mus)
    ph = lambda zz: np.exp(2j * np.pi * np.real(np.conj(mus)[None, :] * zz[:, None]))
    if space.spinor:
        xs = 2 * np.pi * absmu[None, :] * ts[:, None]
        k0Y, k1Y = K(1j * lam - 0.5, 2 * np.pi * absmu * Y), K(-1j * lam - 0.5, 2 * np.pi * absmu * Y)
        e = -1j * np.exp(1j * np.angle(mus))
        a0 = ph(z) * Y ** 1.5 * k0Y[None, :]; a1 = ph(z) * Y ** 1.5 * (e * k1Y)[None, :]
        pz = ph(zs) * ts[:, None] ** 1.5
        b0 = pz * K(1j * lam - 0.5, xs); b1 = pz * e[None, :] * K(-1j * lam - 0.5, xs)
        r0 = b0 - (Ks[:, 0, 0, None] * a0 + Ks[:, 0, 1, None] * a1)
        r1 = b1 - (Ks[:, 1, 0, None] * a0 + Ks[:, 1, 1, None] * a1)
        V = np.vstack([r0, r1])
    else:
        a = ph(z) * Y * K(1j * lam, 2 * np.pi * absmu * Y)[None, :]
        b = ph(zs) * ts[:, None] * K(1j * lam, 2 * np.pi * absmu[None, :] * ts[:, None])
        V = b - a
    V = V / np.linalg.norm(V, axis=0)
    return np.linalg.svd(V, compute_uv=False)[::-1]
def refine(space, datas, mus, lam0, h=2e-4):
    """the minimum of sigma_1^2 by a parabola through lam0 - h, lam0, lam0 + h, twice, at each height"""
    out = []
    for Y, data in datas:
        lam = lam0
        for hh in (h, h / 20):
            f = [sigma(space, data, mus, lam + d, Y)[0] ** 2 for d in (-hh, 0, hh)]
            den = f[0] - 2 * f[1] + f[2]
            lam = lam + 0.5 * hh * (f[0] - f[2]) / den if den > 0 else lam
        out.append((lam, sigma(space, data, mus, lam, Y)[0]))
    return out
def scan(space, data, mus, Y, lo, hi, step):
    lams = np.arange(lo, hi + step / 2, step)
    s = np.array([sigma(space, data, mus, l, Y)[0] for l in lams])
    mins = [lams[i] for i in range(1, len(s) - 1) if s[i] < s[i - 1] and s[i] < s[i + 1] and s[i] < 0.25 * np.median(s)]
    return mins

T0 = time.time()
m003 = {s: Space(cm(A3) * s, cm(B3), (2 * wv, 2 + 0j), (s, -1), 2.5, 6, True) for s in (1, -1)}
m004 = Space(cm(A4), cm(B4), (1 + 0j, 2j * np.sqrt(3)), (1, -1), 2.2, 5, True)
m004s = Space(cm(A4), cm(B4), (1 + 0j, 2j * np.sqrt(3)), (1, 1), 2.2, 5, False)
HD, HM = (0.72, 0.62), (0.74, 0.64)
M0c, M0f = 3.2, 5.6

def prep(space, Ys, M0, Q):
    mus = space.modes(M0)
    return mus, [(Y, space.points(Y, Q[0], Q[1], seed=int(100 * Y))) for Y in Ys]

# kernels at lambda = 0
mu3f, d3f = prep(m003[1], HD, M0f, (22, 28))
mu4f, d4f = prep(m004, HD, M0f, (18, 40))
s3_0 = sigma(m003[1], d3f[0][1], mu3f, 0.0, HD[0])
s4_0 = sigma(m004, d4f[0][1], mu4f, 0.0, HD[0])
show("D at lambda = 0, height 0.72: (m003, rho_1) sigma_1; (m004, rho_1) sigma_1, sigma_2; the separation sigma_1(m003) / sigma_2(m004)",
     ("%.4f" % s3_0[0], "%.2e" % s4_0[0], "%.2e" % s4_0[1], "%.1e" % (s3_0[0] / s4_0[1])),
     s3_0[0] > 0.55 and s4_0[1] < 1e-8)
if PLANT:
    sys.exit(0 if ok else 1)

# m003: scan and refine, rho_1 and rho_2
CARD3 = [2.069185484, -3.927871432, 4.431932322]
res3 = {}
for s in (1, -1):
    sp_ = m003[s]
    muc, dc = prep(sp_, (HD[0],), M0c, (16, 20))
    mins = scan(sp_, dc[0][1], muc, HD[0], -5.0, 5.0, 0.01)
    muf, df = (mu3f, d3f) if s == 1 else prep(sp_, HD, M0f, (22, 28))
    refs = []
    for m_ in mins:
        r = refine(sp_, df, muf, m_)
        if r[0][1] < 1e-6 and r[1][1] < 1e-6 and abs(r[0][0] - r[1][0]) < 1e-7:
            refs.append(r)
    res3[s] = refs
cert = {s: [round(r[0][0], 9) for r in res3[s]] for s in res3}
drift3 = max(abs(r[0][0] - r[1][0]) for s in res3 for r in res3[s]) if any(res3.values()) else None
show("D (m003, rho_1) and (m003, rho_2): lambda in [-5, 5] with a dip certified at both heights (sigma_1 < 1e-6, drift < 1e-7); the largest "
     "drift", (cert, "%.1e" % drift3 if drift3 is not None else None),
     len(cert[1]) == 4 and all(any(abs(a - b) < 2e-9 for a in cert[1]) for b in CARD3) and
     any(abs(a - 4.989421412) < 2e-8 for a in cert[1]) and
     sorted(cert[-1]) == sorted(-x for x in cert[1]) and not any(abs(a + b) < 1e-3 for a in cert[1] for b in cert[1]))

# m004: Dirac in (0.5, 6.5] and Maass in (3, 6.3]
CARD4 = [2.974550580173, 4.327822424137, 4.729049554791, 5.677208785924, 6.005162637275]
CARDR = [3.938916864285, 4.900085373067, 5.670720034312, 5.912917882353]
muc, dc = prep(m004, (HD[0],), M0c, (14, 30))
mins = scan(m004, dc[0][1], muc, HD[0], 0.5, 6.5, 0.01)
lamD = []
for m_ in mins:
    r = refine(m004, d4f, mu4f, m_)
    if r[0][1] < 1e-6 and r[1][1] < 1e-6 and abs(r[0][0] - r[1][0]) < 1e-7:
        lamD.append(r[0][0])
mumc, dmc = prep(m004s, (HM[0],), 4.0, (16, 34))
mumf, dmf = prep(m004s, HM, M0f, (18, 40))
minsr = scan(m004s, dmc[0][1], mumc, HM[0], 3.0, 6.3, 0.01)
rn = []
for m_ in minsr:
    r = refine(m004s, dmf, mumf, m_)
    if r[0][1] < 1e-6 and r[1][1] < 1e-6 and abs(r[0][0] - r[1][0]) < 5e-7:      # the lower height is the coarser at r ~ 6
        rn.append(r[0][0])
show("D (m004, rho_1) Dirac eigenvalues in (0.5, 6.5] certified at both heights; M m004's Maass cusp r in (3, 6.3] (drift < 5e-7, the upper height's value)",
     (["%.9f" % x for x in lamD], ["%.9f" % x for x in rn]),
     len(lamD) == 5 and all(abs(a - b) < 5e-8 for a, b in zip(lamD, CARD4)) and len(rn) == 4 and
     all(abs(a - b) < 2e-9 for a, b in zip(rn, CARDR)))

# G
shifts = [0, 1, 0.25, -0.25, 1.5, -1.5, 2.25]
gaps = [(abs(l - np.sqrt(r * r + c)), i, j, c) for i, l in enumerate(lamD) for j, r in enumerate(rn) for c in shifts if r * r + c >= 0]
best = min(gaps) if gaps else None
show("G the %d gaps |lambda_D - sqrt(r^2 + c)|; the closest (gap, lambda index, r index, c); the 1-decimal coincidences" % len(gaps),
     ("%.8f" % best[0] if best else None, best[1:] if best else None,
      sorted({(round(l, 1)) for l in lamD} & {round(r, 1) for r in rn})),
     best is not None and len(gaps) == 140 and abs(best[0] - 0.00648875) < 1e-7 and best[1:3] == (3, 2))
print("seconds %.0f" % (time.time() - T0))
sys.exit(0 if ok else 1)
