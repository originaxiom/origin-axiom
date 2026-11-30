"""sm2 (fam1-v1-unset-05): recomputation of Q0125 from the card's definitions alone (mpmath at 34 digits, sympy, standard library).
Run: python3 relays/claims/banking/code/sm2_Q0125_frameC.py [--control]
theta[u, v](t) is summed as sum_m exp(i pi (m + u)^2 t + 2 pi i (m + u) v), equal term by term to the card's
exp(i pi u^2 t + 2 pi i u v) theta_3(u t + v | t). The covariance is tested with the phase fitted, for gamma = T and S, at points of
Orbit 0 in the three sectors. Decisive lines print booleans, counts and values to 5 digits.
Control: W(M) replaced by W(T) in the link unitaries, and the collar L_2(i) by L_2(i) + 1."""
import sys, math, itertools
from fractions import Fraction as Fr
import mpmath as mp
mp.mp.dps = 34
CTRL = '--control' in sys.argv
ok = {}
# ---------- E[30], M, P96 and its orbits ----------
def red(x): return x - math.floor(x) if isinstance(x, float) else x % 1
pts = [(Fr(a, 30), Fr(b, 30)) for a in range(30) for b in range(30)]
prim = [p for p in pts if math.lcm(p[0].denominator, p[1].denominator) == 30]
Mact = lambda p: ((2 * p[0] + p[1]) % 1, (p[0] + p[1]) % 1)
def Mk(p, k):
    for _ in range(k): p = Mact(p)
    return p
ordM = next(k for k in range(1, 200) if all(Mk(p, k) == p for p in pts))
mcd = next(k for k in sorted(d for d in range(1, 60) if 60 % d == 0) if any(Mk(p, k) == p for p in prim))
fixed = sorted(p for p in prim if Mk(p, mcd) == p)
E2 = [(Fr(i, 2), Fr(j, 2)) for i in range(2) for j in range(2) if (i, j) != (0, 0)]
E3 = [(Fr(i, 3), Fr(j, 3)) for i in range(3) for j in range(3) if (i, j) != (0, 0)]
P96 = sorted({((Fr(j, 5) + e[0] + f[0]) % 1, (Fr(2 * j, 5) + e[1] + f[1]) % 1) for j in range(1, 5) for e in E2 for f in E3})
orbits, seen = [], set()
for p in fixed:
    if p in seen: continue
    o = [p]
    while True:
        n_ = Mact(o[-1])
        if n_ == p: break
        o.append(n_)
    seen |= set(o); orbits.append(o)
seeds = [o[0] for o in orbits]
want_seeds = [(Fr(1, 30), Fr(1, 15)), (Fr(1, 30), Fr(7, 30)), (Fr(1, 30), Fr(2, 5)), (Fr(1, 15), Fr(3, 10)), (Fr(1, 15), Fr(19, 30)),
              (Fr(1, 15), Fr(29, 30)), (Fr(2, 15), Fr(13, 30)), (Fr(4, 15), Fr(11, 30))]
print('DECISIVE: %d exact-order-30 points; ord(M) = %d; min_cover_deg = %d, fixing %d points, equal to P96 (%d): %s; %d orbits of lengths %s, seeds as stated: %s'
      % (len(prim), ordM, mcd, len(fixed), len(P96), fixed == P96, len(orbits), sorted({len(o) for o in orbits}), seeds == want_seeds))
ok['P96'] = len(prim) == 576 and ordM == 60 and mcd == 12 and fixed == P96 and len(P96) == 96 and len(orbits) == 8 and all(len(o) == 12 for o in orbits) and seeds == want_seeds
# ---------- the cube group ----------
WT = mp.matrix([[0, 0, 1], [0, 1, 0], [-1, 0, 0]]); WS = mp.matrix([[0, 1, 0], [1, 0, 0], [0, 0, 1]]); WM = mp.matrix([[0, 1, 0], [0, 0, -1], [-1, 0, 0]])
key = lambda A: tuple(int(A[i, j]) for i in range(3) for j in range(3))
grp = {key(mp.eye(3)): mp.eye(3)}; fr = [mp.eye(3)]
while fr:
    nx = []
    for A in fr:
        for g in (WT, WS):
            B_ = g * A
            if key(B_) not in grp: grp[key(B_)] = B_; nx.append(B_)
    fr = nx
proj = {min(key(A), key(-A)) for A in grp.values()}
ordWM = next(k for k in range(1, 13) if key(WM ** k) == key(mp.eye(3)))
print('DECISIVE: |<W(T), W(S)>| = %d, modulo +-I_3 %d; ord W(M) = %d, W(M) in the group: %s' % (len(grp), len(proj), ordWM, key(WM) in grp))
ok['cube'] = len(grp) == 48 and len(proj) == 24 and ordWM == 3 and key(WM) in grp
# ---------- Frame C ----------
I_ = mp.mpc(0, 1)
qi = mp.matrix([[I_, 0], [0, -I_]]); qj = mp.matrix([[0, 1], [-1, 0]]); qk = qi * qj
Bl = [qj, qi, qk]
ed = {'1': qj / 2, 'i': (I_ / 2) * mp.matrix([[0, 1], [1, 0]]), 'j': -mp.eye(2) / 2, 'k': -qi / 2}
CH = {'up': (1, -4), 'down': (1, 2), 'lep': (-3, 6)}
SH = {'1': (mp.mpf(1) / 2, mp.mpf(1) / 2), 'i': (mp.mpf(1) / 2, 0), 'j': (0, mp.mpf(1) / 2), 'k': (0, 0)}
NT = 24
def eta(t):
    q = mp.exp(I_ * mp.pi * t); return mp.exp(I_ * mp.pi * t / 12) * mp.qp(q ** 2)
def th3(t): q = mp.exp(I_ * mp.pi * t); return 1 + 2 * mp.fsum(q ** (m * m) for m in range(1, NT))
def th4(t): q = mp.exp(I_ * mp.pi * t); return 1 + 2 * mp.fsum((-1) ** m * q ** (m * m) for m in range(1, NT))
def th2(t): return 2 * mp.fsum(mp.exp(I_ * mp.pi * t * (n + mp.mpf(1) / 2) ** 2) for n in range(0, NT))
def thc(u, v, t):
    m0 = -int(mp.nint(u))
    return mp.fsum(mp.exp(I_ * mp.pi * (m + u) ** 2 * t + 2 * I_ * mp.pi * (m + u) * v) for m in range(m0 - NT, m0 + NT + 1))
def th1_ratio(z, t):
    num = mp.mpc(0); den = mp.mpc(0)
    for n in range(-NT, NT):
        c = (-1) ** (n % 2) * mp.exp(I_ * mp.pi * t * (n + mp.mpf(1) / 2) ** 2 + 2 * I_ * mp.pi * (n + mp.mpf(1) / 2) * z)
        den += c; num += c * 2 * I_ * mp.pi * (n + mp.mpf(1) / 2)
    return num / den                                     # theta_1'/theta_1 (the -i cancels)
def Smat(t):
    t2, t3_, t4 = th2(t), th3(t), th4(t); e3 = eta(t) ** 3
    return (-(t2 ** 2 * (t3_ ** 4 + t4 ** 4)) * qi + t4 ** 2 * (t2 ** 4 + t3_ ** 4) * qj + I_ * t3_ ** 2 * (t2 ** 4 - t4 ** 4) * qk) / (24 * e3)
def Fu(al, be, t):
    x, y = mp.re(t), mp.im(t); a0 = al - mp.floor(al); b0 = be - mp.floor(be)
    if abs(a0) > mp.mpf(10) ** -25:
        s = mp.fsum((2 * mp.pi / abs(a0 + k)) * mp.re(w / (1 - w)) for k in range(-40, 41)
                    for w in [mp.exp(-2 * mp.pi * abs(a0 + k) * y + 2 * I_ * mp.pi * ((a0 + k) * x + b0))])
        return -mp.pi * (2 * mp.log(2) + mp.log(y) + mp.digamma(a0) + mp.digamma(1 - a0)) + s
    s = mp.fsum((2 * mp.pi / abs(k)) * mp.re(w / (1 - w)) for k in range(-40, 41) if k != 0
                for w in [mp.exp(-2 * mp.pi * abs(k) * y + 2 * I_ * mp.pi * (k * x + b0))])
    return mp.pi * (2 * mp.euler - 2 * mp.log(2) - mp.log(y)) + mp.pi ** 2 * y / mp.sin(mp.pi * b0) ** 2 + s
def Yhat(sec, t, p, L):
    qL, qR = CH[sec]; a, b = mp.mpf(p[0].numerator) / p[0].denominator if isinstance(p[0], Fr) else p[0], mp.mpf(p[1].numerator) / p[1].denominator if isinstance(p[1], Fr) else p[1]
    x0, x1, y0, y1 = qL * a, 2 * qL * b, qR * a, 2 * qR * b
    ap, am, bp, bm = x0 + y0, x0 - y0, (x1 + y1) / 2, (x1 - y1) / 2
    eph = mp.exp(-2 * I_ * mp.pi * x0)
    kap = {'1': -I_ * eph, 'i': -1, 'j': -eph, 'k': I_}
    t1p = 2 * mp.pi * eta(t) ** 3; y = mp.im(t)
    MW = mp.zeros(2, 2)
    for s in ('1', 'i', 'j', 'k'):
        c = (ap + SH[s][0], bp + SH[s][1]); d = (am + SH[s][0], bm + SH[s][1])
        half = lambda u: abs((u - mp.mpf(1) / 2) - mp.nint(u - mp.mpf(1) / 2)) < mp.mpf(10) ** -25
        if (half(c[0]) and half(c[1])) or (half(d[0]) and half(d[1])): continue
        al, be = c[0] - mp.mpf(1) / 2, c[1] - mp.mpf(1) / 2
        alr, ber = al - mp.nint(al), be - mp.nint(be); z = alr * t + ber
        Cs = Fu(al, be, t) + mp.pi * mp.log(y) - 2 * mp.pi * (mp.euler + mp.log(mp.pi)) - mp.pi * abs(2 * mp.pi * I_ * alr + th1_ratio(z, t)) ** 2 * mp.exp(-2 * L)
        if 2 * mp.pi * L + Cs <= 0: continue
        r = kap[s] * thc(c[0], c[1], t) * thc(d[0], d[1], t) / t1p
        MW += mp.sqrt(2 * mp.pi * L + Cs) * r * ed[s]
    St = Smat(t); Y = mp.matrix(3, 3)
    for ia in range(3):
        for ib in range(3):
            X = Bl[ia].T * qj * St * Bl[ib]
            Y[ia, ib] = mp.sqrt(y) * sum(X[k, l] * MW[k, l] for k in range(2) for l in range(2))     # Tr(X^T M_W)
    return Y
def fitphase(A, B):
    """|A - e^{i phi} B| / |A| with the best phase"""
    num = sum(A[i, j] * mp.conj(B[i, j]) for i in range(3) for j in range(3)); nb = sum(abs(B[i, j]) ** 2 for i in range(3) for j in range(3))
    if nb == 0: return mp.inf
    ph = num / abs(num); return mp.sqrt(sum(abs(A[i, j] - ph * B[i, j]) ** 2 for i in range(3) for j in range(3))) / mp.sqrt(sum(abs(A[i, j]) ** 2 for i in range(3) for j in range(3)))
t0 = mp.mpc('0.23', '1.47'); L0 = mp.mpf('2.547293877618293006806869308564358')
gam = {'T': ((1, 1), (0, 1), WT), 'S': ((0, -1), (1, 0), WS)}
def act(g, t): (A, B_), (C, D) = g; return (A * t + B_) / (C * t + D)
def pmul(p, g):                                      # row vector p times the matrix g, mod 1
    (A, B_), (C, D) = g; return ((p[0] * A + p[1] * C) % 1, (p[0] * B_ + p[1] * D) % 1)
def ginv(g): (A, B_), (C, D) = g; return ((D, -B_), (-C, A))
cov = {}
test_pts = orbits[0][:3]
for gn, (r1, r2, W) in gam.items():
    g = (r1, r2); C_, D_ = r2
    t1 = act(g, t0); L1 = L0 + mp.log(abs(C_ * t0 + D_))
    for variant in ('p gamma^-1, W', 'p gamma^-1, W^T', 'p gamma, W', 'p gamma, W^T'):
        pg = ginv(g) if variant.startswith('p gamma^-1') else g; Wv = W if variant.endswith(', W') else W.T
        worst = mp.mpf(0)
        for sec in CH:
            for p in test_pts:
                A_ = Yhat(sec, t1, pmul(p, pg), L1); B_ = Wv * Yhat(sec, t0, p, L0) * Wv.T
                worst = max(worst, fitphase(A_, B_))
        cov[(gn, variant)] = worst < mp.mpf(10) ** -28
held = {gn: [v for (g_, v), b in cov.items() if g_ == gn and b] for gn in gam}
print('DECISIVE: SL(2, Z) covariance at t = 23/100 + 147i/100, L frozen, on 3 points of Orbit 0 in the three sectors, to 1e-28 with the phase fitted; the readings that hold, per gamma: %s' % held)
ok['covariance'] = 'p gamma^-1, W' in held['T'] and 'p gamma^-1, W' in held['S']
# ---------- the cut-free Floquet tensor on Orbit 0 (and the inversion pairs) ----------
phi_g = (1 + mp.sqrt(5)) / 2; du = 2 * mp.log(phi_g)
tau = lambda u: (phi_g * I_ * mp.exp(u) - 1 / phi_g) / (I_ * mp.exp(u) + 1)
nodes = [tau(mp.log(phi_g)), tau(3 * mp.log(phi_g))]
nodes_ok = abs(nodes[0] - mp.mpc(1, 1)) < mp.mpf(10) ** -30 and abs(nodes[1] - mp.mpc(1.5, 0.5)) < mp.mpf(10) ** -30
L2i = mp.mpf('2.719257628101920507884145011016778') + (1 if CTRL else 0)
Ulink = WT if CTRL else WM
def sqrtm_h(H):
    E, V = mp.eighe(H); return V * mp.diag([mp.sqrt(max(e, 0)) for e in E]) * V.H
def expm_h(H):
    E, V = mp.eighe(H); return V * mp.diag([mp.exp(e) for e in E]) * V.H
def floquet(orb, sec):
    steps, Us = [], []
    for j in range(24):
        k = j // 2; tj = nodes[j % 2]; lj = L2i + (j % 2) * mp.log(2) / 2
        Y = Yhat(sec, tj, orb[k], lj); U = mp.eye(3) if j % 2 == 0 else Ulink
        H = Y * Y.H; steps.append(U * expm_h(-du * sqrtm_h((H + H.H) / 2))); Us.append(U)
    P = [mp.eye(3)]
    for j in range(23): P.append(Us[j] * P[j])
    G = mp.zeros(3, 3)
    for j0 in range(24):
        Mo = mp.eye(3)
        for i in range(24): Mo = steps[(j0 + i) % 24] * Mo
        G += P[j0].H * Mo * Mo.H * P[j0]
    G = G / 24
    E, V = mp.eighe((G + G.H) / 2)
    order = sorted(range(3), key=lambda i: E[i]); E = [E[i] for i in order]; V = mp.matrix([[V[r, i] for i in order] for r in range(3)])
    return E, V
Eu, Vu = floquet(orbits[0], 'up'); Ed, Vd = floquet(orbits[0], 'down')
ov = Vu.H * Vd
ckm = min(abs(ov[i, i]) for i in range(3)); upr = mp.sqrt(Eu[0] / Eu[2])
print('DECISIVE: Orbit 0: the nodes tau(ln phi) = 1 + i and tau(3 ln phi) = (3 + i)/2: %s; orb0_ckm_diag = %s, up_r = sv_0/sv_2 = %s (> 0.20: %s)'
      % (nodes_ok, mp.nstr(ckm, 5), mp.nstr(upr, 5), upr > mp.mpf('0.20')))
ok['Floquet'] = nodes_ok and upr > mp.mpf('0.20')
info = (mp.nstr(ckm, 5) == '0.98344', mp.nstr(upr, 5) == '0.20276')
print('   against the card\'s 0.98344 and 0.20276 (to 5 digits): %s' % (info,))
ok['Floquet values'] = all(info)
# the elliptic inversion p -> -p pairs the 8 orbits; their singular-value ratios agree
neg = lambda p: ((-p[0]) % 1, (-p[1]) % 1)
which = {p: i for i, o in enumerate(orbits) for p in o}
pairs = sorted({tuple(sorted((i, which[neg(o[0])]))) for i, o in enumerate(orbits)})
diffs = []
for i, j in pairs:
    for sec in ('up', 'down'):
        Ei, _ = floquet(orbits[i], sec); Ej, _ = floquet(orbits[j], sec)
        diffs.append(max(abs(mp.sqrt(Ei[0] / Ei[2]) - mp.sqrt(Ej[0] / Ej[2])), abs(mp.sqrt(Ei[1] / Ei[2]) - mp.sqrt(Ej[1] / Ej[2]))))
print('DECISIVE: inversion p -> -p pairs the orbits as %s; (sv_0/sv_2, sv_1/sv_2) agree within the pairs to 1e-25 (up, down): %s' % (pairs, max(diffs) < mp.mpf(10) ** -25))
ok['inversion'] = pairs == [(0, 2), (1, 6), (3, 4), (5, 7)] and max(diffs) < mp.mpf(10) ** -25
# ---------- 8^3_4 ----------
import sympy as sp
w3 = (-1 + sp.sqrt(3) * sp.I) / 2
A1 = sp.Matrix([[1, 1], [0, 1]]); B1 = sp.Matrix([[1, 0], [-w3, 1]])
def sw(wd, a, b):
    im = {'a': a, 'b': b, 'A': a.inv(), 'B': b.inv()}; X = sp.eye(2)
    for ch in wd: X = X * im[ch]
    return X.applyfunc(sp.simplify)
rel_ok = sw('aBAbaBabAB', A1, B1) == sp.eye(2)
lon1 = sw('bABaaBAb', A1, B1); lon0 = sw('bABaaBAb', -A1, -B1)
pa, pb, pl = (0, 4, 3, 2, 1), (1, 0, 4, 3, 2), (0, 1, 2, 3, 4)
def pw(word):
    im = {'a': pa, 'b': pb, 'A': tuple(pa.index(i) for i in range(5)), 'B': tuple(pb.index(i) for i in range(5))}; X = tuple(range(5))
    for ch in word: X = tuple(im[ch][X[i]] for i in range(5))        # left to right on sheets
    return X
perm_ok = pw('aBAbaBabAB') == tuple(range(5)) and pw('bABaaBAb') == pl
cus, seen_ = [], set()
for s0 in range(5):
    if s0 in seen_: continue
    o_ = {s0}; fr_ = [s0]
    while fr_:
        x_ = fr_.pop()
        for g_ in (pa, pl):
            if g_[x_] not in o_: o_.add(g_[x_]); fr_.append(g_[x_])
    seen_ |= o_; cus.append((s0, len(o_)))
degs = [d_ for _, d_ in cus]
imF = [sp.nsimplify(sp.simplify(sp.im(lon1[0, 1] / lon1[0, 0]) / dg)) for dg in degs]
tr1 = [[int(sp.simplify((A1 ** dg).trace())), int(sp.simplify(lon1.trace()))] for dg in degs]
tr0 = [[int(sp.simplify(((-A1) ** dg).trace())), int(sp.simplify(lon0.trace()))] for dg in degs]
decay = all(a != [2, 2] and b != [2, 2] for a, b in zip(tr1, tr0))
print('DECISIVE: m004 relator on the Riley matrices: %s; 8^3_4 (relator and p_l on the sheets: %s) cusp (sheet rep, degree) %s, degrees %s: im_tau_F = %s, spin traces rho_0 %s, rho_1 %s, exponential decay on all three: %s; hol_orders [ord W(M), ord W(M)^2] = %s'
      % (rel_ok, perm_ok, cus, degs, [str(v) for v in imF], tr0, tr1, decay, [ordWM, next(k for k in range(1, 13) if key((WM * WM) ** k) == key(mp.eye(3)))]))
ok['8^3_4'] = perm_ok and cus == [(0, 1), (1, 2), (2, 2)] and rel_ok and [str(v) for v in imF] == ['2*sqrt(3)', 'sqrt(3)', 'sqrt(3)'] and tr0 == [[-2, -2], [2, -2], [2, -2]] and tr1 == [[2, -2], [2, -2], [2, -2]] and decay
print('NOT COMPUTED: the 72-matrix Haar scrambling (an invariance of the construction), and the 8-orbit shell value 0.51448 (not defined on the card)')
print('RESULT:', ', '.join('%s %s' % (k_, 'holds' if v else 'fails') for k_, v in ok.items()))
sys.exit(0 if all(ok.values()) else 1)
