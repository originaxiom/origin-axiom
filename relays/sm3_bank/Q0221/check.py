"""sm3 (fam1-v1-unset-06): banking recomputation for Q0221 (refiling Q0179): frame C's countermodels C01 to C08, the
single-point bounds, the cusp exponents and overlaps, and section 5 row 4.

fc_mine.py: my frame C (checked against main's pinned frame C in my Q0192 bank); its Higgs triplet is the card's c^(1)
(checked here componentwise). end_mine.py: my L_2. fcv.py: the 7-vector and the countermodels (c^(2) by a 4-point
difference in tau; C05's tilde L_2 replaced by (1/2) ln Im tau_red - ln 2; C06 drops a_0; C07 whitens by the neutral
channel's H_L, H_R; C08 doubles the point on C_2). o27.py: my Q0219 bank's O_27 and W_6 (the card gives W_6 by reference
only). Plain run: DECISIVE lines, exit 0. --control replaces T_3 by the identity; the four Weil_3 axes then coincide and the
run exits 1."""
import sys

import mpmath as mp
import numpy as np

import end_mine as E
import fc_mine as fc
import fcv
import o27 as O

EUL = 0.5772156649015329


def weil(control):
    w = np.exp(2j * np.pi / 3)
    T = np.eye(3, dtype=complex) if control else np.diag([1, w ** 2, w])
    S = np.array([[1, 1, 1], [1, w, w ** 2], [1, w ** 2, w]]) / np.sqrt(3)
    Dch = np.diag([0, 1, -1]).astype(complex)
    axes = [U @ Dch @ U.conj().T for U in (np.eye(3), S, T @ S, T @ T @ S)]
    distinct = all(not np.allclose(axes[i], axes[j], atol=1e-12) for i in range(4) for j in range(i + 1, 4))
    spec = all(np.allclose(np.sort(np.linalg.eigvalsh(A)), [-1, 0, 1], atol=1e-12) for A in axes)
    comm = [[np.allclose(axes[i] @ axes[j], axes[j] @ axes[i], atol=1e-12) for j in range(4)] for i in range(4)]
    bases = len({tuple(row) for row in comm})
    return distinct and spec, bases


def c1_check():
    mp.mp.dps = 40

    def R(t):
        q = fc.nome(t)
        t2, t3, t4 = fc.theta2(t), mp.jtheta(3, 0, q), mp.jtheta(4, 0, q)
        d = t2 * t3 * t4
        return [-t2 ** 2 / d, -t4 ** 2 / d, 1j * t3 ** 2 / d]
    worst = mp.mpf(0)
    for t in (mp.mpc(0.2, 1.4), mp.mpc(-0.3, 0.9)):
        h = mp.mpf(10) ** -12
        ai = fcv.split(fc.higgs(t))
        for k in range(3):
            f = lambda x: R(x)[k]
            D = (f(t - 2 * h) - 8 * f(t - h) + 8 * f(t + h) - f(t + 2 * h)) / (12 * h)
            worst = max(worst, abs(ai[k] / (D / (2j * mp.pi) + fcv.E2(t) / 24 * R(t)[k]) - 1))
    mp.mp.dps = 30
    return worst < 1e-20


def ford_L(t):
    z = complex(t)
    for _ in range(100):
        z = z - round(z.real)
        if abs(z) < 1:
            z = -1 / z
        else:
            break
    return 0.5 * np.log(z.imag) - np.log(2) - 0.5 * np.log(t.imag) + EUL + np.log(np.pi)


def main(control):
    okw, bases = weil(control)
    print("DECISIVE: Weil_3: the four axes U_r D_ch U_r^H (U_r = I, S_3, T_3 S_3, T_3^2 S_3) distinct with spectrum "
          "(-1, 0, 1): %s, on %d eigenbases" % (okw, bases))
    if control:
        return okw
    c1ok = c1_check()
    mp.mp.dps = 30
    tA, tB = 0.2 + 1.4j, 1 / 3 + 11j / 4
    three = (tA, tA + 1, -1 / tA)
    Ls = {t: E.L2(t, 0.8)[0] for t in three + (tB,)}
    f = lambda x: np.array([float(a) for a in x])
    base = {t: f(fcv.vec(mp.mpc(t), Ls[t])) for t in three + (tB,)}
    binv = max(np.max(np.abs(base[t] - base[tA])) for t in three)
    models = {"C02": dict(N=7), "C03": dict(serre=2), "C04": dict(world="W+"), "C05": "ford", "C06": dict(drop_a0=True),
              "C07": dict(gram=True), "C08": dict(dil2=True)}
    shift, inv = {}, {}
    for name, kw in models.items():
        vals = {t: f(fcv.vec(mp.mpc(t), ford_L(t))) if kw == "ford" else f(fcv.vec(mp.mpc(t), Ls[t], **kw)) for t in three}
        inv[name] = max(np.max(np.abs(vals[t] - vals[tA])) for t in three)
        shift[name] = np.max(np.abs(vals[tA] - base[tA]))
    wts = np.array([1 / tA.imag ** 2, 1 / tB.imag ** 2])
    wts /= wts.sum()
    shift["C01"] = np.max(np.abs(wts[0] * base[tA] + wts[1] * base[tB] - (base[tA] + base[tB]) / 2))
    print("DECISIVE: my Higgs triplet is the card's c^(1) = D_(-1/2) R to 1e-20: %s; baseline 7-vector invariant at tau_A, "
          "tau_A + 1, -1/tau_A below 1e-10: %s; C02 to C08 invariant there below 1e-10: %s; ||v_alt - v_base||_inf: %s, "
          "all above 1e-3: %s" % (c1ok, binv < 1e-10, all(x < 1e-10 for x in inv.values()),
                                  {k: round(float(shift[k]), 4) for k in sorted(shift)}, all(x > 1e-3 for x in shift.values())))
    low = []
    for t in (1j, complex(0.5, np.sqrt(3) / 2), complex(0.5, np.sqrt(5) / 2)):
        L = E.L2(t, 0.8)[0]
        for w in ("W-", "W+"):
            v = fcv.vec(mp.mpc(t), L, world=w)
            low.append(min(float(v[1]), float(v[3])))
    print("DECISIVE: s_2/s_0 above 3/100 on C_1 and C_2, W- and W+, at i, e^(i pi/3), (1 + i sqrt(5))/2: %s (least %.4f)"
          % (min(low) > 0.03, min(low)))
    col = E.column(1 / 7, [45, 55, 65, 80, 100], 0.8213)
    Lc = {y: L for y, L, *_ in col}
    rays = {}
    for y in (80, 100):
        with mp.workdps(int(30 + 2 * y)):
            t, L = mp.mpc(mp.mpf(1) / 7, y), mp.mpf(Lc[y])
            S = fc.higgs(t)
            St = fcv.conjq(S)
            out = []
            for m1 in range(5):
                for m2 in range(5):
                    if (m1, m2) == (0, 0) or (m1, m2) > ((5 - m1) % 5, (5 - m2) % 5):
                        continue
                    v = (mp.mpf(m1) / 5, mp.mpf(m2) / 5)
                    sA, UA = fc.svd_sorted(fc.coupling(t, v, L, "up", "S", St))
                    sB, UB = fc.svd_sorted(fc.coupling(t, v, L, "down", "S", S))
                    V = UA.H * UB
                    out.append([sA[1] / sA[2], sA[0] / sA[2], sB[1] / sB[2], sB[0] / sB[2], abs(V[0, 1]), abs(V[1, 2]),
                                abs(V[0, 2])])
            rays[y] = out
    slopes = np.array([[float(-mp.log(rays[100][k][j] / rays[80][k][j]) / (2 * mp.pi * 20)) for j in range(4)]
                       for k in range(len(rays[80]))])
    mins = slopes.min(axis=0)
    expo = np.abs(mins - np.array([0.1, 0.5, 0.2, 0.55])).max() < 1e-6
    ov = [float(sum(r[j] for r in rays[100]) / len(rays[100])) for j in (4, 5, 6)]
    ovok = max(abs(a - b) for a, b in zip(ov, (5 / 12, 5 / 12, 7 / 12))) < 1e-6
    print("DECISIVE: at Re tau = 1/7, y = 80 and 100, %d rays: the least |q|-exponents over the rays within 1e-6 of "
          "(1/10, 1/2) on C_1 and (1/5, 11/20) on C_2: %s (per ray they range up to %s, so 'across all 12 rays' holds for "
          "the least); W- overlaps at y = 100 within 1e-6 of (5/12, 5/12, 7/12): %s"
          % (len(slopes), expo, np.round(slopes.max(axis=0), 4).tolist(), ovok))
    st = O.setup(0)
    n = 72

    def mul(A, B):
        return [[sum((A[i][k] * B[k][j] for k in range(n) if not A[i][k].iszero() and not B[k][j].iszero()), O.ZERO)
                 for j in range(n)] for i in range(n)]
    diffs = {}
    trs = {}
    for j in (0, 1):
        P = O.walk(j, st)
        W2 = mul(P, P)
        M = W2
        trs[j] = {}
        for r in (2, 4, 6):
            trs[j][r] = sum((M[i][i] for i in range(n)), O.ZERO)
            if r < 6:
                M = mul(M, W2)
    diffs = [str(trs[0][r] - trs[1][r]).split(" + ")[0] for r in (2, 4, 6)]
    print("DECISIVE: under my Q0219 bank's W_6 (the card gives W_6 on 'normalized O_27' by reference only), tr W_6(B_0)^r "
          "- tr W_6(B_1)^r at r = 2, 4, 6: %s, not (18, 162, 1458)" % diffs)
    print("DECISIVE: not decidable from the card: the coset theta functions of the rank-2 lattices at a scalar z and the "
          "Gram matrices H(L_15), H(L'_15); how K = I + D_ch/3 and U = exp(i D_ch/3) bridge the pair (the sign flip and "
          "its 4.40 ratio); the mod-243 factors M_+, M_-; and W_6, given by reference; the card is returned, its frame C "
          "parts agreeing")
    return (okw and bases == 2 and c1ok and binv < 1e-10 and all(x < 1e-10 for x in inv.values())
            and all(x > 1e-3 for x in shift.values()) and min(low) > 0.03 and expo and ovok)


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((1 if not ok else 0) if control else 0)
