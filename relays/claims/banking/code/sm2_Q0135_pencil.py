"""sm2 (fam1-v1-unset-05): what of Q0135 a banking seat can recompute from the card: its pencil algebra (E2's identities, the
null-vector case, the r > 17/19 floor, the real-axis norm bounds). sympy, mpmath, numpy, standard library.
Run: python3 relays/claims/banking/code/sm2_Q0135_pencil.py [--control]
Singular values ascending, sigma_1 <= sigma_2 <= sigma_3 (so that sigma_3 is the norm, as the card's bounds require).
Control: (u . u - w^2) in place of (u . u + w^2) in the identities, and the floor's 3 sqrt 2 replaced by sqrt 2."""
import sys, random
import numpy as np
import sympy as sp
import mpmath as mp
CTRL = '--control' in sys.argv
ok = {}
h = sp.Matrix(sp.symbols('h1:4')); u = sp.Matrix(sp.symbols('u1:4')); w = sp.symbols('w')
def cross(v): return sp.Matrix([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
dot = lambda a, b: (a.T * b)[0]
uw = dot(u, u) + (-1 if CTRL else 1) * w ** 2
Ssym = u * h.T + h * u.T - dot(u, h) * sp.eye(3)
A = Ssym + w * cross(h)
det_ok = sp.expand(A.det() - dot(h, h) * dot(u, h) * uw) == 0
tr_ok = sp.expand((Ssym.conjugate().T * (w * cross(h))).trace()) == 0
print('DECISIVE: over Z[h, u, w]: det A = (h . h)(u . h)(u . u + w^2): %s; tr(S_sym^dag (w [h]_x)) = 0: %s' % (det_ok, tr_ok))
ok['identities'] = det_ok and tr_ok
# the null-vector case, at 50 digits
mp.mp.dps = 50
rnd = random.Random(20261201)
def rc(): return mp.mpc(rnd.uniform(-1, 1), rnd.uniform(-1, 1))
def Anum(hv, uv, wv):
    S = [[uv[i] * hv[j] + hv[i] * uv[j] - (i == j) * sum(uv[k] * hv[k] for k in range(3)) for j in range(3)] for i in range(3)]
    X = [[0, -hv[2], hv[1]], [hv[2], 0, -hv[0]], [-hv[1], hv[0], 0]]
    return mp.matrix([[S[i][j] + wv * X[i][j] for j in range(3)] for i in range(3)])
worst_det = worst_prod = mp.mpf(0)
for _ in range(100):
    s, t = rc(), rc()
    hv = [t * (1 - s * s), t * 1j * (1 + s * s), t * 2 * s]                  # h . h = 0
    uv = [rc() for _ in range(3)]; wv = rc()
    Am = Anum(hv, uv, wv); hc = [mp.conj(x) for x in hv]
    v2 = [hv[1] * hc[2] - hv[2] * hc[1], hv[2] * hc[0] - hv[0] * hc[2], hv[0] * hc[1] - hv[1] * hc[0]]
    Bm = mp.matrix([[hc[i], v2[i]] for i in range(3)])
    Q_, R_ = mp.qr(Bm)
    Q2 = mp.matrix([[Q_[i, j] for j in range(2)] for i in range(3)])
    AQ = Am * Q2; Qi, Ri = mp.qr(AQ); Qi2 = mp.matrix([[Qi[i, j] for j in range(2)] for i in range(3)])
    d2 = mp.det(Qi2.H * AQ)                         # orthonormal bases of the span (= ker A's complement) and of A's image
    span_kills_h = abs(sum(mp.conj(x) * y for x, y in zip(hv, hc))) < mp.mpf(10) ** -40
    hh = sum(abs(x) ** 2 for x in hv); uwn = sum(x * x for x in uv) + (-1 if CTRL else 1) * wv * wv
    worst_det = max(worst_det, abs(abs(d2) - hh * abs(uwn)) / (hh * abs(uwn)))
    sv = sorted(mp.svd_c(Am, compute_uv=False))
    worst_prod = max(worst_prod, abs(sv[1] * sv[2] - hh * abs(uwn)) / (hh * abs(uwn)))
print('DECISIVE: at h . h = 0 (100 random cases, 50 digits): |det| of A from span{conj h, h x conj h} (the complement of ker A = <h>) onto its image, in orthonormal bases, = (h^dag h)|u . u + w^2| and sigma_2 sigma_3 = (h^dag h)|u . u + w^2| (to 1e-40): %s, %s'
      % (worst_det < mp.mpf(10) ** -40, worst_prod < mp.mpf(10) ** -40))
ok['null case'] = worst_det < mp.mpf(10) ** -40 and worst_prod < mp.mpf(10) ** -40
# the floor
cf = 1 if CTRL else 3
floor = lambda r: max(0.0, (np.sqrt(1 + r) - cf * np.sqrt(2) * np.sqrt(1 - r)) / (3 * (np.sqrt(1 + r) + np.sqrt(2) * np.sqrt(1 - r))))
r_thr = sp.solve(sp.sqrt(1 + sp.Symbol('r')) - cf * sp.sqrt(2) * sp.sqrt(1 - sp.Symbol('r')), sp.Symbol('r'))
at1 = sp.nsimplify((sp.sqrt(2) - 0) / (3 * sp.sqrt(2)))
rng = np.random.default_rng(1201); viol = 0; n = 0; worst = 1e9
for _ in range(20000):
    r = rng.uniform(0, 1) if rng.uniform() < 0.7 else 1 - rng.uniform(0, 0.12) ** 2
    al = 0.5 * np.arccos(r); hv = np.array([np.cos(al), 1j * np.sin(al), 0])
    uv = rng.normal(size=3) + 1j * rng.normal(size=3); wv = complex(rng.normal(), rng.normal())
    S = np.outer(uv, hv) + np.outer(hv, uv) - (uv @ hv) * np.eye(3); X = np.array([[0, -hv[2], hv[1]], [hv[2], 0, -hv[0]], [-hv[1], hv[0], 0]])
    sv = np.sort(np.linalg.svd(S + wv * X, compute_uv=False)); n += 1
    m_ = sv[1] / sv[2] - floor(r); worst = min(worst, m_)
    if m_ < -1e-12: viol += 1
print('DECISIVE: the floor is positive exactly for r > %s and equals %s at r = 1; on 20000 random (r, u, w), sigma_2/sigma_3 below it: %d'
      % ([str(x) for x in r_thr], at1, viol))
ok['floor'] = [str(x) for x in r_thr] == ['17/19'] and at1 == sp.Rational(1, 3) and viol == 0
# the real-axis norm bounds
bad = 0
for _ in range(5000):
    e = rng.normal(size=3); e /= np.linalg.norm(e)
    uv = rng.normal(size=3) + 1j * rng.normal(size=3); wv = complex(rng.normal(), rng.normal())
    S = np.outer(uv, e) + np.outer(e, uv) - (uv @ e) * np.eye(3); X = np.array([[0, -e[2], e[1]], [e[2], 0, -e[0]], [-e[1], e[0], 0]])
    s3 = np.linalg.svd(S + wv * X, compute_uv=False).max(); N = np.sqrt(np.linalg.norm(uv) ** 2 + abs(wv) ** 2)
    if not (N * (1 - 1e-12) <= s3 <= np.sqrt(2) * N * (1 + 1e-12)): bad += 1
print('DECISIVE: N <= sigma_3(A(e, u, w)) <= sqrt 2 N for real unit e, on 5000 random cases: failures %d' % bad)
ok['norm bounds'] = bad == 0
print('   the sign -(h^dag h)(u . u + w^2) the card gives depends on a choice of bases it does not state; I check the modulus')
print('NOT COMPUTED: E1 (Omega^Q, V_3, B(V_3)^2 = 243/293300, the q = 2 overlap), E3 (the dressed systoles) and E4 (the scramblings), because B_{0,1}^act, W_+-^(C), K_cusp^(C) and C_sym are named, not defined; and the SU(2)-covariant overlap ceiling, whose K_{L, xi}, K_{R, xi} and 270 configurations are not given')
print('RESULT:', ', '.join('%s %s' % (k, 'holds' if v else 'fails') for k, v in ok.items()))
sys.exit(0 if all(ok.values()) else 1)
