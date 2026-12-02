#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0180 (fam3-v1-high-01; new; roadmap step 3: both of Q0008's registers in
one action S_tot = S_bos + S_spin, the boundary-flux domain, Gauss-flux stationarity and the second variation, and the
kinetic-normalised Fix(C) Schur complement on O_27, O_81 and Q_216), in part. A second computation in this seat's own
code: the E_8 weights from the card's definitions (written here), and the Fix(C) Schur complements with this seat's
PEER_Q0173 and PEER_Q0154 code, copied in (q0173_core.py, q0154_core.py; SHA-256 pinned below). Nothing of the
producer's is read or run. No frame is involved; no measured value is used.

    python3 relays/chat1_2026-12-02_peer_q0180/q0180_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-02_peer_q0180/q0180_check.py --control    # each plant alone in turn; exits 1 if all
                                                                           # are caught
    python3 relays/chat1_2026-12-02_peer_q0180/q0180_check.py --plant F3   # one plant alone; exits 1 if caught

THE CARD (definitions unmasked; a few effect digits masked). Over k = F_5[d]/(d^2 - 2): reps_13, w(x) = 2 x^2, periph(y)
= (8 y_0 mod 20, -32 y_1 mod 20), planes (6), spin_64 = z(s) = 3 sum s_j y^(j) mod 5; vec_16(r) = [periph(w(x))] + [(0,
0), (10 r, 0), (10 r, 0)]; W_r^even = the 120 pair sums; W_r^odd = [((m + sgn 5 r) mod 20, (l + 10) mod 20) : (m, l) =
periph(z), z in spin_64, sgn = -1, 1]. For (r, eps_mu): s_1 = 0 (eps_mu = +1) or 10 (-1); xi_1 = k_1 + ((m_h + s_1) mod
20)/20, xi_2 = k_2 + ((l_h + 10) mod 20)/20; A_bdry = 2 pi (xi_1 sigma_3 + xi_2 sigma_1), J = sigma_2. Claimed across
(0, +1), (0, -1), (1, +1), (1, -1): zero-weight multiplicities [8, 0, 0, 0], domain dimensions [64, 0, 0, 0], index
widths [8, 0, 0, 0], least gaps [0, 1/10, 1/20, 1/20] with multiplicities [8, 12, 6, 6]. Bosonic: mu(c) = min(c, 20 -
c)/20, omega_w = 2 pi sqrt(mu(m)^2 + mu(l)^2); stationarity reduces to H_kin(omega_w) phi_F = J_F^eff = J_F - L_FB
L_BB^-1 J_B, H_kin(omega) = Sigma_DN(6I - W_6) + omega I_3; Gauss conservation 1_3^T J_F^eff = 1_|X|^T J_core (for W_6
and Y_1); the 360 x 360 Hessian's nullities [12, 8] (the card's failure list); a uniform non-neutral source on the 4
channels whose weight moves (0, 0) -> (10, 0) (omega = pi) is unsolvable in R_geom and solvable, uniquely and
coercively, in R_joint. Kinetic frame: M_hat(omega) = H_kin^(-1/2) (Sigma_DN(6I - Y_1) + omega I_3) H_kin^(-1/2)
(pseudoinverse on 1^perp at omega = 0); flat O_27, O_81: no skew-Hermitian part, and on O_27 the zero-frequency
normalised eigenvalue 948519/620512 of multiplicity 2; curved Q_216: skew-Hermitian eigenvalues +-(sqrt 3/2) |c_1 - c_2|
/ (omega + 3 c_off) on every channel of both registers, and |mu_hat_1| = |mu_hat_2|. O_{3^k}, K_27, Q_216, W_6, Y_1 and
Sigma_DN as in PEER_Q0173.

READINGS. The masked "sqrt(#)/#" and "# c_off" are read as sqrt(3)/2 and 3 (the circulant's skew eigenvalues and the
eigenvalue 3 c_off of Sigma_DN(6I - W_6) on 1^perp). The least gap and its multiplicity count pairs (weight, (k_1,
k_2)). A Hessian's nullity is summed over the 120 channels of H_kin(omega_w) on Fix(C). "Unsolvable" means J_F^eff has a
component along 1_3, the kernel of Sigma_DN(6I - W_6).

WHAT THIS SEAT KNEW BEFORE: PEER_Q0173 and PEER_Q0154 (O_27, O_81, Q_216, K_27, Fix(C), Sigma_DN of 6I - W_6 symmetric
circulant and of 6I - Y_1 circulant, flat c_1 = c_2 and curved c_1 != c_2, the vorticity); PEER_Q0178, Q0019, Q0157
(the registers; this card's periph is m004's with r = -2d); the zero-mode split 8 -> 0. Not blind to the mass ratios
(W-L1); nothing here uses them.

THE CONDITION, written before this script's first run. The card holds where this seat checks it iff F1 to F3 hold:
  F1. 13 reps, 6 planes, 64 spin weights, 120 even, 128 odd; per (r, eps_mu) the zero-weight multiplicity d, d^2 and d
      are [8, 0, 0, 0], [64, 0, 0, 0], [8, 0, 0, 0]; the least |xi| and its multiplicity are [0, 1/10, 1/20, 1/20] and
      [8, 12, 6, 6]; symbolically, J A + A J = 0, A has eigenvalues +-2 pi |xi|, J's eigenbasis is e_+- with J e_+- =
      +-e_+-, and <v, J w> = 0 for v, w in E_{>0}(A) (generic xi != 0).
  F2. On each X in {O_27, O_81, Q_216}: -1_F^T L_FB L_BB^-1 = 1_B^T exactly for L = 6I - W_6 and 6I - Y_1 (so Gauss
      conservation for every source); the Hessian's nullity is 12 (r = 0) and 8 (r = 1) of 360; exactly 4 channels move
      (0, 0) -> (10, 0), with omega = pi in R_joint; for J_core = 1_X, 1_3^T J_F^eff = |X| != 0 (unsolvable at omega =
      0 in R_geom), while H_kin(pi) is positive definite (unique coercive solution in R_joint).
  F3. On O_27 and O_81, Sigma_DN(6I - Y_1) is symmetric (no skew part at any omega); on O_27, (c_0 - c_1)/(3 c_off) =
      948519/620512, the eigenvalue of multiplicity 2 on 1^perp at omega = 0; on Q_216, c_1 != c_2, and at every omega_w
      of both registers (and omega = 0) the skew-Hermitian part of M_hat has eigenvalues +-i (sqrt 3/2) |c_1 - c_2| /
      (omega + 3 c_off) to 1e-40 (60 digits), and M_hat's two eigenvalues on 1^perp have equal moduli to 1e-40.
  A failure is a fault in the card as this seat reads it, or in this seat's reading or code; the note says which.
Reported, not judged: the bosonic zero-mode counts, the least positive impedance per register, c_off and |c_1 - c_2|
on Q_216, its zero-frequency ratio |c_1 - c_2| / (3 c_off).

PLANTS (--plant F# runs that part alone, exits 1 if caught; --control runs each alone in turn): F1 s_1(-1) = 5; F2 L =
7I - W_6 in the Gauss identity; F3 Y_1 replaced by W_6 on Q_216.

RUN 2 (2026-12-02). Run 1 printed F1 and stopped in F2 with a TypeError: mpmath cannot make an mpf from python-flint's
integer type (a code fault). Run 2 converts with int() at the two places that read a rational into mpmath. Nothing else
changed; the condition is as written.

NOT CHECKED HERE: the action's variation and the Calderon / generalized-APS selection as analysis (F1 checks the
algebra it rests on); the masked counts and impedances of the effect line; the Haar scramblings; A07, A08, C05, C07,
P-630, P-876, P-882, P-887, S01; the card's control and seals.
"""
import hashlib
import itertools
import pathlib
import sys
from fractions import Fraction as Fr

_argv = sys.argv
sys.argv = sys.argv[:1]
import q0173_core as T  # noqa: E402  (this seat's PEER_Q0173 check, copied in; it pins q0154_core.py)
sys.argv = _argv

import flint  # noqa: E402
import mpmath as mp  # noqa: E402
import sympy as sp  # noqa: E402

Q = T.Q
HERE = pathlib.Path(__file__).resolve().parent
SHAS = {"q0173_core.py": "9674e0bf5873c2400dcf16618cbd7af3619f407c17c42f77eb775178cdbe6635",
        "q0154_core.py": "f86ee89a19217e88320a29e79f4e4fe03a2e8994d6090ee11aa084ab15dd4326"}
PARTS = ["F1", "F2", "F3"]
PLANT = sys.argv[sys.argv.index("--plant") + 1] if "--plant" in sys.argv else None
CONTROL = "--control" in sys.argv


def say(text):
    print("DECISIVE: " + text, flush=True)


# ---------------------------------------------------------------- the weights
def fmul(a, b):
    return ((a[0] * b[0] + 2 * a[1] * b[1]) % 5, (a[0] * b[1] + a[1] * b[0]) % 5)


def pair(x):
    return min(x, ((-x[0]) % 5, (-x[1]) % 5))


def periph(y):
    return ((8 * y[0]) % 20, (-32 * y[1]) % 20)


def weights():
    k = [(a, b) for a in range(5) for b in range(5)]
    reps = sorted({pair(x) for x in k})
    w = [fmul((2, 0), fmul(x, x)) for x in reps]
    planes = sorted({pair(y) for y in w if y != (0, 0)})
    spin = [((3 * sum(s * y[0] for s, y in zip(ss, planes))) % 5, (3 * sum(s * y[1] for s, y in zip(ss, planes))) % 5)
            for ss in itertools.product((-1, 1), repeat=6)]
    even, odd = {}, {}
    for r in (0, 1):
        vec = [periph(y) for y in w] + [(0, 0), ((10 * r) % 20, 0), ((10 * r) % 20, 0)]
        even[r] = [((vec[i][0] + vec[j][0]) % 20, (vec[i][1] + vec[j][1]) % 20)
                   for i in range(16) for j in range(i + 1, 16)]
        odd[r] = [((periph(z)[0] + sgn * 5 * r) % 20, (periph(z)[1] + 10) % 20) for z in spin for sgn in (-1, 1)]
    return reps, planes, spin, even, odd


def f1(plant=None):
    reps, planes, spin, even, odd = weights()
    sizes_ok = (len(reps), len(planes), len(spin), len(even[0]), len(odd[0])) == (13, 6, 64, 120, 128)
    s1v = {1: 0, -1: 5 if plant == "F1" else 10}
    d, gaps, mults = [], [], []
    for r, eps in ((0, 1), (0, -1), (1, 1), (1, -1)):
        best, mult, zero = None, 0, 0
        for (m, l) in odd[r]:
            a = Fr((m + s1v[eps]) % 20, 20)
            b = Fr((l + 10) % 20, 20)
            zero += a == 0 and b == 0
            ca = [x for x in (a, a - 1)]
            cb = [x for x in (b, b - 1)]
            for xa in ca:
                for xb in cb:
                    n2 = xa * xa + xb * xb
                    if best is None or n2 < best:
                        best, mult = n2, 1
                    elif n2 == best:
                        mult += 1
        d.append(zero)
        gaps.append(sp.sqrt(sp.Rational(best.numerator, best.denominator)))
        mults.append(mult)
    counts_ok = d == [8, 0, 0, 0] and [x * x for x in d] == [64, 0, 0, 0]
    gaps_ok = gaps == [0, sp.Rational(1, 10), sp.Rational(1, 20), sp.Rational(1, 20)] and mults == [8, 12, 6, 6]
    # the algebra the selection rests on
    x1, x2 = sp.symbols("xi1 xi2", real=True)
    s1 = sp.Matrix([[0, 1], [1, 0]])
    s2 = sp.Matrix([[0, -sp.I], [sp.I, 0]])
    s3 = sp.Matrix([[1, 0], [0, -1]])
    A = 2 * sp.pi * (x1 * s3 + x2 * s1)
    anti = sp.simplify(s2 * A + A * s2) == sp.zeros(2, 2)
    nrm = sp.sqrt(x1 ** 2 + x2 ** 2)
    spec = sp.simplify(A * A - 4 * sp.pi ** 2 * nrm ** 2 * sp.eye(2)) == sp.zeros(2, 2) and A.trace() == 0
    ep, em = sp.Matrix([1, sp.I]) / sp.sqrt(2), sp.Matrix([1, -sp.I]) / sp.sqrt(2)
    jbasis = sp.simplify(s2 * ep - ep) == sp.zeros(2, 1) and sp.simplify(s2 * em + em) == sp.zeros(2, 1)
    vplus = (A + 2 * sp.pi * nrm * sp.eye(2))[:, 0]          # spans E_{>0}(A) for generic xi
    iso = sp.simplify((vplus.H * s2 * vplus)[0, 0]) == 0
    ok = sizes_ok and counts_ok and gaps_ok and anti and spec and jbasis and iso
    say("F1 sizes %s; zero-weight multiplicities %s, domain dimensions %s, index widths %s; least gaps %s with "
        "multiplicities %s; J A = -A J %s, spectrum +-2 pi |xi| %s, J's eigenbasis %s, E_>0(A) J-isotropic %s: %s"
        % (sizes_ok, d, [x * x for x in d], d, [str(g) for g in gaps], mults, anti, spec, jbasis, iso, ok))
    return ok


# ---------------------------------------------------------------- the three spaces and their Schur complements
def spaces():
    out = {}
    for k, name in ((3, "O_27"), (4, "O_81")):
        pts, mv = Q.orbit(k)
        idx = {u: i for i, u in enumerate(pts)}
        maps = {}
        for key, words in (("W", Q.SIX["map"]), ("Y", Q.Y1)):
            maps[key] = [[idx[Q.word_map(mv, w, "map")(u)] for u in pts] for w in words]
        F = [idx[u] for u in sorted(Q.fixc(pts))]
        out[name] = (len(pts), maps, F)
    pts, mv, idx, gens, grp = T.build_k27()
    cls, reps = T.quotient(pts, grp)
    ridx = {r: n for n, r in enumerate(reps)}

    def induced(word):
        f = Q.word_map(mv, word, "map")
        return [ridx[cls[idx[f(pts[r])]]] for r in reps]
    maps = {"W": [induced(w) for w in Q.SIX["map"]], "Y": [induced(w) for w in Q.Y1]}
    cmap = induced(["C"])
    F = [i for i in range(len(reps)) if cmap[i] == i]
    out["Q_216"] = (len(reps), maps, F)
    return out


def blocks(n, ms, F, mu=6):
    A = [[0] * n for _ in range(n)]
    for m in ms:
        for u in range(n):
            A[m[u]][u] += 1
    B = [i for i in range(n) if i not in F]
    Lm = lambda i, j: (mu if i == j else 0) - A[i][j]  # noqa: E731
    LBB = flint.fmpq_mat(len(B), len(B), [Lm(i, j) for i in B for j in B])
    LBF = flint.fmpq_mat(len(B), 3, [Lm(i, j) for i in B for j in F])
    LFB = flint.fmpq_mat(3, len(B), [Lm(i, j) for i in F for j in B])
    LFF = flint.fmpq_mat(3, 3, [Lm(i, j) for i in F for j in F])
    return LFF, LFB, LBF, LBB, B


def schur(n, ms, F):
    LFF, LFB, LBF, LBB, B = blocks(n, ms, F)
    S = LFF - LFB * LBB.solve(LBF)
    return [[S[i, j] for j in range(3)] for i in range(3)]


SP = {}


def get_spaces():
    if not SP:
        SP.update(spaces())
    return SP


def f2(plant=None):
    cores = all(hashlib.sha256((HERE / n).read_bytes()).hexdigest() == h for n, h in SHAS.items())
    reps, planes, spin, even, odd = weights()
    zero = {r: sum(1 for w in even[r] if w == (0, 0)) for r in (0, 1)}
    moved = sum(1 for a, b in zip(even[0], even[1]) if a == (0, 0) and b == (10, 0))
    mu = lambda c: Fr(min(c % 20, (20 - c) % 20), 20)  # noqa: E731
    least = {r: min(sp.sqrt(sp.Rational(*(lambda q: (q.numerator, q.denominator))(mu(m) ** 2 + mu(l) ** 2)))
                    for (m, l) in even[r] if (m, l) != (0, 0)) for r in (0, 1)}
    out, ok = {}, cores and moved == 4
    for name, (n, maps, F) in get_spaces().items():
        gauss = True
        for key in ("W", "Y"):
            LFF, LFB, LBF, LBB, B = blocks(n, maps[key], F, 7 if plant == "F2" else 6)
            rhs = LFB.transpose() * flint.fmpq_mat(3, 1, [1, 1, 1])       # (-1_F^T L_FB L_BB^-1)^T solves
            x = LBB.transpose().solve(-rhs)                                 # L_BB^T x = -L_FB^T 1_F
            gauss = gauss and all(x[i, 0] == 1 for i in range(len(B)))
        SW = schur(n, maps["W"], F)
        SWm = flint.fmpq_mat(3, 3, [SW[i][j] for i in range(3) for j in range(3)])
        psd = Q.circulant(SW) and all(SW[i][j] == SW[j][i] for i in range(3) for j in range(3)) and \
            all(sum(SW[i]) == 0 for i in range(3)) and -SW[0][1] > 0          # eigenvalues 0, 3 c_off, 3 c_off
        null = {}
        for r in (0, 1):
            tot = 0
            for (m, l) in even[r]:
                if (m, l) == (0, 0):
                    tot += 3 - SWm.rank()
            null[r] = tot
        # the uniform source J_core = 1_X: 1_3^T J_F^eff
        LFF, LFB, LBF, LBB, B = blocks(n, maps["W"], F)
        jeff = flint.fmpq_mat(3, 1, [1, 1, 1]) - LFB * LBB.solve(flint.fmpq_mat(len(B), 1, [1] * len(B)))
        total = sum(jeff[i, 0] for i in range(3))
        mp.mp.dps = 60
        Hpi = mp.matrix([[mp.mpf(int(SW[i][j].p)) / int(SW[i][j].q) + (mp.pi if i == j else 0) for j in range(3)]
                         for i in range(3)])
        pd = min(mp.eigsy(Hpi)[0]) > 0
        out[name] = {"Gauss": gauss, "Sigma_DN(6I - W_6) PSD, kernel 1": psd, "nullities": [null[0], null[1]],
                     "1^T J_eff": int(total), "|X|": n, "H(pi) pd": pd}
        ok = ok and gauss and psd and [null[0], null[1]] == [12, 8] and total == n and total != 0 and pd
    say("F2 cores pinned %s; channels moving (0, 0) -> (10, 0): %d; %s (reported: zero modes %s, least positive "
        "impedance %s): %s" % (cores, moved, out, [zero[0], zero[1]], [str(least[0]), str(least[1])], ok))
    return ok


def f3(plant=None):
    reps, planes, spin, even, odd = weights()
    out, ok = {}, True
    for name, (n, maps, F) in get_spaces().items():
        SW = schur(n, maps["W"], F)
        SY = schur(n, maps["W"] if (plant == "F3" and name == "Q_216") else maps["Y"], F)
        c_off = -SW[0][1]
        c = SY[0]
        sym = all(SY[i][j] == SY[j][i] for i in range(3) for j in range(3))
        circ = Q.circulant(SY) and Q.circulant(SW)
        rec = {"symmetric": sym, "circulant": circ}
        if name != "Q_216":
            ok = ok and sym and circ
            if name == "O_27":
                val = (c[0] - c[1]) / (3 * c_off)
                rec["(c_0 - c_1)/(3 c_off)"] = str(val)
                ok = ok and val == flint.fmpq(948519, 620512)
        else:
            ok = ok and circ and c[1] != c[2]
            mp.mp.dps = 60
            fl = lambda q: mp.mpf(int(q.p)) / int(q.q)  # noqa: E731
            SWm = mp.matrix([[fl(SW[i][j]) for j in range(3)] for i in range(3)])
            SYm = mp.matrix([[fl(SY[i][j]) for j in range(3)] for i in range(3)])
            dc, co = abs(fl(c[1]) - fl(c[2])), fl(c_off)
            omegas = {mp.mpf(0)}
            for r in (0, 1):
                for (m, l) in even[r]:
                    a, b = min(m % 20, (20 - m) % 20), min(l % 20, (20 - l) % 20)
                    omegas.add(2 * mp.pi * mp.sqrt(mp.mpf(a * a + b * b)) / 20)
            worst_skew, worst_mod = mp.mpf(0), mp.mpf(0)
            for om in omegas:
                E, V = mp.eigsy(SWm + om * mp.eye(3))
                Dm = mp.diag([1 / mp.sqrt(e) if e > mp.mpf(10) ** -40 else 0 for e in E])
                Hm = V * Dm * V.T
                Mh = Hm * (SYm + om * mp.eye(3)) * Hm
                K = (Mh - Mh.T) / 2
                ev = sorted(mp.im(z) for z in mp.eig(K)[0])
                pred = mp.sqrt(3) / 2 * dc / (om + 3 * co)
                worst_skew = max(worst_skew, abs(ev[0] + pred), abs(ev[2] - pred))
                # M_hat's eigenvalues on 1^perp: drop the one along 1 (eigenvalue 1, or 0 at omega = 0)
                u1 = mp.matrix([1, -1, 0]) / mp.sqrt(2)
                u2 = mp.matrix([1, 1, -2]) / mp.sqrt(6)
                Pm = mp.matrix([[(u1.T * Mh * u1)[0], (u1.T * Mh * u2)[0]], [(u2.T * Mh * u1)[0], (u2.T * Mh * u2)[0]]])
                e2 = mp.eig(Pm)[0]
                worst_mod = max(worst_mod, abs(abs(e2[0]) - abs(e2[1])))
            rec.update({"channels' distinct omega": len(omegas), "skew residual": mp.nstr(worst_skew, 2),
                        "modulus split": mp.nstr(worst_mod, 2), "c_off": str(c_off),
                        "|c_1 - c_2|": str(abs(c[1] - c[2])),
                        "|c_1 - c_2| / (3 c_off)": str(abs(c[1] - c[2]) / (3 * c_off))})
            ok = ok and worst_skew < mp.mpf(10) ** -40 and worst_mod < mp.mpf(10) ** -40
        out[name] = rec
    say("F3 %s: %s" % (out, ok))
    return ok


def run(only, plant=None):
    fn = {"F1": f1, "F2": f2, "F3": f3}
    return {p: fn[p](plant) for p in only}


def main():
    if PLANT:
        held = run([PLANT], PLANT)[PLANT]
        print("plant %s alone, its check holds: %s" % (PLANT, held))
        sys.exit(1 if not held else 0)
    if CONTROL:
        caught = {p: not run([p], p)[p] for p in PARTS}
        print("CONTROL: each planted check fails: %s (%s)" % (all(caught.values()), caught))
        sys.exit(1 if all(caught.values()) else 0)
    res = run(PARTS)
    say("VERDICT: the card holds where this seat checks it (F1-F3): %s; %s" % (all(res.values()), res))


if __name__ == "__main__":
    main()
