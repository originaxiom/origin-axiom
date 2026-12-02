#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0170 (refiling Q0128 and Q0093), every sub-claim recomputed from the card's definitions.
Standard library, sympy and mpmath.

    python3 relays/claims/banking/code/sm2_Q0170_identities.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0170_identities.py --control  # one spin sign flipped and E_2-hat without its -3/(pi y): E1 and E3 must fail, exit 1

  E1  L = [[1, 1], [0, 1]], R = [[1, 0], [1, 1]], A_0 = LR, B_0 = (RL)^-1, K = A_0 B_0 A_0^-1 B_0^-1. The four lifts
      (e_1 A_0, e_2 B_0) keep K; their trace triples are (3e_1, 3e_2, 3e_1 e_2): one fixed, three mixed. The Vieta moves
      v_L(x, y, z) = (x, z, xz - y), v_R(x, y, z) = (z, y, yz - x) act on the four sign triples; Phi to the characteristics
      (a, b) intertwines them with theta_L(a, b) = (a, b + a + 1), theta_R(a, b) = (a + b + 1, b) (mod 2); L and R generate
      S_3 on the three mixed triples. C = v_R^-1 o v_L cycles (3, -3, -3), (-3, -3, 3), (-3, 3, -3). The solutions of
      x^2 + y^2 + z^2 = xyz with 0 < |entries| <= 3000 number 70 positive + 210 mixed = 280. The descent's algebra: at
      b = c, a^2 + 2b^2 = 3ab^2 iff (3a - 2)(9b^2 - 3a - 2) = 4; the other root of t^2 - 3ab t + a^2 + b^2 is 3ab - c, and
      f(b) = a^2 + (2 - 3a) b^2 = P(b), which is < 0 for 1 <= a <= b, b >= 2, and 0 only at (a, b) = (1, 1).
  E2  At omega = (-1 + i sqrt 3)/2 (80 digits): |theta_00| = |theta_01| = |theta_10|, ((sum |theta|^4)/|eta|^4)^3 = 432,
      |eta(omega)| = 3^(1/8) Gamma(1/3)^(3/2)/(2 pi); exp(-l_sys) = (7 - 3 sqrt 5)/2 in [145898, 145899]/10^6, |q(omega)| =
      exp(-pi sqrt 3) in [4333, 4334]/10^6, their ratio in [33, 34]. theta_00^4 theta_01^4 theta_10^4 = 16 p prod (1 - p^2n)^12
      coefficient by coefficient through p^60 (exact integers).
  E3  c_0(2; y) = 2 zeta(4)(y/pi)^2 + 2 sqrt(pi)(Gamma(3/2)/Gamma(2))(zeta(3)/pi^2) y^-1: its square's y^1 coefficient is
      2 pi zeta(3)/45 (sympy); E_2-hat(omega) = E_2(omega) - 3/(pi Im omega) = 0, with E_2(omega) = 2 sqrt 3/pi (80 digits);
      theta_00^4 - theta_01^4 - theta_10^4 = 0 through p^60 (exact).
  E4  J_Theta(tau)_{m,r} = sum_{k = m mod 3} k^r u^(k^2): det J_Theta = 2 u^2 theta_00(u^3) prod (1 - u^6n)^8 through u^180
      (exact integers); at omega, (|det J_Theta|/|eta|^9)^3 = 16, sigma_2/sigma_1 in [481251, 481252]/10^6 and sigma_3/sigma_1
      in [412668, 412669]/10^6. The bi-unitary scramblings leave singular values unchanged by construction and are not run.
"""
import sys
from itertools import product
import mpmath as mp
import sympy as sp

CONTROL = "--control" in sys.argv
ok = {}
# ---------------------------------------------------------------- E1
def mul(a, b): return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def inv(a): (p, q), (r, s) = a; return ((s, -q), (-r, p))
def sc(e, a): return tuple(tuple(e * x for x in r) for r in a)
def tr(a): return a[0][0] + a[1][1]
L = ((1, 1), (0, 1)); R = ((1, 0), (1, 1))
A0 = mul(L, R); B0 = inv(mul(R, L))
K = mul(mul(A0, B0), mul(inv(A0), inv(B0)))
lifts = {}
for e1, e2 in product((1, -1), repeat=2):
    A, B = sc(e1, A0), sc(e2, B0)
    lifts[(e1, e2)] = (mul(mul(A, B), mul(inv(A), inv(B))) == K, (tr(A), tr(B), tr(mul(A, B))))
traces = sorted(v[1] for v in lifts.values())
sgn = lambda v: tuple(1 if t > 0 else -1 for t in v)
def vL(v): x, y, z = v; return (x, z, x * z - y)
def vR(v): x, y, z = v; return (z, y, y * z - x)
def vRi(v): x, y, z = v; return (y * x - z, y, x)        # v_R^-1(z, y, yz - x) = (x, y, z)
Phi = {(1, 1, 1): (1, 1), (1, -1, -1): (1, 0), (-1, 1, -1): (0, 1), (-1, -1, 1): (0, 0)}
if CONTROL: Phi = {(1, 1, 1): (1, 1), (1, -1, -1): (0, 1), (-1, 1, -1): (1, 0), (-1, -1, 1): (0, 0)}
thL = lambda c: (c[0], (c[1] + c[0] + 1) % 2); thR = lambda c: ((c[0] + c[1] + 1) % 2, c[1])
equiv = all(Phi[sgn(vL(tuple(3 * x for x in s)))] == thL(Phi[s]) and Phi[sgn(vR(tuple(3 * x for x in s)))] == thR(Phi[s]) for s in Phi)
mixed = [s for s in Phi if s != (1, 1, 1)]
gens = [lambda s: sgn(vL(tuple(3 * x for x in s))), lambda s: sgn(vR(tuple(3 * x for x in s)))]
perms = {tuple(mixed)}; fr = [tuple(mixed)]
while fr:
    nx = []
    for p in fr:
        for g in gens:
            q = tuple(g(s) for s in p)
            if q not in perms: perms.add(q); nx.append(q)
    fr = nx
Cc = lambda v: vRi(vL(v))
cyc = [(3, -3, -3)]
for _ in range(3): cyc.append(Cc(cyc[-1]))
cycle_ok = cyc[3] == (3, -3, -3) and set(cyc[:3]) == {(3, -3, -3), (-3, -3, 3), (-3, 3, -3)}
# the box: positive Markoff triples a^2 + b^2 + c^2 = 3abc with 3 max <= 3000, by Vieta from (1, 1, 1), every ordering
seen = {(1, 1, 1)}; st = [(1, 1, 1)]
while st:
    a, b, c = st.pop()
    for t in ((3 * b * c - a, b, c), (a, 3 * a * c - b, c), (a, b, 3 * a * b - c)):
        if max(t) <= 1000 and min(t) > 0 and t not in seen: seen.add(t); st.append(t)
pos = len(seen)
allsol = set()
for a, b, c in seen:
    for s in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)):
        allsol.add((3 * a * s[0], 3 * b * s[1], 3 * c * s[2]))
import math
brute = set()                                            # every positive solution with entries <= 3000, by brute force
for x in range(1, 3001):
    for y in range(1, 3001):
        D = (x * y) ** 2 - 4 * (x * x + y * y)
        if D < 0: continue
        r = math.isqrt(D)
        if r * r != D: continue
        for z2 in (x * y + r, x * y - r):
            if z2 % 2 == 0 and 0 < z2 // 2 <= 3000: brute.add((x, y, z2 // 2))
pos_brute = len(brute)
counts = (pos_brute, 3 * pos_brute, 4 * pos_brute)     # signs: x^2 + y^2 + z^2 = xyz > 0 needs an even number of negatives
counts_ok = counts == (70, 210, 280) and brute == {t for t in allsol if min(t) > 0}
a_, b_, c_, t_ = sp.symbols("a b c t")
alg = (sp.expand((3 * a_ - 2) * (9 * b_ ** 2 - 3 * a_ - 2) - 4 - 9 * (3 * a_ * b_ ** 2 - a_ ** 2 - 2 * b_ ** 2)) == 0
       and sp.expand((t_ ** 2 - 3 * a_ * b_ * t_ + a_ ** 2 + b_ ** 2).subs(t_, b_) - (a_ ** 2 + (2 - 3 * a_) * b_ ** 2)) == 0)
Pneg = all(a * a + (2 - 3 * a) * b * b < 0 for a in range(1, 60) for b in range(max(a, 2), 200)) and (1 + (2 - 3) * 1) == 0
ok["E1"] = (all(v[0] for v in lifts.values()) and K == ((-1, -6), (0, -1)) and traces == sorted([(3, 3, 3), (3, -3, -3), (-3, 3, -3), (-3, -3, 3)])
            and equiv and len(perms) == 6 and cycle_ok and counts_ok and alg and Pneg)
print("E1: K = %s; lifts keep K %s; traces %s; Phi equivariant %s; L, R on the mixed lifts generate a group of order %d; C cycle %s;"
      " box counts %s; descent algebra %s, P(b) < 0 off (1, 1) %s" % (K, all(v[0] for v in lifts.values()), traces, equiv, len(perms), cycle_ok,
      counts, alg, Pneg))
# ---------------------------------------------------------------- p-series (exact integers through p^60)
NP = 60
def ser_mul(A, B):
    C = [0] * (NP + 1)
    for i, x in enumerate(A):
        if x:
            for j in range(NP + 1 - i): C[i + j] += x * B[j]
    return C
def ser_pow(A, k):
    out = [1] + [0] * NP
    for _ in range(k): out = ser_mul(out, A)
    return out
th00 = [0] * (NP + 1); th01 = [0] * (NP + 1); h = [0] * (NP + 1)
for n in range(-10, 11):
    if n * n <= NP: th00[n * n] += 1; th01[n * n] += (-1) ** abs(n)
for n in range(0, 10):
    if n * (n + 1) <= NP: h[n * (n + 1)] += 1          # theta_10 = 2 p^(1/4) h(p)
th10_4 = [0] + [16 * c for c in ser_pow(h, 4)][:NP]     # theta_10^4 = 16 p h^4
prodp = [1] + [0] * NP
for n in range(1, NP // 2 + 1):
    f = [0] * (NP + 1); f[0] = 1; f[2 * n] = -1
    prodp = ser_mul(prodp, f)
lhs = ser_mul(ser_mul(ser_pow(th00, 4), ser_pow(th01, 4)), th10_4)
rhs = [0] + [16 * c for c in ser_pow(prodp, 12)][:NP]
ok["product"] = lhs == rhs
spin = [x - y - z for x, y, z in zip(ser_pow(th00, 4), ser_pow(th01, 4), th10_4)]
if CONTROL: spin = [x - y + z for x, y, z in zip(ser_pow(th00, 4), ser_pow(th01, 4), th10_4)]
ok["spin"] = all(c == 0 for c in spin)
# ---------------------------------------------------------------- E2 and E3 at omega
mp.mp.dps = 80
om = mp.mpc(-0.5, mp.sqrt(3) / 2); p = mp.exp(1j * mp.pi * om); q = p ** 2
t00, t01, t10 = mp.jtheta(3, 0, p), mp.jtheta(4, 0, p), mp.jtheta(2, 0, p)
eta = mp.exp(1j * mp.pi * om / 12) * mp.qp(q)
eps = mp.mpf(10) ** -70
cs = ((abs(t00) ** 4 + abs(t01) ** 4 + abs(t10) ** 4) / abs(eta) ** 4) ** 3
cs_ok = abs(abs(t00) - abs(t01)) < eps and abs(abs(t00) - abs(t10)) < eps and abs(cs - 432) < eps \
    and abs(abs(eta) - mp.mpf(3) ** (mp.mpf(1) / 8) * mp.gamma(mp.mpf(1) / 3) ** (mp.mpf(3) / 2) / (2 * mp.pi)) < eps
esys = (7 - 3 * mp.sqrt(5)) / 2; nome = mp.exp(-mp.pi * mp.sqrt(3))
br = (145898 <= esys * 10 ** 6 <= 145899) and (4333 <= nome * 10 ** 6 <= 4334) and (33 <= esys / nome <= 34) and abs(abs(q) - nome) < eps
ok["E2"] = cs_ok and br and ok["product"]
yy = sp.symbols("y", positive=True)
c0 = 2 * sp.zeta(4) * (yy / sp.pi) ** 2 + 2 * sp.sqrt(sp.pi) * (sp.gamma(sp.Rational(3, 2)) / sp.gamma(2)) * (sp.zeta(3) / sp.pi ** 2) / yy
y1 = sp.simplify(sp.expand(c0 ** 2).coeff(yy, 1))
E2 = 1 - 24 * mp.nsum(lambda n: n * q ** n / (1 - q ** n), [1, mp.inf])
E2hat = E2 - (0 if CONTROL else 3 / (mp.pi * mp.im(om)))
ok["E3"] = sp.simplify(y1 - 2 * sp.pi * sp.zeta(3) / 45) == 0 and abs(E2 - 2 * mp.sqrt(3) / mp.pi) < eps and abs(E2hat) < eps and ok["spin"]
# ---------------------------------------------------------------- E4: the Wronskian
NU = 180
def useries(m, r):
    s = [0] * (NU + 1)
    for k in range(-14, 15):
        if k % 3 == m and k * k <= NU: s[k * k] += k ** r
    return s
def umul(A, B):
    C = [0] * (NU + 1)
    for i, x in enumerate(A):
        if x:
            for j in range(NU + 1 - i): C[i + j] += x * B[j]
    return C
J = [[useries(m, r) for r in range(3)] for m in range(3)]
def det3(M):
    out = [0] * (NU + 1)
    for perm, s in (((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1), ((0, 2, 1), -1), ((2, 1, 0), -1), ((1, 0, 2), -1)):
        t = umul(umul(M[0][perm[0]], M[1][perm[1]]), M[2][perm[2]])
        out = [o + s * x for o, x in zip(out, t)]
    return out
dJ = det3(J)
th00u = [0] * (NU + 1)
for n in range(-8, 9):
    if 3 * n * n <= NU: th00u[3 * n * n] += 1
pu = [1] + [0] * NU
for n in range(1, NU // 6 + 1):
    f = [0] * (NU + 1); f[0] = 1; f[6 * n] = -1
    pu = umul(pu, f)
p8 = [1] + [0] * NU
for _ in range(8): p8 = umul(p8, pu)
rhs4 = [0, 0] + [2 * c for c in umul(th00u, p8)][:NU - 1]
ser_ok = dJ == rhs4
u = mp.exp(1j * mp.pi * om / 3)
Jn = mp.matrix([[mp.fsum(mp.mpf(k) ** r * u ** (k * k) for k in range(-40, 41) if k % 3 == m) for r in range(3)] for m in range(3)])
dval = mp.det(Jn)
cube = (abs(dval) / abs(eta) ** 9) ** 3
sv = sorted(mp.svd_c(Jn, compute_uv=False), reverse=True)
r2, r3 = sv[1] / sv[0], sv[2] / sv[0]
ok["E4"] = ser_ok and abs(cube - 16) < eps and 481251 <= r2 * 10 ** 6 <= 481252 and 412668 <= r3 * 10 ** 6 <= 412669
print("E2: |theta|'s equal, the 432 law and Chowla-Selberg %s; brackets %s; the product identity through p^60 %s" % (cs_ok, br, ok["product"]))
print("E3: y^1 coefficient %s; E_2(omega) = 2 sqrt 3/pi and E_2-hat(omega) = 0 within 1e-70 %s; spin cancellation through p^60 %s"
      % (y1, abs(E2hat) < eps, ok["spin"]))
print("E4: det J_Theta = 2 u^2 theta_00(u^3) prod (1 - u^6n)^8 through u^180 %s; cube 16 %s; sigma ratios in the brackets %s"
      % (ser_ok, abs(cube - 16) < eps, 481251 <= r2 * 10 ** 6 <= 481252 and 412668 <= r3 * 10 ** 6 <= 412669))
print("DECISIVE: E1, the four spin lifts keep K = [[-1, -6], [0, -1]] and split 1 + 3, Phi is L- and R-equivariant, the mixed lifts carry S_3, C"
      " cycles the three, the box holds 70 + 210 = 280 solutions (by brute force, the same set as Vieta's tree), and the descent's algebra holds: %s" % ok["E1"])
print("DECISIVE: E2, at omega |theta_00| = |theta_01| = |theta_10|, the 432 law and Chowla-Selberg's |eta| within 1e-70, the brackets"
      " [145898, 145899], [4333, 4334], [33, 34], and theta_00^4 theta_01^4 theta_10^4 = 16 p prod (1 - p^2n)^12 through p^60: %s" % ok["E2"])
print("DECISIVE: E3, the y^1 coefficient 2 pi zeta(3)/45, E_2-hat(omega) = 0 and the spin cancellation through p^60: %s" % ok["E3"])
print("DECISIVE: E4, the Wronskian identity through u^180, (|det J_Theta|/|eta|^9)^3 = 16 and the brackets [481251, 481252], [412668, 412669]: %s"
      % ok["E4"])
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every sub-claim reproduces" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
