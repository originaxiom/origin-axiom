#!/usr/bin/env python3
"""W-G1, post hoc 3 (committed before it runs). The knot's group has two lifts to SL(2), differing by a sign on both meridians; the sign acts on
the sixteen as -1 on the odd lines and +1 on the even ones. wg1_home.py used the lift that keeps the wave exactly. Post hoc 2 found that the
meridian of the other lift, alone, fits Spin(10) x U(1). Here the whole group is tested, for both lifts and for every relative factor:
1. wg1_home.py's test on the other lift (after an overall sign the wave is again fixed and the ten even lines turn by -1).
2. In general: for each five F and each piece H of the rest, is there an intertwiner from L2(F*) onto H with any scalars c_A, c_B? The scalars
   that work for the two pieces of the rest are listed; a matching up to a relative factor k_A, k_B between the odd and the even lines exists if
   both pieces are reached by different parts of L2(F*). For F odd the two pieces are both even, so they need the SAME scalars.
   No expectation: the first run's expectation (none) was for one lift.
If a matching is found, it is built: the intertwiner, E = the action on C^5, and the residual of rho = v (1 + L2 E + L4 E); then what commutes with
the meridian in the Spin(10) that keeps the wave.
    python3 relays/chat1_2026-12-23_wg1/wg1_posthoc3.py
"""
import contextlib
import io
import itertools
import sys

import numpy as np

sys.dont_write_bytecode = True
import wg1_home as H

with contextlib.redirect_stdout(io.StringIO()):
    import wg1_posthoc as P

odd = set(P.d["odd"])
other = [(g[0], tuple((k + (0 if i in odd else 4)) % 8 for i, k in enumerate(g[1]))) for g in P.gens]
r1 = H.study(P.gens, P.w, "the lift that keeps the wave")
r2 = H.study(other, P.w, "the other lift")
kind = lambda F: "odd" if set(F) <= odd else "even"


def scalars(a, b, n, m):
    """c with c spec(a) containing spec(b)"""
    ea, eb = np.linalg.eigvals(a), np.linalg.eigvals(b)
    out = []
    for x in ea:
        c = eb[0] / x
        if all(min(abs(c * ea - y)) < 1e-9 for y in eb) and not any(abs(c - o) < 1e-9 for o in out):
            out.append(c)
    return out


table = {}
FIVES = [tuple(F) for F in P.fives]
for F in FIVES:
    L = [H.ext2(np.conj(H.mat(H.part(g, F)))) for g in P.gens]
    for K in FIVES:
        if K == F:
            continue
        R = [H.mat(H.part(g, K)) for g in P.gens]
        hits = []
        for ca, cb in itertools.product(*[scalars(a, b, 10, 5) for a, b in zip(L, R)]):
            M = np.vstack([np.kron(np.eye(5), (c * a).T) - np.kron(b, np.eye(10)) for c, a, b in zip((ca, cb), L, R)])
            s = np.linalg.svd(M, compute_uv=False)
            if s[-1] < 1e-9:
                hits.append(tuple(round(np.angle(c) / (2 * np.pi) * 16, 6) % 16 for c in (ca, cb)))
        table[(F, K)] = hits
print("2. scalars (c_A, c_B) in sixteenths of a turn that carry L2(F*) onto a five:")
for i, F in enumerate(FIVES):
    print("   F = %s %d:" % (kind(F), i), {"%s %d" % (kind(K), FIVES.index(K)): table[(F, K)] for K in FIVES if K != F})
for r, name in ((r1, "first"), (r2, "other")):
    if not r["direct"]:
        continue
    for f, t in r["direct"]:
        F = r["fives"][f]
        gens = r["gens"]
        s = np.exp(2j * np.pi * t / r["n"])
        rest = [x for x in range(16) if x != P.w and x not in F]
        dF = [np.linalg.det(H.mat(H.part(g, F))) for g in gens]
        # E = F* d with d^2 = s (the sign of d drops out of L2 and L4 up to L4 E = F d^3 conj(det F) ...): test every d with d^2 = s
        best = 9
        for sg in itertools.product((1, -1), repeat=2):
            res = 0
            for g, dt, e in zip(gens, dF, sg):
                E = np.conj(H.mat(H.part(g, F))) * np.sqrt(s) * e
                four = np.linalg.det(E) * np.conj(np.linalg.inv(E)).conj().T
                res = max(res, min(abs(np.sort_complex(np.round(np.linalg.eigvals(np.linalg.det(E) * np.linalg.inv(E)), 9)) - np.sort_complex(np.round(np.linalg.eigvals(H.mat(H.part(g, F))), 9))).max(), 9))
            best = min(best, res)
        print("%s lift, F = %s %d, s index %d: L4 E against F, spectra differ by %.1e ; s^2 = det F: %s" % (name, kind(F), f, t, best, [bool(abs(s * s - x) < 1e-9) for x in dF]))
