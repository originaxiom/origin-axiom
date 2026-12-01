"""sm2 (fam1-v1-unset-05): recomputation of Q0143 from the card's definitions (mpmath at 40 digits, exact integers, standard library).
Run: python3 relays/claims/banking/code/sm2_Q0143_triplet.py [--control]
rho_T's generators are monomial with entries in mu_24, so G_T is closed exactly (a matrix as (permutation, exponents mod 24)). The
intertwiner U is found by averaging over G_T and checked at 40 digits. The uniform scalar is read as: an element (w^a I_3, (-1)^b I_2,
e^(i theta Y)) of SU(3) x SU(2) x U(1)_Y acting on every field f of the dictionary as zeta^(s_f) for one zeta in mu_4, zeta != 1.
theta_2, theta_3, theta_4 are summed explicitly in tau. Control: chi_eta^20 in place of chi_eta^21, and the weight of Q in w_grav 5 in place of 6."""
import sys, itertools, cmath
import mpmath as mp
mp.mp.dps = 40
CTRL = '--control' in sys.argv
ok = {}
# ---------- rho_T exactly: a monomial matrix as (perm p, exps e): M[p[j], j] = zeta24^e[j] ----------
def mono_mul(A, B):           # (A B) e_j = A (zeta^eB[j] e_{pB[j]}) = zeta^(eB[j] + eA[pB[j]]) e_{pA[pB[j]]}
    pA, eA = A; pB, eB = B
    return (tuple(pA[pB[j]] for j in range(3)), tuple((eB[j] + eA[pB[j]]) % 24 for j in range(3)))
k = 20 if CTRL else 21
ru_t = ((0, 2, 1), (6, 0, 0)); ru_s = ((2, 1, 0), (18, 18, 18))          # i = zeta^6, -i = zeta^18
scal = lambda A, c: (A[0], tuple((x + c) % 24 for x in A[1]))
rT_t = scal(ru_t, k * 1); rT_s = scal(ru_s, (k * (-3)) % 24)             # chi(t) = zeta^1, chi(s) = e^(-i pi/4) = zeta^-3
I3 = ((0, 1, 2), (0, 0, 0))
def mpow(A, n):
    R = I3
    for _ in range(n): R = mono_mul(A, R)
    return R
def det_exp(A):
    p, e = A; sgn = 1
    for i in range(3):
        for j in range(i + 1, 3):
            if p[i] > p[j]: sgn = -sgn
    return (sum(e) + (12 if sgn < 0 else 0)) % 24
dets = (det_exp(rT_t), det_exp(rT_s)); want_det = ((9 * 1) % 24, (9 * (-3)) % 24)
st = mono_mul(rT_s, rT_t)
rel = {'s^2 = (s t)^3': mpow(rT_s, 2) == mpow(st, 3), 's^8 = 1': mpow(rT_s, 8) == I3, 's^4 central scalar': len(set(mpow(rT_s, 4)[1])) == 1 and mpow(rT_s, 4)[0] == (0, 1, 2)}
G = {I3}; fr = [I3]
while fr:
    nx = []
    for A in fr:
        for g in (rT_t, rT_s):
            B = mono_mul(g, A)
            if B not in G: G.add(B); nx.append(B)
    fr = nx
Z = sorted({A[1][0] for A in G if A[0] == (0, 1, 2) and len(set(A[1])) == 1})
print('DECISIVE: det rho_T(t), det rho_T(s) = zeta24^%s, chi_eta^9 gives zeta24^%s; Mp_2(Z) relations %s; |G_T| = %d; scalars zeta24^%s (mu_4 is {0, 6, 12, 18})'
      % (dets, want_det, rel, len(G), Z))
ok['G_T'] = dets == want_det and all(rel.values()) and len(G) == 96 and Z == [0, 6, 12, 18]
# ---------- the Halphen-Serre triplet, R_T, R_S and the intertwiner ----------
def cvec(tau):
    # explicit sums in tau (jtheta's q^(1/4) from the nome would take the principal branch and break tau -> tau + 1)
    e = lambda x: mp.exp(1j * mp.pi * tau * x)
    t2 = mp.fsum(e((n_ + mp.mpf(1) / 2) ** 2) for n_ in range(-40, 40)); t3 = mp.fsum(e(n_ * n_) for n_ in range(-40, 41))
    t4 = mp.fsum((-1) ** (n_ % 2) * e(n_ * n_) for n_ in range(-40, 41))
    eta3 = (mp.exp(1j * mp.pi * tau / 12) * mp.qp(mp.exp(2j * mp.pi * tau))) ** 3
    return mp.matrix([-(t2 ** 2) * (t3 ** 4 + t4 ** 4), (t4 ** 2) * (t2 ** 4 + t3 ** 4), 1j * (t3 ** 2) * (t2 ** 4 - t4 ** 4)]) / (24 * eta3)
pts = [mp.mpc(mp.mpf(1) / 3, 2), mp.mpc(mp.mpf(1) / 5, mp.mpf(6) / 5), mp.mpc(mp.mpf(-1) / 4, mp.mpf(3) / 2), mp.mpc(mp.mpf(2) / 7, 1), mp.mpc(0, mp.mpf(5) / 4)]
def fit(f):
    X = mp.matrix(3, 3); Yv = mp.matrix(3, 3)
    for j in range(3):
        x, y = f(pts[j]); 
        for i in range(3): X[i, j] = x[i]; Yv[i, j] = y[i]
    Rm = Yv * X ** -1
    res = max(mp.norm(Rm * f(p)[0] - f(p)[1]) / mp.norm(f(p)[1]) for p in pts)
    return Rm, res
RT, resT = fit(lambda t: (cvec(t), cvec(t + 1)))
RS, resS = fit(lambda t: (cvec(t), cvec(-1 / t) / (t ** mp.mpf(1.5) * mp.exp(-3j * mp.pi / 4))))
rH_t, rH_s = RT, mp.exp(-3j * mp.pi / 4) * RS
def num(A):
    M = mp.matrix(3, 3); z = mp.exp(2j * mp.pi / 24)
    for j in range(3): M[A[0][j], j] = z ** A[1][j]
    return M
# rho_H on all of G_T along the same words
imgH = {I3: mp.eye(3)}; fr = [I3]
while fr:
    nx = []
    for A in fr:
        for g, h_ in ((rT_t, rH_t), (rT_s, rH_s)):
            B = mono_mul(g, A)
            if B not in imgH: imgH[B] = h_ * imgH[A]; nx.append(B)
    fr = nx
X0 = mp.matrix([[1, 2, 3], [0, 1, 5], [7, 1, 1]])
U = mp.zeros(3, 3)
for A in G: U += imgH[A] * X0 * num(A).H
E, V = mp.eighe(U.H * U); U = U * V * mp.diag([1 / mp.sqrt(e) for e in E]) * V.H
unit = mp.mnorm(U.H * U - mp.eye(3), 1); it = mp.mnorm(U * num(rT_t) * U.H - rH_t, 1); is_ = mp.mnorm(U * num(rT_s) * U.H - rH_s, 1)
tiny = mp.mpf(10) ** -30
print('DECISIVE: R_T, R_S from c(tau) at 5 rational points, residuals below 1e-30: %s, %s; U unitary and U rho_T U^H = rho_H on t and s, to 1e-30: %s'
      % (resT < tiny, resS < tiny, unit < tiny and it < tiny and is_ < tiny))
ok['rho_H'] = resT < tiny and resS < tiny and unit < tiny and it < tiny and is_ < tiny
# ---------- the 64 dictionaries ----------
wS3, wS2, wG = (2, 1, 1, 0, 0, 0), (3, 0, 0, 1, 0, 0), ((5 if CTRL else 6), 3, 3, 2, 1, 1)
dicts = list(itertools.product((1, -1), repeat=6))
n = lambda w, s: (9 * sum(a * b for a, b in zip(w, s))) % 24
su3 = [s for s in dicts if n(wS3, s) == 0]
su2vals = sorted({n(wS2, s) for s in dicts})
grav = [s for s in su3 if n(wG, s) == 0]; grav_no = [s for s in su3 if n(wG[:5] + (0,), s) == 0]
Fc = [s for s in dicts if all((3 * sum(a * b for a, b in zip(w, s))) % 4 == 0 for w in (wS3, wS2, wG))]
FS = [s for s in dicts if sum(a * b for a, b in zip(wG, s)) == 0]
I31 = (1,) * 6
mdet = (-9 * (2 + 1 + 1)) % 24; KW = [K for K in range(24) if (6 * K - mdet) % 24 == 0]
print('DECISIVE: SU(3)^2-free %d/64; SU(2)^2-free %d/64 (values %s); gravity-free %d of the %d (without nu^c %d); F_c free %d/64; F_S cubic-zero %d/64; I-31: n_SU3 = %d, K_W in %s (mod 24), F_c free %s, A = %d'
      % (len(su3), sum(1 for s in dicts if n(wS2, s) == 0), su2vals, len(grav), len(su3), len(grav_no), len(Fc), len(FS), n(wS3, I31), KW, I31 in Fc, sum(wG)))
ok['sweep'] = (len(su3) == 16 and su2vals == [6, 12, 18] and len(grav) == 4 and len(grav_no) == 0 and len(Fc) == 8 and len(FS) == 4
               and n(wS3, I31) == 12 and all(K % 4 == 2 for K in KW) and I31 in Fc and sum(wG) == 16)
# ---------- uniform scalars in SU(3) x SU(2) x U(1)_Y (my reading) ----------
Y6 = (1, -4, 2, -3, 6, 0); c3 = (1, -1, -1, 0, 0, 0); c2 = (1, 0, 0, 1, 0, 0)          # SU(3) centre charge, SU(2) doublet
def realizes(s, nu):
    fields = range(6) if nu else range(5)
    for zeta in (6, 12, 18):
        for a in range(3):
            for b in range(2):
                for x in range(24):                                                # e^(i theta) = zeta24^x
                    if all((8 * a * c3[f] + 12 * b * c2[f] + x * Y6[f] - zeta * s[f]) % 24 == 0 for f in fields): return True
    return False
real_nu = sum(1 for s in dicts if realizes(s, True)); real_no = sum(1 for s in dicts if realizes(s, False))
print('DECISIVE: dictionaries with a nontrivial uniform scalar in SU(3) x SU(2) x U(1)_Y acting as zeta^(s_f), with nu^c: %d/64, without: %d/64' % (real_nu, real_no))
ok['uniform scalar'] = real_nu == 0 and real_no == 0
print('RESULT:', ', '.join('%s %s' % (k_, 'holds' if v else 'fails') for k_, v in ok.items()))
sys.exit(0 if all(ok.values()) else 1)
