#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0128 (fam3-v1-high-01; it refiles Q0093): a second computation in other
code. It imports nothing of the producer's and reads no file of theirs.

    python3 relays/chat1_2026-11-30_peer_q0128/q0128_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-11-30_peer_q0128/q0128_check.py --control    # every plant at once; exits 1 if all caught
    python3 relays/chat1_2026-11-30_peer_q0128/q0128_check.py --plant Y3   # one plant alone (Y1-Y4); exits 1 if caught

WHAT THIS SEAT KNEW BEFORE. It read the card through the mask, so its visible numbers were known, as a peer's are. It
has not checked Q0093 or this card before. The identities are classical (Markoff's descent, Jacobi's
theta_3^4 = theta_2^4 + theta_4^4 and theta_2 theta_3 theta_4 = 2 eta^3, the Chowla-Selberg value at omega,
E_2(omega) = 2 sqrt 3 / pi), so the outcomes were expected. This seat is not blind to the mass ratios (W-L1); nothing
here touches them.

THE DEFINITIONS USED: the card's, as this seat's masked copy shows them. L = [[1, 1], [0, 1]], R = [[1, 0], [1, 1]],
A_0 = L R, B_0 = (R L)^-1, K = A_0 B_0 A_0^-1 B_0^-1. Nielsen moves n_L(A, B) = (A, B A), n_R(A, B) = (B A, B). Lifts
(A, B) = (e1 A_0, e2 B_0), sign triple s = (e1, e2, e1 e2); Phi(1, 1, 1) = (1, 1), Phi(1, -1, -1) = (1, 0),
Phi(-1, 1, -1) = (0, 1), Phi(-1, -1, 1) = (0, 0). theta_[a, b](z | tau) = sum_n exp(pi i (n + a/2)^2 tau +
2 pi i (n + a/2)(z + b/2)); theta_L(a, b) = (a, (b + a + 1) mod 2), theta_R(a, b) = ((a + b + 1) mod 2, b). This seat
reads "the modular permutation under M" as: theta_[c](z / (g tau + d) | M tau) exp(-pi i g z^2 / (g tau + d)) is a
z-independent multiple of theta_[theta_M(c)](z | tau), for M = [[al, be], [g, d]] acting by Moebius maps (so L is
tau -> tau + 1 and R is tau -> tau / (tau + 1)). theta_00, theta_01, theta_10 = theta_[0, 0], theta_[0, 1],
theta_[1, 0] at z = 0. omega = (-1 + i sqrt 3)/2; p = exp(pi i tau), q = p^2, u = exp(pi i tau / 3);
eta = p^(1/12) prod (1 - p^(2n)); E_2 = 1 - 24 sum sigma(n) q^n, E_2_hat = E_2 - 3 / (pi Im tau);
c_0(2; y) = 2 zeta(4) (y / pi)^2 + 2 sqrt(pi) (Gamma(3/2) / Gamma(2)) (zeta(3) / pi^2) y^-1;
J_Theta(tau)_{m, r} = sum over k = m mod 3 of k^r u^(k^2), m, r = 0, 1, 2. Precision: 90 digits.

THE CONDITION, written before any of this was run. The card holds where this seat checks it if and only if Y1 to Y4
all hold:
  Y1. K = [[-1, -6], [0, -1]] (trace -2) for every lift; the lifts' traces are 3 s, (3, 3, 3) for s = (1, 1, 1) and the
      three mixed triples otherwise; n_L and n_R permute the four sign triples (computed from the matrices), fixing (1,
      1, 1) and acting on the three mixed ones as S_3 (order 6); Phi n_X = theta_X Phi on all four triples for X = L, R;
      theta_L and theta_R are the modular permutations under L and R in this seat's reading (z-independence within 1e-40
      at three z, at tau = 0.1 + 1.3 i, for all four characteristics); in |entries| <= 3000 the nonzero integer
      solutions of x^2 + y^2 + z^2 = x y z number 280: 70 with all entries positive, 210 mixed; every mixed one descends
      by Vieta moves (replacing the entry of largest size by its partner) to one of (3, -3, -3), (-3, 3, -3), (-3, -3,
      3); and (3a - 2)(9b^2 - 3a - 2) = 4 - 9 (a^2 + 2 b^2 - 3 a b^2) identically, its only positive integer solution
      with a <= b being a = b = 1.
  Y2. At tau = omega, |theta_00| = |theta_01| = |theta_10| within 1e-70; |eta(omega)| = 3^(1/8) Gamma(1/3)^(3/2) / (2
      pi) within 1e-70; ((|theta_00|^4 + |theta_01|^4 + |theta_10|^4) / |eta|^4)^3 = 432 within 1e-60; and exp(-2
      arccosh(3/2)) = (7 - 3 sqrt 5)/2 lies in [0.145898, 0.145899], exp(-pi sqrt 3) in [0.004333, 0.004334], their
      ratio in [33, 34].
  Y3. The y^1 coefficient of c_0(2; y)^2 is 2 pi zeta(3) / 45 (exact, sympy), nonzero; E_2(omega) = 2 sqrt 3 / pi and
      E_2_hat(omega) = 0 within 1e-70; and as p-series through p^60 every coefficient of theta_00^4 - theta_01^4 -
      theta_10^4 is 0 and theta_00^4 theta_01^4 theta_10^4 = 16 p prod (1 - p^(2n))^12.
  Y4. As u-series through u^180, det J_Theta = 2 u^2 theta_00(u^3) prod (1 - u^(6n))^8; at omega,
      (|det J_Theta| / |eta|^9)^3 = 16 within 1e-60; sigma_2 / sigma_1 in [0.481251, 0.481252] and sigma_3 / sigma_1 in
      [0.412668, 0.412669]; and the singular values are unchanged within 1e-60 under U_L J U_R^H for three fixed pairs
      of unitaries.
  A failure is a fault in the card as this seat reads it, or in this seat's reading; the note says which.
Information lines, outside the verdict: the multipliers in Y1's modular check, the values at omega, the singular
values.

PRIOR, by hand, before the run: all of Y1 to Y4 hold (classical identities; the counts 70, 210, 280 from the card).

NOT CHECKED HERE: the card's global Z^3 proof as a proof (checked here: its two algebraic steps, the exhaustive box,
and the descent on it); the card's 10^6 enclosures as certified intervals (checked here as values at 90 digits); the
non-holomorphic Eisenstein series itself (Y3 checks the card's c_0 formula's y^1 coefficient, not that c_0 is the
lattice sum's constant term); the card's five Haar trials and the Householder scrambling (three fixed unitary pairs
here); its second computation and controls.
"""
import math
import random
import sys

import mpmath as mp
import numpy as np
import sympy as sp

PLANTS = {"Y1", "Y2", "Y3", "Y4"}
if "--control" in sys.argv:
    PLANT = set(PLANTS)
elif "--plant" in sys.argv:
    PLANT = {sys.argv[sys.argv.index("--plant") + 1]}
    assert PLANT <= PLANTS
else:
    PLANT = set()
mp.mp.dps = 90


def say(text):
    print("DECISIVE: " + text, flush=True)


def info(text):
    print("  " + text, flush=True)


# ---------------------------------------------------------------- Y1
def mat(a):
    return sp.Matrix(a)


def theta_char(a, b, z, tau, N=60):
    tot = mp.mpc(0)
    for n in range(-N, N + 1):
        x = n + mp.mpf(a) / 2
        tot += mp.exp(1j * mp.pi * x * x * tau + 2j * mp.pi * x * (z + mp.mpf(b) / 2))
    return tot


def y1():
    L, R = mat([[1, 1], [0, 1]]), mat([[1, 0], [1, 1]])
    A0, B0 = L * R, (R * L).inv()
    K0 = A0 * B0 * A0.inv() * B0.inv()
    kok = K0 == mat([[-1, -6], [0, -1]]) and K0.trace() == -2
    PHI = {(1, 1, 1): (1, 1), (1, -1, -1): (1, 0), (-1, 1, -1): (0, 1), (-1, -1, 1): (0, 0)}
    if "Y1" in PLANT:                                     # wrong on purpose (Y1): two images of Phi swapped
        PHI = {(1, 1, 1): (1, 1), (1, -1, -1): (0, 1), (-1, 1, -1): (1, 0), (-1, -1, 1): (0, 0)}
    tL = lambda c: (c[0], (c[1] + c[0] + 1) % 2)          # noqa: E731
    tR = lambda c: ((c[0] + c[1] + 1) % 2, c[1])          # noqa: E731

    lifts, traces_ok, k_ok = {}, True, kok
    for e1 in (1, -1):
        for e2 in (1, -1):
            A, B = e1 * A0, e2 * B0
            s = (e1, e2, e1 * e2)
            tr = (A.trace(), B.trace(), (A * B).trace())
            traces_ok = traces_ok and tr == tuple(3 * x for x in s)
            k_ok = k_ok and (A * B * A.inv() * B.inv()) == K0
            lifts[s] = (A, B)
    # the moves on sign triples, from the matrices: apply the Nielsen move to the lift and to the unsigned pair, and
    # read the signs of the new pair against the moved unsigned pair
    def move(X, A, B):
        return (A, B * A) if X == "L" else (B * A, B)

    act = {}
    for X in ("L", "R"):
        A0m, B0m = move(X, A0, B0)
        perm = {}
        for s, (A, B) in lifts.items():
            Am, Bm = move(X, A, B)
            e1 = 1 if Am == A0m else (-1 if Am == -A0m else None)
            e2 = 1 if Bm == B0m else (-1 if Bm == -B0m else None)
            perm[s] = (e1, e2, e1 * e2) if e1 and e2 else None
        act[X] = perm
    perm_ok = all(v in lifts for X in act for v in act[X].values())
    fix = all(act[X][(1, 1, 1)] == (1, 1, 1) for X in act)
    mixed = [s for s in lifts if s != (1, 1, 1)]
    grp, frontier = {tuple(mixed)}, [tuple(mixed)]
    while frontier:
        cur = frontier.pop()
        for X in act:
            nxt = tuple(act[X][s] for s in cur)
            if nxt not in grp:
                grp.add(nxt)
                frontier.append(nxt)
    s3 = len(grp) == 6
    equi = all(PHI[act["L"][s]] == tL(PHI[s]) and PHI[act["R"][s]] == tR(PHI[s]) for s in lifts)
    # the modular permutations, in this seat's reading
    tau = mp.mpc("0.1", "1.3")
    zs = [mp.mpc("0.13", "0.07"), mp.mpc("0.31", "-0.05"), mp.mpc("-0.22", "0.11")]
    modok = True
    for (M, f) in ((((1, 1), (0, 1)), tL), (((1, 0), (1, 1)), tR)):
        (al, be), (g, d) = M
        tp = (al * tau + be) / (g * tau + d)
        for c in [(0, 0), (0, 1), (1, 0), (1, 1)]:
            c2 = f(c)
            rat = [theta_char(c[0], c[1], z / (g * tau + d), tp) * mp.exp(-1j * mp.pi * g * z * z / (g * tau + d))
                   / theta_char(c2[0], c2[1], z, tau) for z in zs]
            same = all(abs(r - rat[0]) < mp.mpf("1e-40") for r in rat)
            modok = modok and same
            info("modular check %s, characteristic %s -> %s: multiplier %s, z-independent %s"
                 % ("L" if g == 0 else "R", c, c2, mp.nstr(rat[0], 12), same))
    # the box
    xs = np.arange(-3000, 3001, dtype=np.int64)
    sols = set()
    for x in range(-3000, 3001):
        if x == 0:
            continue
        y = xs[xs != 0]
        disc = (x * y) ** 2 - 4 * (x * x + y * y)
        good = disc >= 0
        y, disc = y[good], disc[good]
        r = np.floor(np.sqrt(disc.astype(np.float64))).astype(np.int64)
        for dr in (-1, 0, 1):
            rr = r + dr
            hit = rr * rr == disc
            for yy, sq in zip(y[hit], rr[hit]):
                for zz in ((x * yy + sq) // 2, (x * yy - sq) // 2):
                    if (x * yy + sq) % 2 == 0 and zz != 0 and abs(zz) <= 3000 and \
                            x * x + yy * yy + zz * zz == x * yy * zz:
                        sols.add((int(x), int(yy), int(zz)))
    pos = [t for t in sols if min(t) > 0]
    mix = [t for t in sols if min(t) < 0]
    base = {(3, -3, -3), (-3, 3, -3), (-3, -3, 3)}
    desc_ok = True
    for t in mix:
        t = list(t)
        for _ in range(10000):
            if tuple(t) in base:
                break
            i = max(range(3), key=lambda j: abs(t[j]))
            j, k = [m for m in range(3) if m != i]
            t[i] = t[j] * t[k] - t[i]
        desc_ok = desc_ok and tuple(t) in base
    a, b = sp.symbols("a b")
    ident = sp.expand((3 * a - 2) * (9 * b ** 2 - 3 * a - 2) - (4 - 9 * (a ** 2 + 2 * b ** 2 - 3 * a * b ** 2))) == 0
    sol = [(aa, bb) for aa in range(1, 50) for bb in range(aa, 50) if (3 * aa - 2) * (9 * bb * bb - 3 * aa - 2) == 4]
    cands = []                                            # 3a - 2 is a positive divisor d of 4, so a <= 2
    for d in (1, 2, 4):
        if (d + 2) % 3 == 0:
            aa = (d + 2) // 3
            rhs = 4 // d + 3 * aa + 2                     # 9 b^2 = 4/d + 3a + 2
            if rhs % 9 == 0 and math.isqrt(rhs // 9) ** 2 == rhs // 9 and math.isqrt(rhs // 9) >= aa:
                cands.append((aa, math.isqrt(rhs // 9)))
    unique = sol == [(1, 1)] and cands == [(1, 1)]
    counts = (len(pos), len(mix), len(sols))
    ok = (k_ok and traces_ok and perm_ok and fix and s3 and equi and modok and counts == (70, 210, 280) and desc_ok
          and ident and unique)
    say("Y1 K as stated for every lift %s; traces 3 s %s; the moves permute the triples %s, fix (1, 1, 1) %s, S_3 on "
        "the mixed %s; Phi equivariant %s; theta_L, theta_R modular %s; box counts %s; descent %s; the tie identity %s "
        "and a = b = 1 alone %s: %s" % (k_ok, traces_ok, perm_ok, fix, s3, equi, modok, list(counts), desc_ok, ident,
                                        unique, ok))
    return ok


# ---------------------------------------------------------------- shared values at omega
OM = (-1 + 1j * mp.sqrt(3)) / 2


def theta3(tau, kind):
    p = mp.exp(1j * mp.pi * tau)
    return {"00": mp.jtheta(3, 0, p), "01": mp.jtheta(4, 0, p), "10": mp.jtheta(2, 0, p)}[kind]


def eta(tau, N=400):
    q = mp.exp(2j * mp.pi * tau)
    return mp.exp(1j * mp.pi * tau / 12) * mp.fprod(1 - q ** n for n in range(1, N))


# ---------------------------------------------------------------- Y2
def y2():
    t00, t01, t10 = (abs(theta3(OM, k)) for k in ("00", "01", "10"))
    e = abs(eta(OM))
    ex = mp.mpf(3) / 2 if "Y2" not in PLANT else mp.mpf(1)  # wrong on purpose (Y2): Gamma(1/3)'s exponent 1
    cs = mp.power(3, mp.mpf(1) / 8) * mp.gamma(mp.mpf(1) / 3) ** ex / (2 * mp.pi)
    eq = abs(t00 - t01) < mp.mpf("1e-70") and abs(t00 - t10) < mp.mpf("1e-70")
    csok = abs(e - cs) < mp.mpf("1e-70")
    r432 = ((t00 ** 4 + t01 ** 4 + t10 ** 4) / e ** 4) ** 3
    ok432 = abs(r432 - 432) < mp.mpf("1e-60")
    sysv = mp.exp(-2 * mp.acosh(mp.mpf(3) / 2))
    sys_ok = abs(sysv - (7 - 3 * mp.sqrt(5)) / 2) < mp.mpf("1e-80") and mp.mpf("0.145898") < sysv < mp.mpf("0.145899")
    nome = mp.exp(-mp.pi * mp.sqrt(3))
    nome_ok = mp.mpf("0.004333") < nome < mp.mpf("0.004334") and abs(nome - abs(mp.exp(2j * mp.pi * OM))) < 1e-80
    ratio = sysv / nome
    rat_ok = 33 < ratio < 34
    info("|theta_00| = %s, |eta(omega)| = %s, Chowla-Selberg %s; the 432 ratio %s; systole %s, nome %s, ratio %s"
         % (mp.nstr(t00, 25), mp.nstr(e, 25), mp.nstr(cs, 25), mp.nstr(r432, 25), mp.nstr(sysv, 12),
            mp.nstr(nome, 12), mp.nstr(ratio, 12)))
    ok = eq and csok and ok432 and sys_ok and nome_ok and rat_ok
    say("Y2 |theta_00| = |theta_01| = |theta_10| %s; |eta(omega)| Chowla-Selberg %s; the cube 432 %s; brackets %s, %s, "
        "ratio %s: %s" % (eq, csok, ok432, sys_ok, nome_ok, rat_ok, ok))
    return ok


# ---------------------------------------------------------------- Y3
def series_mul(a, b, n):
    out = [0] * (n + 1)
    for i, x in enumerate(a):
        if x == 0 or i > n:
            continue
        for j, y in enumerate(b):
            if i + j > n:
                break
            out[i + j] += x * y
    return out


def y3():
    y = sp.Symbol("y", positive=True)
    c0 = 2 * sp.zeta(4) * (y / sp.pi) ** 2 + 2 * sp.sqrt(sp.pi) * (sp.gamma(sp.Rational(3, 2)) / sp.gamma(2)) \
        * (sp.zeta(3) / sp.pi ** 2) / y
    sq = sp.expand(c0 ** 2)
    coef = sp.simplify(sq.coeff(y, 1))
    cok = sp.simplify(coef - 2 * sp.pi * sp.zeta(3) / 45) == 0 and coef != 0
    q = mp.exp(2j * mp.pi * OM)
    e2 = 1 - 24 * mp.fsum(mp.fsum(d for d in range(1, n + 1) if n % d == 0) * q ** n for n in range(1, 120))
    corr = 0 if "Y3" in PLANT else 3 / (mp.pi * mp.im(OM))   # wrong on purpose (Y3): E_2_hat without -3/(pi y)
    e2h = e2 - corr
    e2ok = abs(e2 - 2 * mp.sqrt(3) / mp.pi) < mp.mpf("1e-70") and abs(e2h) < mp.mpf("1e-70")
    N = 60
    t00 = [0] * (N + 1)
    t01 = [0] * (N + 1)
    for n in range(-8, 9):
        if n * n <= N:
            t00[n * n] += 1
            t01[n * n] += (-1) ** abs(n)
    h = [0] * (N + 1)                                     # theta_10 / (2 p^(1/4)) = sum_{n >= 0} p^(n (n + 1))
    for n in range(0, 9):
        if n * (n + 1) <= N:
            h[n * (n + 1)] += 1

    def pw(a, k):
        out = [1] + [0] * N
        for _ in range(k):
            out = series_mul(out, a, N)
        return out
    t10_4 = [0] + [16 * c for c in pw(h, 4)][:N]          # theta_10^4 = 16 p h^4
    jac = [a - b - c for a, b, c in zip(pw(t00, 4), pw(t01, 4), t10_4)]
    jac_ok = all(c == 0 for c in jac)
    lhs = series_mul(series_mul(pw(t00, 4), pw(t01, 4), N), t10_4, N)
    prod = [1] + [0] * N
    for n in range(1, N // 2 + 1):
        f = [0] * (N + 1)
        f[0], f[2 * n] = 1, -1
        prod = series_mul(prod, pw(f, 12), N)
    rhs = [0] + [16 * c for c in prod][:N]
    triple_ok = lhs == rhs
    ok = cok and e2ok and jac_ok and triple_ok
    say("Y3 the y^1 coefficient %s = 2 pi zeta(3)/45 %s; E_2(omega) = 2 sqrt 3/pi and E_2_hat(omega) = 0 %s; Jacobi's "
        "quartic to p^60 %s; theta product = 16 p prod (1 - p^2n)^12 to p^60 %s: %s"
        % (coef, cok, e2ok, jac_ok, triple_ok, ok))
    return ok


# ---------------------------------------------------------------- Y4
def y4():
    N = 180
    ent = {}
    for m in range(3):
        for r in range(3):
            s = [0] * (N + 1)
            for k in range(-15, 16):
                if k % 3 == m and k * k <= N:
                    s[k * k] += k ** r
            ent[(m, r)] = s
    # det by the Leibniz formula on truncated series
    det = [0] * (N + 1)
    for perm, sgn in (((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1), ((0, 2, 1), -1), ((2, 1, 0), -1),
                      ((1, 0, 2), -1)):
        t = series_mul(series_mul(ent[(0, perm[0])], ent[(1, perm[1])], N), ent[(2, perm[2])], N)
        det = [x + sgn * y for x, y in zip(det, t)]
    th = [0] * (N + 1)
    for n in range(-8, 9):
        if 3 * n * n <= N:
            th[3 * n * n] += 1
    prod = [1] + [0] * N
    e8 = 9 if "Y4" in PLANT else 8                        # wrong on purpose (Y4): eta^9 for eta^8
    for n in range(1, N // 6 + 1):
        f = [0] * (N + 1)
        f[0], f[6 * n] = 1, -1
        for _ in range(e8):
            prod = series_mul(prod, f, N)
    rhs = [0, 0] + [2 * c for c in series_mul(th, prod, N)][:N - 1]
    ser_ok = det == rhs and any(det)
    u = mp.exp(1j * mp.pi * OM / 3)
    J = mp.matrix(3, 3)
    for m in range(3):
        for r in range(3):
            J[m, r] = mp.fsum(mp.mpf(k) ** r * u ** (k * k) for k in range(-40, 41) if k % 3 == m)
    dj = abs(mp.det(J))
    cube = (dj / abs(eta(OM)) ** 9) ** 3
    cube_ok = abs(cube - 16) < mp.mpf("1e-60")
    sv = sorted(mp.svd_c(J, compute_uv=False), reverse=True)
    r2, r3 = sv[1] / sv[0], sv[2] / sv[0]
    br = mp.mpf("0.481251") < r2 < mp.mpf("0.481252") and mp.mpf("0.412668") < r3 < mp.mpf("0.412669")
    rnd = random.Random(20261130)
    inv_ok = True
    for _ in range(3):
        Us = []
        for _ in range(2):
            A = mp.matrix(3, 3)
            for i in range(3):
                for j in range(3):
                    A[i, j] = mp.mpc(rnd.gauss(0, 1), rnd.gauss(0, 1))
            Us.append(mp.qr(A)[0])
        sv2 = sorted(mp.svd_c(Us[0] * J * Us[1].H, compute_uv=False), reverse=True)
        inv_ok = inv_ok and all(abs(x - y) < mp.mpf("1e-60") for x, y in zip(sv, sv2))
    info("det J series first terms %s; (|det J| / |eta|^9)^3 = %s; singular values %s; ratios %s, %s"
         % (det[:12], mp.nstr(cube, 25), [mp.nstr(x, 15) for x in sv], mp.nstr(r2, 12), mp.nstr(r3, 12)))
    ok = ser_ok and cube_ok and br and inv_ok
    say("Y4 det J_Theta = 2 u^2 theta_00(u^3) prod (1 - u^6n)^8 to u^180 %s; the cube 16 %s; ratios %s, %s in their "
        "brackets %s; unitary invariance %s: %s" % (ser_ok, cube_ok, mp.nstr(r2, 9), mp.nstr(r3, 9), br, inv_ok, ok))
    return ok


def main():
    res = {"Y1": y1(), "Y2": y2(), "Y3": y3(), "Y4": y4()}
    if PLANT:
        caught = all(not res[p] for p in PLANT)
        print("CONTROL: plants %s; each planted check fails: %s (results %s)" % (sorted(PLANT), caught, res))
        return 1 if caught else 0
    say("VERDICT: the card holds where this seat checks it (Y1-Y4): %s; %s" % (all(res.values()), res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
