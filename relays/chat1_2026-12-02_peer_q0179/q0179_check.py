#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0179 (fam3-v1-high-02; roadmap step 5: frame C's eight joints, the
single-point cusp depth, the Gamma(3) bridge's pricing), in part: a second computation in this seat's own code (its
frame C, frame_c_peer.py, copied beside this script with the two end tables it reads, all three pinned by SHA-256; the
evaluator fbar_ext and the Lame uniformiser copied from its q0165_check.py and q0181_posthoc_h4.py). Nothing of the
producer's or of main's code is read or imported. No value of the frame's outputs is printed: only residuals,
exponents, ratios to a threshold and counts. Nothing is compared with any measured value.

    python3 relays/chat1_2026-12-02_peer_q0179/q0179_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-02_peer_q0179/q0179_check.py --control    # every plant at once; exits 1 if all caught
    python3 relays/chat1_2026-12-02_peer_q0179/q0179_check.py --plant J2   # one plant alone, its part alone; exits 1
                                                                           # if caught

THE CARD, as this seat's masked copy shows it (its effect unmasked; its definitions, scope and parameters mostly
masked): eight joints C01 to C08 irreducible by countermodels; at the orbifold points i and e^(i pi/3) and the Fricke
geodesic apex (1 + i sqrt 5)/2 the frame has no multi-decade hierarchy (s_2/s_0 > 3/100); at Im tau in {60, 80, 100}
B1945's minimum |q|-exponents (1/10, 1/2) and (1/5, 11/20) and the overlap limits (5/12, 5/12, 7/12) and (7/12, 7/12,
5/12); the end's thrice-punctured-sphere limit L_2(i inf) = pi + ln pi - (masked) ln (masked); the Gamma(3) bridge's
three choices. Checked here: the orbifold and apex hierarchy, the deep cusp, the end's limit. Not covered: the
countermodels (their parameters and base point tau_A are masked), the Gamma(3) bridge, the Gelfond-Schneider
statement (a theorem), the card's companion-matrix traces.

DEFINITIONS, as this seat reads them. Frame C as in this seat's step 2 notes and PEER_Q0165 (24 points of order 5,
u_s = sqrt(2 pi L + c_s) R_s with the Theorem 90 term; the card's 2 pi L~ + F_K is the same weight); theta_2 on its
analytic branch. The end L at the three points is L_2 from this seat's Lame uniformiser (all three traces real); in the
deep cusp it is L_2's limit pi - ln(8/pi) (Q0181's card states that limit unmasked; this card's masked digits read as
3 ln 2), the card's live end being within its gap there. s_2/s_0 is s_min/s_max of each sector and reading. The
exponents are the slopes of -ln(m2/m3) and -ln(m1/m3) against 2 pi Im tau between Im tau = 80 and 100 on x = 0; up S
and down S as in PEER_Q0158 (KEYS up|S and down|S). The overlap limits: W-'s (|V01|, |V12|, |V02|) -> (5/12, 5/12,
7/12), W+'s -> (7/12, 7/12, 5/12).

WHAT THIS SEAT KNEW BEFORE: frame C, its deep cusp and these rational limits (PEER_Q0149: within 1.2e-11 at Im tau = 80;
its step 2 notes); B1945's exponents (PEER_Q0158's K4, between Im tau = 20 and 25; W-F25); the end's decrease toward
pi - ln(8/pi) (PEER_Q0181's post hoc: gaps 0.085 at y = 4, 0.026 at y = 8 on x = 1/2); the jtheta branch pitfall; the
accessory-parameter pitfall on Re tau = 0. Not blind to the mass ratios (W-L1); nothing here uses them.

THE CONDITION, written before this script's first run. The card holds where this seat checks it if and only if J1 to J3
all hold:
  J1. At tau = i, e^(i pi/3) and (1 + i sqrt 5)/2, each with its own L_2 (one invariant line within 1e-20): every
      s_min/s_max of the four sector-readings (up St, up S, down S, down St) exceeds 3/100.
  J2. On x = 0, L = pi - ln(8/pi): the exponents between Im tau = 80 and 100 are up S (1/10, 1/2) and down S (1/5,
      11/20) within 1e-3; at Im tau = 100 W-'s and W+'s overlaps are within 1e-9 of their rational limits.
  J3. On x = 1/2, L_2 at y = 8, 16, 32 (all three traces real) stays above pi - ln(8/pi) and its gap falls, the gap at
      32 below a tenth of that at 8.
  A failure is a fault in the card as this seat reads it, or in this seat's reading or computation; the note says which.
Information: the smallest s_min/s_max over J1 divided by 3/100; the exponents of up St and down St; the overlaps'
deviations at 60 and 80; the gaps in J3.

PRIOR, by hand: J1 holds (no point near a cusp; this seat's step 2 grid never fell near 1e-2 below Im tau = 2, but the
mixing-free ratios at e^(i pi/3) are unknown to it). J2 holds (PEER_Q0158 and Q0149 at lower heights). J3 holds if the
decrease seen to y = 8 continues (ratio 0.3 per doubling).

RUN 2. Run 1 (outputs q0179_run1_*) printed J1 and crashed in J3: the solver's tolerance, 10^-(dps - 6), was out of
reach at y = 32 at 34 digits (a diagnostic after the crash: at y = 16 the residual reached 1e-30, at y = 8 1e-35), so it
returned None. Run 2 runs J3's uniformiser at 44 digits; nothing else changes, and the condition is unchanged.

RUN 3. Run 2 (outputs q0179_run2_*) crashed in J3 again: a diagnostic after it showed the residual at y = 32 stalling at
1.3e-33 at 44 digits (the long path's rounding), above the tolerance 1e-38. Run 3 gives J3's solver the tolerance 1e-25
(the invariant line's 1e-20 remains the test); nothing else changes, and the condition is unchanged.

PLANTS (--control: all at once; --plant J#: one alone, running its part alone; exit 1 if caught): J1 the point i
replaced by 10 i (with L_2's limit); J2 the up sector's charges (1, 2) in place of (1, -4); J3 the limit taken as pi -
ln(4/pi).
"""
import hashlib
import pathlib
import sys

import mpmath as mpm

import frame_c_peer as F

HERE = pathlib.Path(__file__).resolve().parent
PINS = {"frame_c_peer.py": "07bddfd37603ed492e32441983c7278ea614d2fd40aafcb85e1b155be2d89bbf",
        "main_inputs/grid.json": "11d822f4357d1cb562078b3673826b228ab43ed3547bb414c7282d7b88b1dc29",
        "main_inputs/the_canonical_cusp.json": "688152749777970f21a85b3278a39ae33884b9ae99623d5eec541f41de34a774"}
for _name, _sha in PINS.items():
    if hashlib.sha256((HERE / _name).read_bytes()).hexdigest() != _sha:
        raise SystemExit("%s does not match its pin" % _name)

PARTS = ["J1", "J2", "J3"]
if "--control" in sys.argv:
    PLANT = set(PARTS)
elif "--plant" in sys.argv:
    PLANT = {sys.argv[sys.argv.index("--plant") + 1]}
else:
    PLANT = set()
DPS_U, DPS_F = 34, 40


def say(text):
    print("DECISIVE: " + text, flush=True)


def info(text):
    print("  (information) " + text, flush=True)


# ---------------------------------------------------------------- the Lame uniformiser (q0165, q0181's post hoc)
class Torus:
    def __init__(self, tau):
        self.tau = mpm.mpc(tau)
        self.q = mpm.exp(1j * mpm.pi * self.tau)
        qq = mpm.exp(2j * mpm.pi * self.tau)
        self.E2 = 1 - 24 * mpm.nsum(lambda n: n * qq ** n / (1 - qq ** n), [1, mpm.inf])
        E4 = 1 + 240 * mpm.nsum(lambda n: n ** 3 * qq ** n / (1 - qq ** n), [1, mpm.inf])
        E6 = 1 - 504 * mpm.nsum(lambda n: n ** 5 * qq ** n / (1 - qq ** n), [1, mpm.inf])
        self.g2 = 4 * mpm.pi ** 4 * E4 / 3
        self.g3 = 8 * mpm.pi ** 6 * E6 / 27
        self.lap = [None, self.g2 / 20, self.g3 / 28]     # wp = 1/z^2 + sum_k lap[k] z^(2k)
        for k in range(3, 130):
            self.lap.append(mpm.mpf(3) / ((2 * k + 3) * (k - 2)) *
                            mpm.fsum(self.lap[m] * self.lap[k - 1 - m] for m in range(1, k - 1)))
        self.rconv = min(abs(m + n * self.tau) for m in range(-3, 4) for n in range(-3, 4) if (m, n) != (0, 0))

    def wp(self, z):
        t = [mpm.jtheta(1, mpm.pi * z, self.q, d) for d in range(3)]
        return -mpm.pi ** 2 * (t[2] * t[0] - t[1] ** 2) / t[0] ** 2 - mpm.pi ** 2 * self.E2 / 3

    def wp1(self, z):
        t = [mpm.jtheta(1, mpm.pi * z, self.q, d) for d in range(4)]
        return -mpm.pi ** 3 * (t[3] * t[0] ** 2 - 3 * t[2] * t[1] * t[0] + 2 * t[1] ** 3) / t[0] ** 3

    def pole_distance(self, z):
        n0 = int(mpm.nint(mpm.im(z) / mpm.im(self.tau)))
        best = mpm.inf
        for n in (n0 - 1, n0, n0 + 1):
            m0 = int(mpm.floor(mpm.re(z - n * self.tau)))
            for m in range(m0 - 1, m0 + 3):
                best = min(best, abs(z - (m + n * self.tau)))
        return best

    def step(self, c, a, h, Y, N=80):
        p = [self.wp(a), self.wp1(a)]
        for n in range(N - 1):
            conv = mpm.fsum(p[k] * p[n - k] for k in range(n + 1))
            p.append((6 * conv - (self.g2 / 2 if n == 0 else 0)) / ((n + 2) * (n + 1)))
        qk = [pk / 4 for pk in p]
        qk[0] += c
        out = mpm.matrix(2, 2)
        for col in range(2):
            y = [Y[0, col], Y[1, col]]
            for n in range(N - 1):
                y.append(-mpm.fsum(qk[k] * y[n - k] for k in range(n + 1)) / ((n + 2) * (n + 1)))
            out[0, col] = mpm.fsum(y[n] * h ** n for n in range(N + 1))
            out[1, col] = mpm.fsum(n * y[n] * h ** (n - 1) for n in range(1, N + 1))
        return out

    def transport(self, c, z0, z1):
        Y = mpm.eye(2)
        a = z0
        while abs(z1 - a) > mpm.mpf(10) ** (-mpm.mp.dps + 5):
            hmax = mpm.mpf("0.3") * self.pole_distance(a)
            h = z1 - a
            if abs(h) > hmax:
                h = h / abs(h) * hmax
            Y = self.step(c, a, h, Y)
            a = a + h
        return Y

    def frob(self, c, K=120):
        Q = [c] + [self.lap[j] / 4 for j in range(1, K + 1)]
        a, b = [mpm.mpf(1)], [mpm.mpf(0)]
        for k in range(1, K + 1):
            a.append(-mpm.fsum(Q[j] * a[k - 1 - j] for j in range(k)) / (4 * k * k))
            b.append((-4 * k * a[k] - mpm.fsum(Q[j] * b[k - 1 - j] for j in range(k))) / (4 * k * k))
        return a, b


def uniformise(T, c, maxlen=8):
    """the monodromy in the Frobenius basis at 0 and what follows from it"""
    tau = T.tau
    B0 = -(1 + tau) / 2
    Pa = T.transport(c, B0, B0 + 1)
    Pb = T.transport(c, B0, B0 + tau)
    PP = Pb ** -1 * Pa ** -1 * Pb * Pa
    a, b = T.frob(c)
    zm = B0 / abs(B0) * T.rconv * mpm.mpf("0.3")
    Pm = T.transport(c, B0, zm)
    lz = mpm.log(zm)
    sq = mpm.exp(lz / 2)
    p1, d1 = series(a, zm, True)
    p2, d2 = series(b, zm, True)
    y1, y1d = sq * p1, sq * (p1 / (2 * zm) + d1)
    y2 = y1 * lz + sq * p2
    y2d = y1d * lz + y1 / zm + sq * (p2 / (2 * zm) + d2)
    Fm = mpm.matrix([[y1, y2], [y1d, y2d]])
    C = Pm ** -1 * Fm
    Ci = C ** -1
    Ma, Mb, MP = Ci * Pa * C, Ci * Pb * C, Ci * PP * C
    tr = [Ma[0, 0] + Ma[1, 1], Mb[0, 0] + Mb[1, 1], (Ma * Mb)[0, 0] + (Ma * Mb)[1, 1]]
    target = mpm.matrix([[-1, -2j * mpm.pi], [0, -1]])
    mp_err = max(abs(MP[i, j] - target[i, j]) for i in range(2) for j in range(2))
    fps = []
    for M in (Ma, Mb, Ma * Mb):
        A2, B1, C0 = M[1, 0], M[0, 0] - M[1, 1], -M[0, 1]
        disc = mpm.sqrt(B1 * B1 - 4 * A2 * C0)
        fps += [(-B1 + disc) / (2 * A2), (-B1 - disc) / (2 * A2)]
    rho = mpm.fsum(mpm.re(f) for f in fps) / len(fps)
    spread = max(abs(mpm.re(f) - rho) for f in fps)
    # A_cusp: 2 pi min |M_21| over reduced words, by length
    gens = [(0, Ma), (1, Ma ** -1), (2, Mb), (3, Mb ** -1)]
    inv = {0: 1, 1: 0, 2: 3, 3: 2}
    level = [(g, M) for g, M in gens]
    best = {}
    cur = mpm.inf
    for L in range(1, maxlen + 1):
        for g, M in level:
            v = abs(M[1, 0])
            if v > mpm.mpf(10) ** -20:
                cur = min(cur, v)
        best[L] = 2 * mpm.pi * cur
        if L < maxlen:
            level = [(h, M * Mh) for g, M in level for h, Mh in gens if h != inv[g]]
    return {"tr": tr, "mp_err": mp_err, "rho": rho, "spread": spread, "A": best[maxlen], "A6": best.get(6),
            "L2": mpm.pi - rho, "Lmax": 2 * mpm.pi / best[maxlen] - rho, "frob": (a, b), "Ma": Ma, "Mb": Mb}



def solve_c3(T, c0=0, tol=None):
    tol = tol or mpm.mpf(10) ** -(mpm.mp.dps - 6)
    c = mpm.mpc(c0)
    B0 = -(1 + T.tau) / 2
    h = mpm.mpf(10) ** -12

    def trs(cc):
        Pa = T.transport(cc, B0, B0 + 1)
        Pb = T.transport(cc, B0, B0 + T.tau)
        P = Pa * Pb
        return [Pa[0, 0] + Pa[1, 1], Pb[0, 0] + Pb[1, 1], P[0, 0] + P[1, 1]]
    for _ in range(60):
        t = trs(c)
        if max(abs(mpm.im(v)) for v in t) < tol:
            return c
        t2 = trs(c + h)
        d = [(b - a) / h for a, b in zip(t, t2)]
        J = mpm.matrix([[mpm.im(v), mpm.re(v)] for v in d])
        r = mpm.matrix([-mpm.im(v) for v in t])
        step = mpm.lu_solve(J.T * J, J.T * r)
        dc = mpm.mpc(step[0], step[1])
        if abs(dc) > mpm.mpf(1) / 4:
            dc = dc / abs(dc) / 4
        c = c + dc
    return None



# ---------------------------------------------------------------- frame C's evaluator (from q0165_check.py)
def fbar_ext(x, y, L, gamma=mpm.mpf(1) / 2, t90=True, dps=DPS_F):
    """frame_c_peer.fbar_mp with theta_2 on its analytic branch, the end L given, weights N_s^gamma, and the Theorem
    90 term optional; 14 numbers in F.KEYS order"""
    mpm.mp.dps = dps
    X, Y_ = mpm.mpf(x), mpm.mpf(y)
    t = mpm.mpc(X, Y_)
    L = mpm.mpf(L)
    q = mpm.exp(1j * mpm.pi * t)
    fix = mpm.exp(1j * mpm.pi * t / 4) / mpm.exp(mpm.log(q) / 4)
    t1p = mpm.pi * mpm.jtheta(1, 0, q, 1) * fix
    th = {}
    for n in (2, 3, 4):
        f = fix if n == 2 else 1
        th[n] = (mpm.jtheta(n, 0, q) * f, -mpm.jtheta(n, 0, q, 2) / 8 * f)
    num = [(-th[2][0] ** 2, -2 * th[2][0] * th[2][1]), (-th[4][0] ** 2, -2 * th[4][0] * th[4][1]),
           (1j * th[3][0] ** 2, 2j * th[3][0] * th[3][1])]
    den = th[2][0] * th[3][0] * th[4][0]
    dden = th[2][1] * th[3][0] * th[4][0] + th[2][0] * th[3][1] * th[4][0] + th[2][0] * th[3][0] * th[4][1]
    qq = mpm.exp(2j * mpm.pi * t)
    e2 = 1 - 24 * mpm.nsum(lambda n: n * qq ** n / (1 - qq ** n), [1, mpm.inf])
    DR = [(dv / den - v * dden / den ** 2) + e2 * (v / den) / 24 for v, dv in num]
    I = mpm.mpc(0, 1)
    qi, qj = mpm.matrix([[I, 0], [0, -I]]), mpm.matrix([[0, 1], [-1, 0]])
    qk = qi * qj
    eps = qj
    S = DR[0] * qi + DR[1] * qj + DR[2] * qk
    St = eps * mpm.matrix([[mpm.conj(S[i, j]) for j in range(2)] for i in range(2)]) * eps.T
    blocks = [qj, qi, qk]
    ED = {s: F._mat(F.EDUAL[s]) for s in F.UNITS}
    by_pt = {}
    for ch in F.CH:
        if ch["zero"]:
            u = 0
        else:
            e = mpm.exp(-2 * I * mpm.pi * F._f2m(ch["x0"]))
            kap = {"1": -I * e, "i": mpm.mpf(-1), "j": -e, "k": I}[ch["s"]]
            R = kap * F._thc_mp(*ch["c"], t) * F._thc_mp(*ch["d"], t) / t1p
            al, be = ch["c"][0] - F.H, ch["c"][1] - F.H
            alr = al % 1
            z = F._f2m(alr) * t + F._f2m(be)
            a0 = 2 * I * mpm.pi * F._f2m(alr) + mpm.pi * mpm.jtheta(1, mpm.pi * z, q, 1) / mpm.jtheta(1, mpm.pi * z, q)
            c = F._F_u_mp(al, be, X, Y_) + mpm.pi * mpm.log(Y_) - 2 * mpm.pi * (mpm.euler + mpm.log(mpm.pi))
            if t90:
                c -= mpm.pi * abs(a0) ** 2 * mpm.exp(-2 * L)
            arg = 2 * mpm.pi * L + c
            u = mpm.power(arg, gamma) * R if arg > 0 else 0
        key = (ch["pt"], ch["sec"])
        by_pt[key] = by_pt.get(key, mpm.zeros(2, 2)) + u * ED[ch["s"]]
    acc = None
    for (a, b) in F.POINTS:
        out, Us = {}, {}
        for sec in F.SECT:
            Mw = by_pt[((a, b), sec)]
            for r, Sr in (("S", S), ("St", St)):
                Ym = mpm.matrix(3, 3)
                for ia, Ba in enumerate(blocks):
                    for ib, Bb in enumerate(blocks):
                        Tm = Ba.T * eps * Sr * Bb
                        Ym[ia, ib] = sum((Tm[m, n] * Mw[m, n] for m in range(2) for n in range(2)), mpm.mpc(0))
                U, sv, _ = mpm.svd_c(Ym)
                order = sorted(range(3), key=lambda i: -sv[i])
                s = [sv[i] for i in order]
                out["%s|%s" % (sec, r)] = [s[1] / s[0], s[2] / s[0]]
                Us[(sec, r)] = mpm.matrix([[U[rr, order[2 - cc]] for cc in range(3)] for rr in range(3)])
        for ru, rd in (("St", "S"), ("S", "St")):
            Uu = Us[("up", ru)]
            V = mpm.matrix([[mpm.conj(Uu[j, i]) for j in range(3)] for i in range(3)]) * Us[("down", rd)]
            out["ckm|%s|%s" % (ru, rd)] = [abs(V[0, 1]), abs(V[1, 2]), abs(V[0, 2])]
        vec = [v for k in F.KEYS for v in out[k]]
        acc = vec if acc is None else [p + w for p, w in zip(acc, vec)]
    return [v / len(F.POINTS) for v in acc]




def series(co, z, der=False):
    """sum co[k] z^(2k) and its z-derivative"""
    z2 = z * z
    v = mpm.fsum(co[k] * z2 ** k for k in range(len(co)))
    if not der:
        return v
    d = mpm.fsum(2 * k * co[k] * z ** (2 * k - 1) for k in range(1, len(co)))
    return v, d


def end_L2(tau, c0=0, dps=DPS_U, tol=None):
    mpm.mp.dps = dps
    T = Torus(tau)
    c = solve_c3(T, c0, tol)
    U = uniformise(T, c)
    return U["L2"], U["spread"], c


def ratios(vec):
    """s_min/s_max of up St, up S, down S, down St (KEYS order positions 1, 3, 5, 7)"""
    return [vec[1], vec[3], vec[5], vec[7]]


def j1():
    pts = [mpm.mpc(0, 1), mpm.exp(1j * mpm.pi / 3), (1 + 1j * mpm.sqrt(5)) / 2]
    worst, spread = mpm.inf, mpm.mpf(0)
    for k, tau in enumerate(pts):
        if k == 0 and "J1" in PLANT:
            tau, L, sp_ = mpm.mpc(0, 10), mpm.pi - mpm.log(8 / mpm.pi), mpm.mpf(0)
        else:
            L, sp_, _ = end_L2(tau)
        spread = max(spread, sp_)
        v = fbar_ext(mpm.re(tau), mpm.im(tau), L)
        worst = min(worst, min(ratios(v)))
    ok = bool(spread < mpm.mpf("1e-20") and worst > mpm.mpf(3) / 100)
    say("J1 at i, e^(i pi/3), (1 + i sqrt 5)/2: invariant lines to %.1e; every s_min/s_max above 3/100: %s"
        % (float(spread), ok))
    info("the smallest s_min/s_max over J1, over 3/100: %.3f" % float(worst / (mpm.mpf(3) / 100)))
    return ok


def j2():
    L = mpm.pi - mpm.log(8 / mpm.pi)
    if "J2" in PLANT:
        F.SECT["up"] = (1, 2)
        F.CH = F._channels()
    f = {y: F.fbar_mp(0.0, y, L2=L) for y in (60, 80, 100)}
    if "J2" in PLANT:
        F.SECT["up"] = (1, -4)
        F.CH = F._channels()
    mpm.mp.dps = 240

    def k(i, a, b):
        return -(mpm.log(f[b][i]) - mpm.log(f[a][i])) / (2 * mpm.pi * (b - a))
    up = (k(2, 80, 100), k(3, 80, 100))
    dn = (k(4, 80, 100), k(5, 80, 100))
    want_up, want_dn = (mpm.mpf(1) / 10, mpm.mpf(1) / 2), (mpm.mpf(1) / 5, mpm.mpf(11) / 20)
    e_err = max(abs(a - b) for a, b in zip(up + dn, want_up + want_dn))
    lim = {"W-": [mpm.mpf(5) / 12, mpm.mpf(5) / 12, mpm.mpf(7) / 12],
           "W+": [mpm.mpf(7) / 12, mpm.mpf(7) / 12, mpm.mpf(5) / 12]}
    dev = {y: max(abs(v - w) for W in ("W-", "W+") for v, w in zip(F.pick(f[y], W)[4:], lim[W])) for y in f}
    ok = bool(e_err < mpm.mpf("1e-3") and dev[100] < mpm.mpf("1e-9"))
    say("J2 on x = 0: the exponents' largest error %.1e; the overlaps' deviation at Im tau = 100 %.1e: %s"
        % (float(e_err), float(dev[100]), ok))
    info("up S (%.6f, %.6f), down S (%.6f, %.6f); up St (%.6f, %.6f), down St (%.6f, %.6f)"
         % tuple(float(v) for v in up + dn + (k(0, 80, 100), k(1, 80, 100), k(6, 80, 100), k(7, 80, 100))))
    info("the overlaps' deviation at Im tau = 60 %.1e, 80 %.1e" % (float(dev[60]), float(dev[80])))
    return ok


def j3():
    lim = mpm.pi - mpm.log((4 if "J3" in PLANT else 8) / mpm.pi)
    gaps = []
    c = mpm.mpc(0)
    spread = mpm.mpf(0)
    for y in (8, 16, 32):
        L, sp_, c = end_L2(mpm.mpc(mpm.mpf(1) / 2, y), c, dps=44, tol=mpm.mpf("1e-25"))
        spread = max(spread, sp_)
        gaps.append(L - lim)
    ok = bool(spread < mpm.mpf("1e-20") and all(g > 0 for g in gaps) and gaps[0] > gaps[1] > gaps[2]
              and gaps[2] < gaps[0] / 10)
    say("J3 on x = 1/2: invariant lines to %.1e; the gap to pi - ln(8/pi) positive and falling, a tenth by y = 32: %s"
        % (float(spread), ok))
    info("gaps at y = 8, 16, 32: %s" % ", ".join("%.3e" % float(g) for g in gaps))
    return ok


def main():
    res = {}
    only = PLANT if "--plant" in sys.argv else set(PARTS)
    for p, f in (("J1", j1), ("J3", j3), ("J2", j2)):
        if p in only:
            res[p] = bool(f())
    if only == set(PARTS):
        verdict = all(res[p] for p in PARTS)
        say("VERDICT: the card holds where this seat checks it (J1-J3): %s; %s" % (verdict, {p: res[p] for p in PARTS}))
    if PLANT:
        caught = all(not res[p] for p in PLANT)
        print("plants %s caught: %s" % (sorted(PLANT), caught))
        sys.exit(1 if caught else 0)


if __name__ == "__main__":
    main()
