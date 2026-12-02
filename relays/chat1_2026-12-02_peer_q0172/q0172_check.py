#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0172 (fam3-v1-high-03; roadmap steps 5D and 6: the shared-block joints S01,
S02, S03 and the eight-switch floor), in part: a second computation in this seat's own code (its frame C,
frame_c_peer.py, copied beside this script with the two end tables it reads, all three pinned by SHA-256; the evaluator
fbar_ext copied from its q0165_check.py with one option added, the curved derivative). Nothing of the producer's or of
main's code is read or imported. No value of the frame's outputs is printed: only residuals, separations, counts and
exact integers. Nothing is compared with any measured value.

    python3 relays/chat1_2026-12-02_peer_q0172/q0172_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-02_peer_q0172/q0172_check.py --control    # every plant at once; exits 1 if all caught
    python3 relays/chat1_2026-12-02_peer_q0172/q0172_check.py --plant K2   # one plant alone, its part alone; exits 1
                                                                           # if caught

THE CARD, as this seat's masked copy shows it: (T1, S01) the curved Maass-Shimura derivative DR* = DR - (E_2*/48) R =
(1/2)((1/(2 pi i)) R' + R / (8 pi Im tau)) keeps frame C invariant under T, S, TS and the mirror (to 4.01e-25) while
moving the 7-vector from the flat DR by 0.060668 at tau_0 = 1/5 + (13/10) i and 0.104331 at tau_1 = -17/100 + (161/100)
i (0.064813 at tau_2 = 1/3 + (7/5) i), L_0 = 2, L_S = L_0 + ln|tau|; (T2, S02) the Gieseking matrix A_G = [[0, 1], [1,
1]] (det -1, A_G^2 = R L) fixes R L's unique mod-5 eigenline (a masked part: a Jarlskog commutator J_cp); (T3, S03)
|det(A - I)| = |2 - tr A| gives the torsions (1, 5, 2, 3) for (R L, -R L, R L^2, R^3 L), -R L gives the same frame,
and R L^2 (disc 12, p = 3) and R^3 L (disc 21, p = 7) give SL(2, Z)-invariant 7-vectors separated from N = 5 by
0.19722 and 0.0618821; (T4) the eight switches on a 228-dimensional system (mostly masked). Checked here: T1, T2's and
T3's integer algebra, T3's level separations and invariance. Not covered: J_cp (its weights and exponents masked), T4's
operator system, the scramblings.

DEFINITIONS, as this seat reads them. Frame C as in this seat's PEER_Q0164 and Q0165 (B1656's four channels, theta_2 on
its analytic branch, the Theorem 90 term), the world W-, the level-N average over the N^2 - 1 points (i/N, j/N) (as
PEER_Q0164 read the same seat's step 5B card, whose separations it reproduced), the end L = 2 at tau and L + ln|tau|
at S tau. R in B1691's normalisation (the card's R is twice it, as PEER_Q0164 found; the frame is scale-free): the flat
DR = q dR/dq + E_2 R / 24 and the curved DR* = q dR/dq + R / (8 pi Im tau) (q = e^(2 pi i tau)), the card's DR* up to
the factor 1/2. A separation is the largest difference of the seven outputs. T tau = tau + 1, S tau = -1/tau, TS tau =
-1/tau + 1, the mirror M tau = -conj(tau) (end kept).

WHAT THIS SEAT KNEW BEFORE: frame C at the same seat's other points and its level separations (PEER_Q0164: levels 5 and
3 0.16686, 5 and 7 0.05690 at 23/100 + 137/100 i, L = 5/2); the factor 2 in the card family's R (PEER_Q0164); the
Serre chain and E_2* (B1691, this seat's fd_rank work); m003 and m004's torsions (its S03 card); the jtheta branch
pitfall. Not blind to the mass ratios (W-L1); nothing here uses them.

THE CONDITION, written before this script's first run. The card holds where this seat checks it if and only if K1 to
K3 all hold (40 digits):
  K1. At tau_0, tau_1, tau_2, level 5, with DR*: the W- 7-vector at T tau, S tau (L + ln|tau|), TS tau (L + ln|tau|)
      and M tau equals that at tau within 1e-23; and its separations from the flat frame are 0.060668, 0.104331 and
      0.064813 within 5e-7.
  K2. Exactly: A_G = [[0, 1], [1, 1]] has det -1 and A_G^2 = R L; R L and A_G each have a double eigenvalue mod 5 and
      the same unique eigenline mod 5; -R L's eigenvalue there is +1 where R L's is -1; |det(A - I)| = |2 - tr A| =
      1, 5, 2, 3 for R L, -R L, R L^2, R^3 L; tr^2 - 4 = 12 and 21 for R L^2 and R^3 L, each with a double eigenvalue
      mod 3 and mod 7 respectively.
  K3. At tau_0, flat DR: the level-3 and level-7 W- averages are invariant under T and S (L + ln|tau|) within 1e-23,
      and separated from level 5 by 0.19722 (within 5e-6) and 0.0618821 (within 5e-8).
  A failure is a fault in the card as this seat reads it, or in this seat's reading or computation; the note says which.
Information: K1's largest invariance residual per point.

PRIOR, by hand: K1 holds if DR* is covariant of weight 3/2 (it is the Maass-Shimura raising of R's weight -1/2, so it
should be) and if the card's frame is this seat's (its step 5B separations matched); K2 holds (hand algebra: R L =
-I + nilpotent mod 5, line (1, 3)); K3 holds as K1's reading does.

PLANTS (--control: all at once; --plant K#: one alone, running its part alone; exit 1 if caught): K1 the curved term
R / (4 pi Im tau) in place of R / (8 pi Im tau); K2 the torsion read as |det(A + I)|; K3 the level-7 average over the
points with i, j < 6 in place of i, j < 7.
"""
import hashlib
import pathlib
import sys
from fractions import Fraction as Fr

import mpmath as mpm

import frame_c_peer as F

HERE = pathlib.Path(__file__).resolve().parent
PINS = {"frame_c_peer.py": "07bddfd37603ed492e32441983c7278ea614d2fd40aafcb85e1b155be2d89bbf",
        "main_inputs/grid.json": "11d822f4357d1cb562078b3673826b228ab43ed3547bb414c7282d7b88b1dc29",
        "main_inputs/the_canonical_cusp.json": "688152749777970f21a85b3278a39ae33884b9ae99623d5eec541f41de34a774"}
for _name, _sha in PINS.items():
    if hashlib.sha256((HERE / _name).read_bytes()).hexdigest() != _sha:
        raise SystemExit("%s does not match its pin" % _name)

PARTS = ["K1", "K2", "K3"]
if "--control" in sys.argv:
    PLANT = set(PARTS)
elif "--plant" in sys.argv:
    PLANT = {sys.argv[sys.argv.index("--plant") + 1]}
else:
    PLANT = set()
DPS_F = 40


def say(text):
    print("DECISIVE: " + text, flush=True)


def info(text):
    print("  (information) " + text, flush=True)


# ---------------------------------------------------------------- frame C's evaluator (q0165's, with curved)
def fbar_ext(x, y, L, gamma=mpm.mpf(1) / 2, t90=True, dps=DPS_F, curved=False):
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
    if curved:
        k8 = 4 if "K1" in PLANT else 8
        DR = [(dv / den - v * dden / den ** 2) + (v / den) / (k8 * mpm.pi * Y_) for v, dv in num]
    else:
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




def level(N, short=False):
    top = N - 1 if short else N
    F.POINTS = [(Fr(i, N), Fr(j, N)) for i in range(top) for j in range(top) if (i, j) != (0, 0)]
    F.CH = F._channels()


def wm(tau, L, curved=False):
    v = fbar_ext(mpm.re(tau), mpm.im(tau), L, curved=curved)
    mpm.mp.dps = DPS_F
    return F.pick(v, "W-")


def diff(u, v):
    return max(abs(p - q) for p, q in zip(u, v))


def images(tau, L):
    lt = mpm.log(abs(tau))
    return [(tau + 1, L), (-1 / tau, L + lt), (-1 / tau + 1, L + lt), (-mpm.conj(tau), L)]


def k1():
    mpm.mp.dps = DPS_F
    level(5)
    pts = [mpm.mpc(mpm.mpf(1) / 5, mpm.mpf(13) / 10), mpm.mpc(mpm.mpf(-17) / 100, mpm.mpf(161) / 100),
           mpm.mpc(mpm.mpf(1) / 3, mpm.mpf(7) / 5)]
    card = [mpm.mpf("0.060668"), mpm.mpf("0.104331"), mpm.mpf("0.064813")]
    L = mpm.mpf(2)
    worst, seps, per = mpm.mpf(0), [], []
    for tau in pts:
        base = wm(tau, L, curved=True)
        r = max(diff(wm(t, l, curved=True), base) for t, l in images(tau, L))
        per.append(r)
        worst = max(worst, r)
        seps.append(diff(base, wm(tau, L)))
    ok = bool(worst < mpm.mpf("1e-23") and all(abs(a - b) <= mpm.mpf("5e-7") for a, b in zip(seps, card)))
    say("K1 the curved frame at tau_0, tau_1, tau_2: invariance under T, S, TS and the mirror to %.1e; separations "
        "from the flat frame %s (the card's 0.060668, 0.104331, 0.064813): %s"
        % (float(worst), ", ".join("%.6f" % float(v) for v in seps), ok))
    info("invariance per point: %s" % ", ".join("%.1e" % float(v) for v in per))
    return ok


def charpoly_mod(A, p):
    a, b, c, d = A
    return ((-(a + d)) % p, (a * d - b * c) % p)


def eig_mod(A, p):
    """eigenvalues and eigenlines of A mod p (brute force)"""
    out = []
    for lam in range(p):
        a, b, c, d = A
        for v in [(1, t) for t in range(p)] + [(0, 1)]:
            w = ((a * v[0] + b * v[1]) % p, (c * v[0] + d * v[1]) % p)
            if w == ((lam * v[0]) % p, (lam * v[1]) % p):
                out.append((lam, v))
    return out


def k2():
    def mul(A, B):
        a, b, c, d = A
        e, f, g, h = B
        return (a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h)
    Lm, Rm, AG = (1, 1, 0, 1), (1, 0, 1, 1), (0, 1, 1, 1)
    RL = mul(Rm, Lm)
    ok = (AG[0] * AG[3] - AG[1] * AG[2] == -1) and mul(AG, AG) == RL
    eRL, eAG = eig_mod(RL, 5), eig_mod(AG, 5)
    ok = ok and len(eRL) == 1 and len(eAG) == 1 and eRL[0][1] == eAG[0][1]
    ok = ok and charpoly_mod(RL, 5)[0] ** 2 % 5 == 4 * charpoly_mod(RL, 5)[1] % 5
    ok = ok and charpoly_mod(AG, 5)[0] ** 2 % 5 == (4 * charpoly_mod(AG, 5)[1]) % 5
    mRL = tuple(-x for x in RL)
    emRL = eig_mod(mRL, 5)
    ok = ok and len(emRL) == 1 and emRL[0][1] == eRL[0][1] and emRL[0][0] == 1 and eRL[0][0] == 4
    mats = {"R L": RL, "-R L": mRL, "R L^2": mul(RL, Lm), "R^3 L": mul(mul(mul(Rm, Rm), Rm), Lm)}
    sgn = 1 if "K2" in PLANT else -1
    tors = {k: abs((A[0] + sgn) * (A[3] + sgn) - A[1] * A[2]) for k, A in mats.items()}
    ok = ok and tors == {"R L": 1, "-R L": 5, "R L^2": 2, "R^3 L": 3}
    ok = ok and all(tors[k] == abs(2 - (A[0] + A[3])) for k, A in mats.items()) if "K2" not in PLANT else ok
    disc = {k: (mats[k][0] + mats[k][3]) ** 2 - 4 for k in ("R L^2", "R^3 L")}
    ok = ok and disc == {"R L^2": 12, "R^3 L": 21}
    ok = ok and len(eig_mod(mats["R L^2"], 3)) == 1 and len(eig_mod(mats["R^3 L"], 7)) == 1
    say("K2 A_G: det -1 and A_G^2 = R L; one eigenline mod 5, shared, (1, %d); -R L's eigenvalue +1 there; "
        "torsions %s; discriminants %s; double eigenvalues mod 3 and 7: %s" % (eRL[0][1][1], tors, disc, bool(ok)))
    return bool(ok)


def k3():
    mpm.mp.dps = DPS_F
    tau = mpm.mpc(mpm.mpf(1) / 5, mpm.mpf(13) / 10)
    L = mpm.mpf(2)
    lt = mpm.log(abs(tau))
    vals, worst = {}, mpm.mpf(0)
    for N in (3, 5, 7):
        level(N, short=("K3" in PLANT and N == 7))
        base = wm(tau, L)
        for t, l in ((tau + 1, L), (-1 / tau, L + lt)):
            worst = max(worst, diff(wm(t, l), base))
        vals[N] = base
    level(5)
    s3, s7 = diff(vals[3], vals[5]), diff(vals[7], vals[5])
    ok = bool(worst < mpm.mpf("1e-23") and abs(s3 - mpm.mpf("0.19722")) <= mpm.mpf("5e-6")
              and abs(s7 - mpm.mpf("0.0618821")) <= mpm.mpf("5e-8"))
    say("K3 at tau_0: levels 3, 5, 7 invariant under T and S to %.1e; separations from level 5: %.6f and %.8f (the "
        "card's 0.19722, 0.0618821): %s" % (float(worst), float(s3), float(s7), ok))
    return ok


def main():
    res = {}
    only = PLANT if "--plant" in sys.argv else set(PARTS)
    for p, f in (("K2", k2), ("K1", k1), ("K3", k3)):
        if p in only:
            res[p] = bool(f())
    if only == set(PARTS):
        verdict = all(res[p] for p in PARTS)
        say("VERDICT: the card holds where this seat checks it (K1-K3): %s; %s" % (verdict, {p: res[p] for p in PARTS}))
    if PLANT:
        caught = all(not res[p] for p in PLANT)
        print("plants %s caught: %s" % (sorted(PLANT), caught))
        sys.exit(1 if caught else 0)


if __name__ == "__main__":
    main()
