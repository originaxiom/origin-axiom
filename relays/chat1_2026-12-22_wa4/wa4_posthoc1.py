#!/usr/bin/env python3
"""W-A4 post hoc 1. Written after the run (c3c75e4be) and before opening B2029, B2030, B2032 or B2033; committed before it
runs. Not blind to the run.

Three things in the run did not go as the card said:
- **D1 failed.** Frame C's up coupling is symmetric at all 24 points (asymmetry 0.0), not only at w = 0.
- **E2 failed in reading S~.** There the powers of |q| are not congruent to the charges.
- **PL3 was not caught.** The ratio -3/2 survives any split of C^5 into a 3 and a 2.

EXPECTATIONS OF THIS POST HOC
PH1. The reason for D1: the antisymmetric channel is R_1 = c theta_1(x + y) theta_1(x - y), and for up x - y = 5 w, a
     lattice point at every point of order 5. So |R_1| is below 1e-35 of |R_i| there without any threshold. Off the points
     of order 5 (w = (0.13, 0.29)) the up coupling is not symmetric (above 1e-3), and the down coupling is not symmetric at
     the 24 points (above 1e-3 at some).
PH2. The reason for E2: S~ takes the conjugate of the Higgs vector, so an entry goes as q^m qbar^n; its charge is m - n and
     its power m + n. With the charges of u (1/8 + Q's) and of the Higgs vector (the same, conjugated in S~) kept apart,
     every entry's power is the least m + n over the terms of u s^T + s u^T - (s.u) 1, in both readings, with leading powers
     -1/8 (Q-phase 3/4), 1/8 (phase 0), 3/8 (phase 1/4), unless leading terms cancel. Cancellations are reported.
PH3. The ratio 2 : -3 is tracelessness and the dimensions 3 + 2 alone: it holds for random splits. What the parity adds
     is the family matrix. For a random split the block's family matrix is not proportional to Ysum (off by more than
     0.05), and the split is not covariant.

    python3 -I -u wa4_posthoc1.py <grid.json> <the_canonical_cusp.json>
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import wa4_zero_point as K  # noqa: E402

mp, np = K.mp, K.np
say = K.say


def main():
    base = {"tau_1": mp.mpc("0.17", "1.45"), "tau_2": mp.mpc("-0.29", "1.08")}
    ends = {k: mp.mpf(repr(K.l2_table(sys.argv[1:3], t))) for k, t in base.items()}
    say("PH1. the antisymmetric channel")
    for k, t in base.items():
        for sec in ("up", "down"):
            q1, q2 = (K.CHARGE[f] for f in K.SECT[sec])
            v = []
            for a, b in K.PTS24:
                R = K.residues((mp.mpf(q1 * a) / 5, mp.mpf(q1 * b) / 5), (mp.mpf(q2 * a) / 5, mp.mpf(q2 * b) / 5), t)
                v.append(abs(R["1"]) / max(abs(R[s]) for s in "ijk"))
            as_ = [K.rel(M.T, M) for M in (K.Y(sec, a, b, t, ends[k], "S") for a, b in K.PTS24)]
            off = K.Y(sec, 5 * mp.mpf("0.13"), 5 * mp.mpf("0.29"), t, ends[k], "S")
            say("  %s %-4s |R_1| / max |R_ijk| over the 24 points: %s to %s; asymmetry of Y there %s to %s; at w = (0.13, 0.29): %s" % (
                k, sec, mp.nstr(min(v), 3), mp.nstr(max(v), 3), mp.nstr(min(as_), 3), mp.nstr(max(as_), 3),
                mp.nstr(K.rel(off.T, off), 4)))
        g = []
        for q in ((1, 2), (1, -4), (3, 2)):
            for w in ((mp.mpf("0.13"), mp.mpf("0.29")), (mp.mpf("0.31"), mp.mpf("-0.08"))):
                x, y = (q[0] * w[0], q[0] * w[1]), (q[1] * w[0], q[1] * w[1])
                X, Y_ = x[0] * t + x[1], y[0] * t + y[1]
                uni = mp.exp(1j * mp.pi * t * (x[0] ** 2 + y[0] ** 2))
                g.append(abs(K.residues(x, y, t)["1"]) / abs(uni * K.th1(X + Y_, t) * K.th1(X - Y_, t)))
        say("  %s |R_1| / |theta_1(x + y) theta_1(x - y) x its unitary factor|, six samples: %s (theta_1'(0)^-1 = %s)" % (
            k, [mp.nstr(x, 8) for x in g], mp.nstr(1 / abs(K.t1prime(t)), 8)))

    say("\nPH2. the powers, with the two charges kept apart")
    mp.mp.dps = 700
    h = 1 / mp.sqrt(2)
    vec = {"0": mp.matrix([0, 1, 0]), "1/4": mp.matrix([h, 0, 1j * h]), "3/4": mp.matrix([h, 0, -1j * h])}
    lead = {"0": mp.mpf(1) / 8, "1/4": mp.mpf(3) / 8, "3/4": -mp.mpf(1) / 8}
    neg = {"0": "0", "1/4": "3/4", "3/4": "1/4"}
    for rd in ("S", "St"):
        # the component of a vector v along e_p is e_p^H v; u and s (S) have powers lead[p]; conj(s) has lead[neg p]
        us = lead
        ss = lead if rd == "S" else {p: lead[neg[p]] for p in lead}
        Ms = [K.closed_zero(mp.mpc("0.17", y), mp.mpf(3), rd) for y in (100, 200)]
        dot = min(us[p] + ss[neg[p]] for p in lead)
        for p in lead:
            for r in lead:
                e = [(vec[p].H * M * vec[r])[0] for M in Ms]
                got = -mp.log(abs(e[1]) / abs(e[0])) / (200 * mp.pi)
                terms = [us[p] + ss[neg[r]], ss[p] + us[neg[r]]] + ([dot] if p == r else [])
                say("  %-2s <%s|Y|%s>: power %s, least of the terms %s%s" % (
                    rd, p, r, mp.nstr(got, 4), mp.nstr(min(terms), 4),
                    "" if abs(got - min(terms)) < 0.002 else "   (leading terms cancel; all terms %s)" % [mp.nstr(x, 4) for x in terms]))
    mp.mp.dps = 40

    say("\nPH3. random splits of C^5 into a 3 and a 2")
    rng = np.random.default_rng(1222)
    for k, t in base.items():
        Y0 = {w: K.Y("down", w[0], w[1], t, ends[k], "S") for w in K.PTS}
        O = K.Oop(Y0)
        Ys = sum(K.psi(-a * b) * K.to_np(Y0[(a, b)]) for a, b in K.PTS24)
        off = lambda A, B: np.abs(A - np.vdot(B, A) / np.vdot(B, B) * B).max() / np.abs(A).max()
        for n in range(3):
            q, _ = np.linalg.qr(rng.normal(size=(5, 5)) + 1j * rng.normal(size=(5, 5)))
            F = q[:, :3] @ q[:, :3].conj().T
            b3, b2 = K.block(O, F), K.block(O, np.eye(5) - F)
            r = np.vdot(b3, b2) / np.vdot(b3, b3)
            say("  %s split %d: ratio of the 2-block to the 3-block %.6f, off proportional %.1e; its family matrix against Ysum: off %.3f; "
                "rho(S) moves the split by %.2f" % (k, n, r.real, np.abs(b2 - r * b3).max() / np.abs(b2).max(), off(b3, Ys),
                                                    np.abs(K.RHO["S"] @ F @ K.RHO["S"].conj().T - F).max()))


if __name__ == "__main__":
    main()
