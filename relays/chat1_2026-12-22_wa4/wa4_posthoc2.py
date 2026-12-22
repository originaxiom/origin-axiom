#!/usr/bin/env python3
"""W-A4 post hoc 2: M123's rule on every leg, on the full Fock space; M124's angle powers. Written after B2029, B2030,
B2032 and B2033 were read (their .py directly, their text through the mask), and committed before it runs. Data-free.

THE QUESTION (M123). Main's rule: the coupling is one operator, the transform of w -> Y(w) over all 25 points, acting on the
Fock space's matter states, empty and full alike. B2032 evaluates it on the five-bar only. The ten is a matter state too.
A Yukawa coupling is a trilinear invariant T(10_i, 5bar_j, H); G(A) = sum A_xy (a+_x a_y - delta_xy / 2) can be inserted
on the ten, on the five-bar, on both, or on the Higgs.

EXPECTATIONS (derived by hand first), with A = Y(0), F = sum over the 24 points of zeta^(-ab) Y(w), G-invariant parts:
  F1. five-bar leg: down (3/2) A - F/6, lepton (3/2) A + F/4 (main's -3/2, up to the overall sign);
      ten leg: down -(1/2) A - F/12, lepton -(1/2) A - F/2;
      BOTH matter legs: down A - F/4 and lepton A - F/4: THE SAME MATRIX. The separation then disappears.
  F2. c = 5/2 is also the only ordering constant with zero trace on the matter half alone (the even half), so it does not
      need the exchange of empty and full, which maps the matter half to its conjugate (5 is odd).
  F3. High in the cusp F tends to 4 A on the heavy state (the row a = 0 gives four more copies of A), so O tends to
      5 A (x) |0><0|. The heaviest state's lepton over down tends to 3 on the five-bar leg AND on the ten leg: the
      average over the three colours of a sign, (1 + 1 - 1)/3. On both legs the heavy entry cancels.
  F4 (M124). Reading S: powers of |q| between heights 20 and 30: second to heaviest 1/2, lightest to second 1/2, the angles
      1/4 (2-3), 1/4 (1-2), 1/2 (1-3), for A against the 3-block at weight -3/2, each within 0.03. Reading S~: both light
      states at 1/2 below the heaviest; the 1-2 angle's power not predicted.
  F5. The signed charges, read from the 24 points' law alone: 0, 1/4, 3/4 (so +1/4 and -1/4 are distinct) in both readings.
  F6. The correction of post hoc 1's printed check: |R_1| = |theta_1(x + y) theta_1(x - y)| |e^(2 pi i tau (a_x^2 + a_y^2))| /
      |theta_1'(0)| to 1e-30.

    python3 -I -u wa4_posthoc2.py <grid.json> <the_canonical_cusp.json>
"""
import itertools
import os
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import wa4_zero_point as K  # noqa: E402

mp, np, say = K.mp, K.np, K.say
HALFP = [(0, 0)] + [(a, b) for a, b in K.PTS24 if (a, b) > ((-a) % 5, (-b) % 5)]
BASE = {"tau_1": mp.mpc("0.17", "1.45"), "tau_2": mp.mpc("-0.29", "1.08")}


# ---------------- the Fock space, states as sorted tuples of filled modes
def ext(A, k):
    return K.lift(A, k)


def trilinear():
    """T[I, J, h]: 10 (pairs I) x 5bar (quadruples J) x W* (h): the wedge of I with the hole of J, contracted with h:
    alpha in L^2 W, beta in L^4 W = W* (x) det, h in W*: T = alpha(beta, h)"""
    P2, P4 = list(itertools.combinations(range(5), 2)), list(itertools.combinations(range(5), 4))
    T = np.zeros((10, 5, 5))
    for j, q in enumerate(P4):
        x = next(i for i in range(5) if i not in q)                       # the hole; beta = (-1)^x e^x
        for i, (m, n) in enumerate(P2):
            if x == m:
                T[i, j, n] += (-1) ** x
            if x == n:
                T[i, j, m] -= (-1) ** x
    return T, P2, P4


def legs():
    T, P2, P4 = trilinear()
    ew, U = np.linalg.eigh(K.P5)
    U = U[:, ::-1]                                                        # modes 0-2: the 3, modes 3-4: the 2
    rng = np.random.default_rng(3)
    A = rng.normal(size=(5, 5)) + 1j * rng.normal(size=(5, 5))
    su = A - np.trace(A) / 5 * np.eye(5)
    act = lambda M, leg: (np.einsum("aI,ajh->Ijh", ext(M, 2), T) if leg == "10" else
                          np.einsum("aJ,iah->iJh", ext(M, 4), T) if leg == "5bar" else -np.einsum("xh,ijx->ijh", M.T, T))
    say("  the trilinear form is su(5)-invariant: |sum over the legs| %.1e" % np.abs(sum(act(su, g) for g in ("10", "5bar", "H"))).max())
    # in the basis adapted to P: down = Q d H-bar, lepton = e L H-bar, with the doublet direction 4 of H
    inv = {"1": np.eye(5), "F": np.diag([1 / 6] * 3 + [-1 / 4] * 2)}
    out = {}
    iQ, jd = P2.index((0, 4)), P4.index((1, 2, 3, 4))                      # Q colour 0 (0,4) with the hole 0, H = 4
    ie, jL = P2.index((3, 4)), P4.index((0, 1, 2, 4))                      # e (3,4) with the hole 3, H = 4
    for leg, sh in (("5bar", 4), ("10", 2)):
        for nm, M in inv.items():
            M = M.astype(complex)
            G = act(M, leg) - (2.5 * T if nm == "1" else 0)
            out[leg, nm] = (G[iQ, jd, 4] / T[iQ, jd, 4], G[ie, jL, 4] / T[ie, jL, 4])
    for nm in inv:
        out["both", nm] = tuple(x + y for x, y in zip(out["5bar", nm], out["10", nm]))
    return out


def job(a):
    y, w, rd, dps = a
    mp.mp.dps = dps
    M = K.Y("down", w[0], w[1], mp.mpc("0.17", y), mp.mpf(3) + mp.pi * y / 12, rd)
    return a, [[(mp.nstr(mp.re(M[i, j]), dps - 5), mp.nstr(mp.im(M[i, j]), dps - 5)) for j in range(3)] for i in range(3)]


def left(M):
    U, s, V = mp.svd_c(M)
    o = sorted(range(3), key=lambda k: s[k])                              # lightest to heaviest
    return mp.matrix(3, 3) + mp.matrix([[U[i, k] for k in o] for i in range(3)]), [s[k] for k in o]


def main():
    ends = {k: mp.mpf(repr(K.l2_table(sys.argv[1:3], t))) for k, t in BASE.items()}
    say("F1. the rule on each leg: coefficients of A and of F (down | lepton)")
    c = legs()
    for leg in ("5bar", "10", "both"):
        say("   %-5s down %+.6f A %+.6f F | lepton %+.6f A %+.6f F" % (leg, c[leg, "1"][0].real, c[leg, "F"][0].real,
                                                                     c[leg, "1"][1].real, c[leg, "F"][1].real))
    for k, t in BASE.items():
        for rd in ("S", "St"):
            Y0 = {w: K.to_np(K.Y("down", w[0], w[1], t, ends[k], rd)) for w in K.PTS}
            A, F = Y0[(0, 0)], sum(K.psi(-a * b) * Y0[(a, b)] for a, b in K.PTS24)
            M = {(leg, i): c[leg, "1"][i] * A + c[leg, "F"][i] * F for leg in ("5bar", "10", "both") for i in (0, 1)}
            say("   %s %-2s |lepton - down| / |down|: five-bar %.3f, ten %.3f, both matter legs %.1e" % (
                k, rd, *[np.linalg.norm(M[leg, 1] - M[leg, 0]) / np.linalg.norm(M[leg, 0]) for leg in ("5bar", "10", "both")]))
    say("F2. trace of N - c on the even half:", {x: 0 - x + 10 * (2 - x) + 5 * (4 - x) for x in (0, 2, 2.5, 3, 5)},
        "| on the odd half:", {x: 5 * (1 - x) + 10 * (3 - x) + (5 - x) for x in (0, 2, 2.5, 3, 5)})

    say("F6. |R_1| against theta_1(x + y) theta_1(x - y)")
    for k, t in BASE.items():
        w = 0
        for q in ((1, 2), (1, -4), (3, 2)):
            for a, b in ((mp.mpf("0.13"), mp.mpf("0.29")), (mp.mpf("0.31"), mp.mpf("-0.08"))):
                X, Y_ = q[0] * (a * t + b), q[1] * (a * t + b)
                f = abs(mp.exp(2j * mp.pi * t * ((q[0] * a) ** 2 + (q[1] * a) ** 2)) * K.th1(X + Y_, t) * K.th1(X - Y_, t) / K.t1prime(t))
                w = max(w, abs(abs(K.residues((q[0] * a, q[0] * b), (q[1] * a, q[1] * b), t)["1"]) / f - 1))
        say("   %s worst of six samples %s" % (k, mp.nstr(w, 3)))

    say("F5. the unitary of tau -> tau + 1 from the 24 points alone (the common solution of the 24 Gramian equations)")
    for k, t in BASE.items():
        for rd in ("S", "St"):
            rows = []
            for a, b in K.PTS24:
                B = K.to_np(K.Y("down", a, (a + b) % 5, t, ends[k], rd))
                C = K.to_np(K.Y("down", a, b, t + 1, ends[k], rd))
                rows.append(np.kron(np.eye(3), (B @ B.conj().T).T) - np.kron(C @ C.conj().T, np.eye(3)))
            u, s, vh = np.linalg.svd(np.vstack(rows))
            U = vh[-1].conj().reshape(3, 3)                               # row-major: C U - U B = 0 read as (B^T, C)
            ph = np.sort(np.angle(np.linalg.eigvals(U)) / (2 * np.pi) % 1)
            i0 = np.argmin([min(np.abs(np.sort((ph - ph[j]) % 1) - np.array([0, .25, .75])).max() for _ in (0,)) for j in range(3)])
            say("   %s %-2s null %.0e / %.0e; signed charges %s" % (k, rd, s[-1] / s[0], s[-2] / s[0], np.round(np.sort((ph - ph[i0]) % 1), 8)))

    say("F3, F4. high in the cusp (Re tau = 0.17; the end L = 3 + pi y / 12, any end obeying positivity)")
    HS, dps = (20, 30), 110
    with Pool(2) as P:
        got = dict(P.map(job, [(y, w, rd, dps) for y in HS for w in HALFP for rd in ("S", "St")], chunksize=2))
    mp.mp.dps = dps - 10
    mat = lambda T: mp.matrix([[mp.mpc(*v) for v in r] for r in T])
    for rd in ("S", "St"):
        q = {}
        for y in HS:
            A = mat(got[y, (0, 0), rd, dps])
            F = mp.zeros(3, 3)
            for a, b in HALFP[1:]:
                F += 2 * K.z5(-a * b) * mat(got[y, (a, b), rd, dps])
            UA, sA = left(A)
            h = UA[:, 2]
            v = (A.H * h) / sA[2]
            x = (h.H * F * v)[0] / (h.H * A * v)[0]
            say("   %-2s y = %d: F over A on the heavy state %s" % (rd, y, mp.nstr(x, 10)))
            Mt = {("5bar", "d"): A * 3 / 2 - F / 6, ("5bar", "l"): A * 3 / 2 + F / 4, ("10", "d"): -A / 2 - F / 12,
                  ("10", "l"): -A / 2 - F / 2, ("both", "d"): A - F / 4}
            for leg in ("5bar", "10"):
                sd, sl = left(Mt[leg, "d"])[1], left(Mt[leg, "l"])[1]
                say("      %-4s leg: lepton over down, heaviest, second, lightest: %s" % (leg, [mp.nstr(sl[i] / sd[i], 6) for i in (2, 1, 0)]))
            say("      both legs: the heaviest value over A's: %s" % mp.nstr(left(Mt["both", "d"])[1][2] / sA[2], 4))
            r = {"up 2/3": sA[1] / sA[2], "up 1/2": sA[0] / sA[1]}
            for leg in ("5bar", "10"):
                U3, s3 = left(Mt[leg, "d"])
                V = UA.H * U3
                r.update({leg + " down 2/3": s3[1] / s3[2], leg + " down 1/2": s3[0] / s3[1], leg + " V23": abs(V[1, 2]),
                          leg + " V12": abs(V[0, 1]), leg + " V13": abs(V[0, 2])})
            q[y] = r
        say("   %-2s powers of |q| between heights %d and %d: %s" % (rd, *HS, {k: mp.nstr(mp.log(q[HS[0]][k] / q[HS[1]][k]) / (
            2 * mp.pi * (HS[1] - HS[0])), 4) for k in q[HS[0]]}))


if __name__ == "__main__":
    main()
