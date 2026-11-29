#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0093. E1: the spin lifts of (A_0, B_0) and their bijection with the theta characteristics under L and
R, the tie and sandwich identities of the descent, the box counts to 3000. E2: the theta identities through p^60, Chowla-Selberg, the 432
law and the brackets. E3: E_2_hat(omega) = 0 and the spin cancellation. E4: the level-3 Wronskian through u^180, the cube 16 and the
singular-value brackets. sympy, mpmath, the standard library.

    python3 relays/claims/banking/code/sm2_Q0093_spin.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0093_spin.py --control  # E_2_hat without its -3/(pi y) and one spin sign flipped: E1 and E3 must fail
"""
import sys
from fractions import Fraction as Fr
import sympy as sp
import mpmath as mp
CONTROL = "--control" in sys.argv
ok = {}
mm = lambda A, B: [[A[i][0] * B[0][j] + A[i][1] * B[1][j] for j in range(2)] for i in range(2)]
inv = lambda A: [[A[1][1], -A[0][1]], [-A[1][0], A[0][0]]]
sc = lambda s, A: [[s * x for x in r] for r in A]
tr = lambda A: A[0][0] + A[1][1]
L, R = [[1, 1], [0, 1]], [[1, 0], [1, 1]]
A0 = mm(L, R); B0 = inv(mm(R, L))
K = mm(mm(A0, B0), mm(inv(A0), inv(B0)))
lifts = {}
for e1 in (1, -1):
    for e2 in (1, -1):
        A, B = sc(e1, A0), sc(e2, B0)
        Kl = mm(mm(A, B), mm(inv(A), inv(B)))
        lifts[(e1, e2)] = (Kl == K, (tr(A), tr(B), tr(mm(A, B))))
Phi = {(1, 1, 1): (1, 1), (1, -1, -1): (1, 0), (-1, 1, -1): (0, 1), (-1, -1, 1): (0, 0)}
if CONTROL: Phi = {(1, 1, 1): (1, 1), (1, -1, -1): (0, 1), (-1, 1, -1): (1, 0), (-1, -1, 1): (0, 0)}
vL = lambda s: (s[0], s[2], s[0] * s[2]); vR = lambda s: (s[2], s[1], s[1] * s[2])
thL = lambda c: (c[0], (c[1] + c[0] + 1) % 2); thR = lambda c: ((c[0] + c[1] + 1) % 2, c[1])
equiv = all(Phi[vL(s)] == thL(Phi[s]) and Phi[vR(s)] == thR(Phi[s]) for s in Phi)
a, b = sp.symbols("a b")
tie = sp.expand((3 * a - 2) * (9 * b ** 2 - 3 * a - 2) - 4 + 9 * (a ** 2 + 2 * b ** 2 - 3 * a * b ** 2)) == 0
# the box |entry| <= 3000, by upward Vieta moves from the roots (descent makes every solution reachable inside the box)
Bx = 3000
def tree(seed):
    S = {seed}; st = [seed]
    moves = (lambda v: (v[0], v[2], v[0] * v[2] - v[1]), lambda v: (v[2], v[1], v[1] * v[2] - v[0]),
             lambda v: (v[0], v[0] * v[1] - v[2], v[1]), lambda v: (v[0] * v[1] - v[2], v[1], v[0]))
    while st:
        v = st.pop()
        for f in moves:
            u = f(v)
            if max(map(abs, u)) <= Bx and u not in S: S.add(u); st.append(u)
    return S
pos = tree((3, 3, 3)); mixed = tree((3, -3, -3))
print("DECISIVE: E1: K_bdry = %s (trace %d); the four lifts keep K_bdry and give traces %s; Phi equivariant under L and R: %s; tie identity "
      "(3a - 2)(9b^2 - 3a - 2) = 4 on a^2 + 2b^2 = 3ab^2: %s; solutions in the box %d: %d in the orbit of (3,3,3), %d in that of (3,-3,-3)"
      % (K, tr(K), {k: v[1] for k, v in lifts.items()}, equiv, tie, Bx, len(pos), len(mixed)))
ok["E1"] = K == [[-1, -6], [0, -1]] and all(v[0] for v in lifts.values()) and equiv and tie and [len(pos), len(mixed), len(pos) + len(mixed)] == [70, 210, 280]
# ---- E2/E3 as integer p-series to p^60
NP = 61
def ser(coeffs): return [coeffs.get(k, 0) for k in range(NP)]
th00 = ser({n * n: (2 if n else 1) for n in range(0, 9)})
th01 = ser({n * n: ((-1) ** n) * (2 if n else 1) for n in range(0, 9)})
s10 = ser({n * (n + 1): 1 for n in range(0, 9)})          # theta_10 = 2 p^(1/4) s10
def mul(x, y):
    out = [0] * NP
    for i, a_ in enumerate(x):
        if a_:
            for j, b_ in enumerate(y[:NP - i]): out[i + j] += a_ * b_
    return out
def pw(x, k):
    out = [1] + [0] * (NP - 1)
    for _ in range(k): out = mul(out, x)
    return out
prodp = [1] + [0] * (NP - 1)
for n in range(1, NP):
    f = [0] * NP; f[0] = 1
    if 2 * n < NP: f[2 * n] = -1
    prodp = mul(prodp, f)
lhs = mul(mul(pw(th00, 4), pw(th01, 4)), pw(s10, 4))       # theta_00^4 theta_01^4 theta_10^4 / (16 p)
rhs = pw(prodp, 12)
jac = [a_ - b_ - 16 * c_ for a_, b_, c_ in zip(pw(th00, 4), pw(th01, 4), [0] + mul(pw(s10, 4), [1] + [0] * (NP - 1))[:NP - 1])]
mp.mp.dps = 80
om = (-1 + 1j * mp.sqrt(3)) / 2
p = mp.exp(1j * mp.pi * om)
t00, t01, t10 = mp.jtheta(3, 0, p), mp.jtheta(4, 0, p), mp.jtheta(2, 0, p)
eta = mp.exp(1j * mp.pi * om / 12) * mp.qp(p ** 2)
cs = 3 ** (mp.mpf(1) / 8) * mp.gamma(mp.mpf(1) / 3) ** (mp.mpf(3) / 2) / (2 * mp.pi)
law = ((abs(t00) ** 4 + abs(t01) ** 4 + abs(t10) ** 4) / abs(eta) ** 4) ** 3
esys = (7 - 3 * mp.sqrt(5)) / 2; nome = mp.exp(-mp.pi * mp.sqrt(3))
print("DECISIVE: E2: theta_00^4 theta_01^4 theta_10^4 = 16 p prod (1 - p^2n)^12 through p^60: %s; |theta_00| = |theta_01| = |theta_10| at "
      "omega to %s; |eta(omega)| - 3^(1/8) Gamma(1/3)^(3/2)/(2 pi) = %s; spin-eta cube %s; exp(-l_sys) = %s, |q(omega)| = %s, ratio %s"
      % (lhs == rhs, mp.nstr(max(abs(abs(t00) - abs(t01)), abs(abs(t00) - abs(t10))), 3), mp.nstr(abs(eta) - cs, 3), mp.nstr(law, 20),
         mp.nstr(esys, 8), mp.nstr(nome, 8), mp.nstr(esys / nome, 6)))
ok["E2"] = lhs == rhs and abs(abs(t00) - abs(t01)) < mp.mpf(10) ** -70 and abs(abs(eta) - cs) < mp.mpf(10) ** -70 and abs(law - 432) < mp.mpf(10) ** -60 \
           and 145898 <= esys * 10 ** 6 <= 145899 and 4333 <= nome * 10 ** 6 <= 4334 and 33 <= esys / nome <= 34
def E2(t):
    q = mp.exp(2j * mp.pi * t)
    return 1 - 24 * mp.nsum(lambda n: q ** n / (1 - q ** n) * n, [1, mp.inf])
e2 = E2(om)
e2hat = e2 - (0 if CONTROL else 3 / (mp.pi * mp.im(om)))
print("DECISIVE: E3: E_2(omega) = %s against 2 sqrt 3/pi = %s; E_2_hat(omega) = %s; theta_00^4 - theta_01^4 - theta_10^4 = 0 through p^60: %s"
      % (mp.nstr(e2, 20), mp.nstr(2 * mp.sqrt(3) / mp.pi, 20), mp.nstr(abs(e2hat), 3), all(c == 0 for c in jac)))
ok["E3"] = abs(e2 - 2 * mp.sqrt(3) / mp.pi) < mp.mpf(10) ** -70 and abs(e2hat) < mp.mpf(10) ** -70 and all(c == 0 for c in jac)
# ---- E4: the Wronskian as a u-series to u^180
NU = 181
def userie(m, r):
    out = [0] * NU
    for k in range(-20, 21):
        if k % 3 == m and k * k < NU: out[k * k] += k ** r
    return out
def umul(x, y):
    out = [0] * NU
    for i, a_ in enumerate(x):
        if a_:
            for j, b_ in enumerate(y[:NU - i]): out[i + j] += a_ * b_
    return out
J = [[userie(m, r) for r in range(3)] for m in range(3)]
def det3(M):
    t = lambda a_, b_, c_: umul(umul(a_, b_), c_)
    terms = [(1, t(M[0][0], M[1][1], M[2][2])), (1, t(M[0][1], M[1][2], M[2][0])), (1, t(M[0][2], M[1][0], M[2][1])),
             (-1, t(M[0][2], M[1][1], M[2][0])), (-1, t(M[0][0], M[1][2], M[2][1])), (-1, t(M[0][1], M[1][0], M[2][2]))]
    out = [0] * NU
    for s_, x in terms:
        for i in range(NU): out[i] += s_ * x[i]
    return out
dJ = det3(J)
th00u = [0] * NU
for n in range(-8, 9):
    if 3 * n * n < NU: th00u[3 * n * n] += 1
pr8 = [1] + [0] * (NU - 1)
for n in range(1, NU):
    if 6 * n >= NU: break
    f = [0] * NU; f[0] = 1; f[6 * n] = -1
    for _ in range(8): pr8 = umul(pr8, f)
rhsW = [0, 0] + [2 * c for c in umul(th00u, pr8)][:NU - 2]
wr = dJ == rhsW
u = mp.exp(1j * mp.pi * om / 3)
Jw = mp.matrix([[mp.fsum(mp.mpf(k) ** r * u ** (k * k) for k in range(-30, 31) if k % 3 == m) for r in range(3)] for m in range(3)])
cube = (abs(mp.det(Jw)) / abs(eta) ** 9) ** 3
sv = sorted(mp.svd_c(Jw, compute_uv=False), reverse=True)
r2, r3 = sv[1] / sv[0], sv[2] / sv[0]
print("DECISIVE: E4: det J_Theta = 2 u^2 theta_00(u^3) prod (1 - u^6n)^8 through u^180: %s; (|det J_Theta(omega)|/|eta(omega)|^9)^3 = %s; "
      "sigma_2/sigma_1 = %s, sigma_3/sigma_1 = %s" % (wr, mp.nstr(cube, 20), mp.nstr(r2, 10), mp.nstr(r3, 10)))
ok["E4"] = wr and abs(cube - 16) < mp.mpf(10) ** -60 and 481251 <= r2 * 10 ** 6 <= 481252 and 412668 <= r3 * 10 ** 6 <= 412669
print("NOT COMPUTED: P-631's y^1 coefficient 2 pi zeta(3)/45 of the 'normalized bosonic E_2 square' (not defined in the card), the "
      "bi-unitary scramblings (invariant by construction), and the global inequality proof beyond the stated identities and the box")
print("RESULT: %s" % ", ".join("%s %s" % (k, "holds" if v else "fails") for k, v in ok.items()))
sys.exit(0 if all(ok.values()) and not CONTROL else 1)
