#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0164 (fam3-v1-high-03; roadmap step 5B, frame C's joints C02, C03, C04,
C07, C08), in part: a second computation in this seat's own code (frame_c_peer.py beside this script, written for its
step 2 notes, and the algebra below). It imports nothing of main's or of the producer's code and reads no file of the
producer's. No value of the frame's outputs is printed: only residuals, separations, counts and Smith forms. Nothing is
compared with any measured value.

    python3 relays/chat1_2026-12-02_peer_step2/q0164_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-02_peer_step2/q0164_check.py --control    # every plant at once; exits 1 if all caught
    python3 relays/chat1_2026-12-02_peer_step2/q0164_check.py --plant C2   # one plant alone; exits 1 if caught

THE CARD, as this seat's masked copy shows it (its effect and definitions mostly unmasked; its thresholds from its
failure clause): five joints shown irreducible by symmetry-preserving countermodels. This check covers: (T1) B1943's
Smith forms and fixed torsion orders, and the level-N averages' modular invariance for N = 2 to 7; (T2) the Serre chain
R -> DR -> D^2 R in the card's closed forms and Jacobi's null R . R = 0; (T3) the quaternion identity eps Q_a^* eps^T =
Q_a and W-'s invariance under the mirror and the swap; (T4) the commutant of the generation blocks' representation of
the binary octahedral group's conjugation action. Not covered: the countermodels' own values (the constant (1, 2, 3),
the metrics H_cov, the partner k_2 = 2, the decoupled pairs), the scrambling, the GL(2, F_5) bijections beyond the
average's permutation, the separations' exact values (printed as information only, their measure being this seat's
reading).

DEFINITIONS, the card's: tau_0 = 23/100 + 137/100 i, L_0 = 5/2; T tau = tau + 1 (L kept), S tau = -1/tau (L + ln|tau|),
the mirror M tau = -conj(tau) (L kept), the swap Sw tau = 1/conj(tau) (L + ln|tau|); the level-N average over the
N^2 - 1 points (i/N, j/N) != (0, 0) of the frame's seven outputs in the world W- (up read with S~, down with S: up
m2/m3, m1/m3, down m2/m3, m1/m3, |V12|, |V23|, |V13|), the end held at the given L. L = [[1, 1], [0, 1]],
R = [[1, 0], [1, 1]] (the card's companion convention). R = (-j2^2, -j4^2, i j3^2)/eta^3, DR = (-j2^2 (j3^4 + j4^4),
j4^2 (j2^4 + j3^4), i j3^2 (j2^4 - j4^4))/(24 eta^3), D^2 R = (-j2^10, -j4^10, i j3^10)/(96 eta^3), j_k the theta
constants, eta^3 = j2 j3 j4 / 2; D_k f = q df/dq - (k/12) E_2 f, q = e^(2 pi i tau).

WHAT THIS SEAT KNEW BEFORE: frame C (its own, written for PEER_Q0163 and PEER_Q0149; earlier W-F24 to W-F26); the
covariance of the canonical end (B1927) and of frame C under the act (its V1 of 2026-11-25, V-COV); B1943's Smith forms
(main's arc, read before); the binary octahedral group 2O and its conjugation action on the quaternion units (its
PEER_Q0116 and PEER_Q0167); B1691's Serre chain of R (its fd_rank work). Not blind to the mass ratios (W-L1); nothing
here uses them.

THE CONDITION, written before this script's first run. The card holds where this seat checks it if and only if C1 to C5
all hold (40 digits for the frame, 40 for the Serre chain):
  C1. With the card's L and R: Smith(LR - I) = (1, 1), Smith(LR + I) = (1, 5), and the same for RL; for N = 2 to 60
      the levels at which some point of exact order N is fixed up to sign are {5} for LR and RL, and {2, 3, 6} for LRR;
      LR fixes the multiples of (1, 2)/5 up to sign and RL those of (1, 3)/5 (points as column vectors).
  C2. For each N = 2 to 7, the level-N average at T tau_0 (L_0) and at S tau_0 (L_0 + ln|tau_0|) equals that at tau_0
      (L_0) within 1e-20 (the largest difference over the seven outputs), every output finite; and the six levels'
      averages are pairwise distinct (largest difference above 1e-3).
  C3. D_{-1/2} R = DR and D_{3/2} DR = D^2 R at tau_0, each within 1e-19 (relative, the largest component), and
      R . R = 0 within 1e-25 (relative to |R|^2).
  C4. eps conj(Q_a) eps^T = Q_a exactly for a = i, j, k; at level 5, W-'s average at M tau_0 (L_0) and at Sw tau_0
      (L_0 + ln|tau_0|) equals that at tau_0 within 1e-20.
  C5. Conjugation by 2O = <(i + j)/sqrt 2, (1 + i + j + k)/2> on span(Q_j, Q_i, Q_k), in that basis, is a group of 24
      real 3 x 3 matrices whose commutant (the matrices commuting with all of them) has dimension 1.
  A failure is a fault in the card as this seat reads it, or in this seat's reading or computation; the note says which.
Information: the separations between levels 5 and 3 and 5 and 7, and between W- and W+ at tau_0 (level 5), as the
largest difference of the seven outputs (the card's 0.16686, 0.056902, 0.06007; its measure is masked).

PRIOR, by hand: C1 holds (LR + I has determinant 5, LR - I is unimodular); C2 holds if frame C with the covariant end is
modular at every level, which B1927 and this seat's V-COV support at level 5; C3 holds if the closed forms are right
(the card's own residual 3.3e-20 suggests a numerical floor, not an identity failure); C4 and C5 hold.

PLANTS (--control: all at once; --plant C#: one alone; exit 1 if caught): C1 LR + 2I in place of LR + I; C2 the end not
shifted under S (L_0 kept); C3 D_{3/2} replaced by D_{1/2}; C4 the swap's end not shifted; C5 the group generated
by (i + j)/sqrt 2 alone.
"""
import itertools
import sys
from math import gcd
from fractions import Fraction as Fr

import mpmath as mp

import frame_c_peer as F

PARTS = ["C1", "C2", "C3", "C4", "C5"]
if "--control" in sys.argv:
    PLANT = set(PARTS)
elif "--plant" in sys.argv:
    PLANT = {sys.argv[sys.argv.index("--plant") + 1]}
else:
    PLANT = set()
DPS = 40
L0 = mp.mpf(5) / 2


def say(text):
    print("DECISIVE: " + text, flush=True)


# ---------------------------------------------------------------- C1
def smith2(M):
    a, b, c, d = M
    g1 = gcd(gcd(abs(a), abs(b)), gcd(abs(c), abs(d)))
    det = abs(a * d - b * c)
    return (g1, det // g1 if g1 else 0)


def mat(word):
    Lm, Rm = (1, 1, 0, 1), (1, 0, 1, 1)
    out = (1, 0, 0, 1)
    for ch in word:
        x = Lm if ch == "L" else Rm
        a, b, c, d = out
        e, f, g, h = x
        out = (a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h)
    return out


def fixed_levels(A):
    a, b, c, d = A
    lev = set()
    pts5 = set()
    for N in range(2, 61):
        for x, y in itertools.product(range(N), repeat=2):
            if (x, y) == (0, 0):
                continue
            if gcd(gcd(x, y), N) != 1:
                continue
            ax, ay = (a * x + b * y) % N, (c * x + d * y) % N
            if (ax, ay) in ((x, y), ((-x) % N, (-y) % N)):
                lev.add(N)
                if N == 5:
                    pts5.add((x, y))
    return lev, pts5


def c1(plant=False):
    LR, RL, LRR = mat("LR"), mat("RL"), mat("LRR")
    sh = 2 if plant else 1
    ok = True
    rows = []
    for name, A in (("LR", LR), ("RL", RL)):
        a, b, c, d = A
        sm = smith2((a - 1, b, c, d - 1)), smith2((a + sh, b, c, d + sh))
        ok = ok and sm == ((1, 1), (1, 5))
        rows.append("%s: Smith(A - I) %s, Smith(A + I) %s" % (name, sm[0], sm[1]))
    levs = {}
    for name, A in (("LR", LR), ("RL", RL), ("LRR", LRR)):
        levs[name] = fixed_levels(A)
    ok = ok and levs["LR"][0] == {5} and levs["RL"][0] == {5} and levs["LRR"][0] == {2, 3, 6}
    gen = lambda pts, v: all(((k * v[0]) % 5, (k * v[1]) % 5) in pts for k in range(1, 5))
    ok = ok and gen(levs["LR"][1], (1, 2)) and gen(levs["RL"][1], (1, 3))
    rows.append("fixed levels up to sign, N = 2..60: LR %s, RL %s, LRR %s"
                % (sorted(levs["LR"][0]), sorted(levs["RL"][0]), sorted(levs["LRR"][0])))
    return bool(ok), rows


# ---------------------------------------------------------------- the frame at level N
def level_points(N):
    return [(Fr(i, N), Fr(j, N)) for i in range(N) for j in range(N) if (i, j) != (0, 0)]


def wminus(x, y, L, N):
    pts0 = list(F.POINTS)
    F.POINTS = level_points(N)
    F.CH = F._channels()
    try:
        v = F.fbar_mp(x, y, L2=L, dps=DPS)
    finally:
        F.POINTS = pts0
        F.CH = F._channels()
    return F.pick(v, "W-")


def wplus(x, y, L, N):
    pts0 = list(F.POINTS)
    F.POINTS = level_points(N)
    F.CH = F._channels()
    try:
        v = F.fbar_mp(x, y, L2=L, dps=DPS)
    finally:
        F.POINTS = pts0
        F.CH = F._channels()
    return F.pick(v, "W+")


def c2(plant=False):
    mp.mp.dps = DPS
    t0 = mp.mpc(mp.mpf(23) / 100, mp.mpf(137) / 100)
    tS = -1 / t0
    shift = 0 if plant else mp.log(abs(t0))
    worst = 0
    finite = True
    avg = {}
    for N in range(2, 8):
        base = wminus(mp.re(t0), mp.im(t0), L0, N)
        mp.mp.dps = DPS
        avg[N] = base
        for (x, y, L) in ((mp.re(t0) + 1, mp.im(t0), L0), (mp.re(tS), mp.im(tS), L0 + shift)):
            v = wminus(x, y, L, N)
            mp.mp.dps = DPS
            worst = max(worst, max(abs(p - q) for p, q in zip(v, base)))
        finite = finite and all(mp.isfinite(p) for p in base)
    sep = min(max(abs(p - q) for p, q in zip(avg[a], avg[b])) for a in avg for b in avg if a < b)
    ok = bool(worst < 1e-20 and finite and sep > 1e-3)
    info = (max(abs(p - q) for p, q in zip(avg[5], avg[3])), max(abs(p - q) for p, q in zip(avg[5], avg[7])))
    return ok, worst, sep, info


# ---------------------------------------------------------------- C3, the Serre chain
def chain(t):
    q = mp.exp(1j * mp.pi * t)
    j2, j3, j4 = (mp.jtheta(n, 0, q) for n in (2, 3, 4))
    e3 = j2 * j3 * j4 / 2
    R = [-j2 ** 2 / e3, -j4 ** 2 / e3, 1j * j3 ** 2 / e3]
    DR = [-j2 ** 2 * (j3 ** 4 + j4 ** 4) / (24 * e3), j4 ** 2 * (j2 ** 4 + j3 ** 4) / (24 * e3),
          1j * j3 ** 2 * (j2 ** 4 - j4 ** 4) / (24 * e3)]
    D2R = [-j2 ** 10 / (96 * e3), -j4 ** 10 / (96 * e3), 1j * j3 ** 10 / (96 * e3)]
    return R, DR, D2R


def E2(t):
    qq = mp.exp(2j * mp.pi * t)
    return 1 - 24 * mp.nsum(lambda n: n * qq ** n / (1 - qq ** n), [1, mp.inf])


def c3(plant=False):
    mp.mp.dps = DPS
    t0 = mp.mpc(mp.mpf(23) / 100, mp.mpf(137) / 100)
    R, DR, D2R = chain(t0)
    e2 = E2(t0)
    qd = lambda i, which: mp.diff(lambda t: chain(t)[which][i], t0) / (2j * mp.pi)
    k2 = mp.mpf(1) / 2 if plant else mp.mpf(3) / 2
    r1 = max(abs(qd(i, 0) - (-mp.mpf(1) / 2) / 12 * e2 * R[i] - DR[i]) / abs(DR[i]) for i in range(3))
    r2 = max(abs(qd(i, 1) - k2 / 12 * e2 * DR[i] - D2R[i]) / abs(D2R[i]) for i in range(3))
    null = abs(sum(r * r for r in R)) / sum(abs(r) ** 2 for r in R)
    return bool(r1 < 1e-19 and r2 < 1e-19 and null < 1e-25), r1, r2, null


# ---------------------------------------------------------------- C4
def c4(plant=False):
    mp.mp.dps = DPS
    I = mp.mpc(0, 1)
    QI, QJ = mp.matrix([[I, 0], [0, -I]]), mp.matrix([[0, 1], [-1, 0]])
    QK = QI * QJ
    eps = QJ
    conj = lambda A: mp.matrix([[mp.conj(A[i, j]) for j in range(2)] for i in range(2)])
    ident = all(mp.norm(eps * conj(Qa) * eps.T - Qa) == 0 for Qa in (QI, QJ, QK))
    t0 = mp.mpc(mp.mpf(23) / 100, mp.mpf(137) / 100)
    base = wminus(mp.re(t0), mp.im(t0), L0, 5)
    mp.mp.dps = DPS
    tm = -mp.conj(t0)
    tw = 1 / mp.conj(t0)
    shift = 0 if plant else mp.log(abs(t0))
    vm = wminus(mp.re(tm), mp.im(tm), L0, 5)
    mp.mp.dps = DPS
    vw = wminus(mp.re(tw), mp.im(tw), L0 + shift, 5)
    mp.mp.dps = DPS
    worst = max(max(abs(p - q) for p, q in zip(vm, base)), max(abs(p - q) for p, q in zip(vw, base)))
    vp = wplus(mp.re(t0), mp.im(t0), L0, 5)
    sep = max(abs(p - q) for p, q in zip(vp, base))
    return bool(ident and worst < 1e-20), ident, worst, sep


# ---------------------------------------------------------------- C5
def c5(plant=False):
    import numpy as np
    QI = np.array([[1j, 0], [0, -1j]])
    QJ = np.array([[0, 1], [-1, 0]], dtype=complex)
    QK = QI @ QJ
    basis = [QJ, QI, QK]
    B = np.array([b.reshape(-1) for b in basis]).T                       # 4 x 3
    r2 = 1 / np.sqrt(2)
    gens = [r2 * (QI + QJ)] if plant else [r2 * (QI + QJ), 0.5 * (np.eye(2) + QI + QJ + QK)]

    def rep(g):
        gi = np.linalg.inv(g)
        cols = [np.linalg.lstsq(B, (g @ b @ gi).reshape(-1), rcond=None)[0] for b in basis]
        return np.real_if_close(np.array(cols).T)
    G = [np.eye(3)]
    frontier = [np.eye(3)]
    key = lambda M: tuple(np.round(np.real(M), 8).reshape(-1)) + tuple(np.round(np.imag(M), 8).reshape(-1))
    seen = {key(np.eye(3))}
    R = [rep(g) for g in gens]
    while frontier:
        nxt = []
        for M in frontier:
            for Rg in R:
                X = Rg @ M
                if key(X) not in seen:
                    seen.add(key(X))
                    G.append(X)
                    nxt.append(X)
        frontier = nxt
    rows = []
    for M in R:
        rows.append(np.kron(M, np.eye(3)) - np.kron(np.eye(3), M.T))
    A = np.vstack(rows)
    sv = np.linalg.svd(A, compute_uv=False)
    dim = int(np.sum(sv < 1e-9 * max(1, sv.max())))
    real = all(np.allclose(np.imag(M), 0) for M in G)
    return bool(len(G) == 24 and dim == 1 and real), len(G), dim, real


def main():
    res = {}
    res["C1"], rows = c1(plant="C1" in PLANT)
    say("C1 %s: %s" % ("; ".join(rows), res["C1"]))
    res["C2"], worst, sep, info = c2(plant="C2" in PLANT)
    say("C2 levels 2 to 7 under T and S with the covariant end: largest difference %.1e; levels pairwise apart by at "
        "least %.3f: %s" % (float(worst), float(sep), res["C2"]))
    print("  (information) separations, largest output difference: levels 5 and 3 %.5f, 5 and 7 %.5f"
          % (float(info[0]), float(info[1])), flush=True)
    res["C3"], r1, r2, null = c3(plant="C3" in PLANT)
    say("C3 the Serre chain at tau_0: D_{-1/2} R - DR %.1e, D_{3/2} DR - D^2 R %.1e (relative); R . R %.1e: %s"
        % (float(r1), float(r2), float(null), res["C3"]))
    res["C4"], ident, worst4, sep4 = c4(plant="C4" in PLANT)
    say("C4 eps conj(Q_a) eps^T = Q_a exactly %s; W- under the mirror and the swap, largest difference %.1e: %s"
        % (ident, float(worst4), res["C4"]))
    print("  (information) W- against W+ at tau_0, level 5, largest output difference %.5f" % float(sep4), flush=True)
    res["C5"], n, dim, real = c5(plant="C5" in PLANT)
    say("C5 2O's conjugation on span(Q_j, Q_i, Q_k): %d real matrices %s; commutant dimension %d: %s"
        % (n, real, dim, res["C5"]))
    if PLANT:
        caught = {p: not res[p] for p in sorted(PLANT)}
        print("CONTROL: plants caught %s" % caught)
        return 1 if all(caught.values()) else 0
    say("VERDICT: the card holds where this seat checks it (C1-C5): %s; %s" % (all(res.values()), res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
