"""sm2 (fam1-v1-unset-05): recomputation of Q0112 from the card's definitions alone (mpmath, exact rationals, standard library).
Run: python3 relays/claims/banking/code/sm2_Q0112_genus15.py [--control]
Theta vectors at 40 digits; the q-series identities exactly in Fractions through q^4. Decisive lines print counts, booleans and
values to 10 digits; residuals are compared with 1e-30 (the card's own thresholds, 1e-35 to 1e-40, are at its 45 digits).
Control: L'_15's cosets taken along (4/15, +1/15), not (4/15, -1/15), and D = ser[7] - ser[2] in place of ser[7] + ser[2]."""
import sys, itertools
from fractions import Fraction as Fr
import mpmath as mp
mp.mp.dps = 40
CTRL = '--control' in sys.argv
ok = {}
s15 = mp.sqrt(15)
CLASSES = {'L_15': (lambda u, v: u * u + u * v + 4 * v * v, (Fr(8, 15), Fr(-1, 15)), (1 + 1j * s15) / 2),
           "L'_15": (lambda u, v: 2 * u * u + u * v + 2 * v * v, (Fr(4, 15), Fr(1 if CTRL else -1, 15)), (1 + 1j * s15) / 4)}
RNG = range(-11, 12)
def coset(g, j): return (Fr(j) * g[0]) % 1, (Fr(j) * g[1]) % 1
def theta(cls, tau):
    Q, g, gam = CLASSES[cls]; ev, od = [], []
    for j in range(15):
        c = coset(g, j); se = so = mp.mpc(0)
        for m, n in itertools.product(RNG, RNG):
            u, v = m + c[0], n + c[1]; t = mp.exp(2j * mp.pi * tau * mp.mpf(Q(u, v).numerator) / Q(u, v).denominator)
            se += t; so += (mp.mpf(u.numerator) / u.denominator + mp.mpf(v.numerator) / v.denominator * gam) * t
        ev.append(se); od.append(so)
    return ev, od
def crt(vec):
    M = mp.matrix(3, 5)
    for j in range(15): M[j % 3, j % 5] = vec[j]
    return M
def svd(M):
    U, S, V = mp.svd_c(M)
    order = sorted(range(len(S)), key=lambda k: -S[k])
    return [S[k] for k in order], mp.matrix([[U[i, k] for k in order] for i in range(3)])
def frame(cls, tau):
    ev, od = theta(cls, tau)
    se, Ue = svd(crt(ev)); so, Uo = svd(crt(od))
    V = Ue.H * Uo
    J = mp.im(V[0, 0] * V[1, 1] * mp.conj(V[0, 1]) * mp.conj(V[1, 0]))
    return {'even': se, 'odd': so, 'absV': [[abs(V[i, k]) for k in range(3)] for i in range(3)], 'J': J, 'vec': (ev, od)}
t0 = mp.mpc('0.23', '1.37')
F = {c: frame(c, t0) for c in CLASSES}
r10 = lambda x: mp.nstr(x, 10)
tiny = mp.mpf(10) ** -30
rows = {}
for c in CLASSES:
    rows[c] = {b: ('below 1e-30' if F[c][b][2] / F[c][b][0] < tiny else r10(F[c][b][2] / F[c][b][0]), F[c][b][2] / F[c][b][0] < tiny) for b in ('even', 'odd')}
print('DECISIVE: at tau_0 = 23/100 + 137/100 i, sv_2/sv_0 of the CRT 3 x 5 matrices (value, below 1e-30): %s' % rows)
ok['ranks'] = (rows['L_15']['even'] == ('0.5684718084', False) and rows['L_15']['odd'][1]
               and rows["L'_15"]['odd'] == ('0.5971020071', False) and rows["L'_15"]['even'][1])
# the swap isometry on L'_15
Q2, g2, _ = CLASSES["L'_15"]
swap_cos = all(coset(g2, (-4 * j) % 15) == (coset(g2, j)[1], coset(g2, j)[0]) for j in range(15))
ev2 = F["L'_15"]['vec'][0]
swap_vec = max(abs(ev2[j] - ev2[(-4 * j) % 15]) for j in range(15)) < tiny
crt_form = all(((-4 * j) % 15) % 3 == (-j) % 3 and ((-4 * j) % 15) % 5 == j % 5 for j in range(15))
print("DECISIVE: L'_15: (u, v) -> (v, u) carries coset j to coset -4j mod 15: %s; Th^even_j = Th^even_(-4j) to 1e-30: %s; j -> -4j is the flip on j mod 3 and the identity on j mod 5: %s"
      % (swap_cos, swap_vec, crt_form))
ok['swap'] = swap_cos and swap_vec and crt_form
# SL(2, Z) and Haar invariance, and J
drift = {}
for c in CLASSES:
    d = mp.mpf(0)
    for t in (t0 + 1, -1 / t0):
        G = frame(c, t)
        for b in ('even', 'odd'):
            d = max(d, max(abs(G[b][k] / G[b][0] - F[c][b][k] / F[c][b][0]) for k in range(3)))
        d = max(d, max(abs(G['absV'][i][k] - F[c]['absV'][i][k]) for i in range(3) for k in range(3)))
    drift[c] = d < tiny
rng_state = [12345]
def rnd():
    rng_state[0] = (rng_state[0] * 6364136223846793005 + 1442695040888963407) % 2 ** 64; return mp.mpf(rng_state[0]) / 2 ** 64 - mp.mpf(1) / 2
def haar(n):
    A = mp.matrix([[mp.mpc(rnd(), rnd()) for _ in range(n)] for _ in range(n)]); Q, R = mp.qr(A); return Q
haar_ok = {}
for c in CLASSES:
    ev, od = F[c]['vec']; Me, Mo = crt(ev), crt(od); d = mp.mpf(0)
    for _ in range(10):
        W, Xe, Xo = haar(3), haar(5), haar(5)
        se, Ue = svd(W * Me * Xe); so, Uo = svd(W * Mo * Xo); V = Ue.H * Uo
        d = max(d, max(abs(se[k] - F[c]['even'][k]) for k in range(3)), max(abs(so[k] - F[c]['odd'][k]) for k in range(3)),
                max(abs(abs(V[i, k]) - F[c]['absV'][i][k]) for i in range(3) for k in range(3)))
    haar_ok[c] = d < tiny
Js = {c: abs(F[c]['J']) < tiny for c in CLASSES}
print('DECISIVE: singular-value ratios and |V| unchanged under T and S at tau_0 (to 1e-30): %s; under 10 Haar trials U(3) x U(5) x U(5): %s; |J| below 1e-30: %s'
      % (drift, haar_ok, Js))
ok['invariance'] = all(drift.values()) and all(haar_ok.values()) and all(Js.values())
# the exact q-series in Q[[q^(1/15)]] through q^4
CUT = 4
def series(Qf, g, weight):
    out = {}
    for j in range(15):
        c = coset(g, j); s = {}
        for m, n in itertools.product(range(-8, 9), range(-8, 9)):
            u, v = m + c[0], n + c[1]; e = Qf(u, v)
            if e <= CUT: s[e] = s.get(e, 0) + weight(u, v)
        out[j] = {e: x for e, x in s.items() if x != 0}
    return out
def add(a, b, sgn=1):
    s = dict(a)
    for e, x in b.items(): s[e] = s.get(e, 0) + sgn * x
    return {e: x for e, x in s.items() if x != 0}
def mul(a, b):
    s = {}
    for e1, x1 in a.items():
        for e2, x2 in b.items():
            if e1 + e2 <= CUT: s[e1 + e2] = s.get(e1 + e2, 0) + x1 * x2
    return {e: x for e, x in s.items() if x != 0}
ser = series(CLASSES['L_15'][0], CLASSES['L_15'][1], lambda u, v: v)
TA = series(lambda u, v: u * u + u * v + v * v, (Fr(2, 3), Fr(-1, 3)), lambda u, v: 1)
A, B, C = ser[6], ser[3], add(ser[1], ser[4], -1)
D = add(ser[7], ser[2], -1 if CTRL else 1)
id1 = add(mul(A, D), mul(B, C)); id2 = add(mul(B, TA[0]), mul(D, TA[1]), -1); id3 = add(mul(A, TA[0]), mul(C, TA[1]))
sizes = {'A D': len(mul(A, D)), 'B C': len(mul(B, C)), 'B T_0': len(mul(B, TA[0])), 'A T_0': len(mul(A, TA[0]))}
print('DECISIVE: in Q[[q^(1/15)]] through q^4 (exact rationals): nonzero terms of A D + B C, B T_0 - D T_1, A T_0 + C T_1: %s; terms in the products (so the identities are not empty): %s'
      % ([len(id1), len(id2), len(id3)], sizes))
ok['q-series'] = not id1 and not id2 and not id3 and min(sizes.values()) > 0
print('RESULT:', ', '.join('%s %s' % (k, 'holds' if v else 'fails') for k, v in ok.items()))
sys.exit(0 if all(ok.values()) else 1)
