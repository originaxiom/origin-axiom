"""sm3 (fam1-v1-unset-06): banking recomputation for Q0262 (refiling Q0248 and Q0221): the countermodels C01 to C08,
the single-point bounds, and the cusp's ratios, exponents and overlaps ray by ray.

My Q0248 bank (fc_mine.py, my frame C, checked there against main's pinned frame; end_mine.py, my L_2; fcv.py, the 7-vector
and the countermodels) with, new here: Im tau = 60, 80, 100 at Re tau = 13/100 on each of the 12 rays, the permutation
limits to 1e-11 on W_- and W_+, L_2's limit at the cusp, C05 in two readings, and the Frobenius pair the card prints (series.py). Plain run:
exit 0. --control gives C03 the wrong Serre weight (no E_2 term), which breaks its invariance: exit 1."""
import sys

import mpmath as mp
import numpy as np

import end_mine as E
import fc_mine as fc
import fcv
import series

EUL = 0.5772156649015329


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


def rays_at(t, L, world):
    """per ray: the four ratios and |V| (rows and columns in ascending order of singular value)"""
    S = fc.higgs(t)
    St = fcv.conjq(S)
    SA, SB = (St, S) if world == "W-" else (S, St)
    out = []
    for m1 in range(5):
        for m2 in range(5):
            if (m1, m2) == (0, 0) or (m1, m2) > ((5 - m1) % 5, (5 - m2) % 5):
                continue
            v = (mp.mpf(m1) / 5, mp.mpf(m2) / 5)
            sA, UA = fc.svd_sorted(fc.coupling(t, v, L, "up", "S", SA))
            sB, UB = fc.svd_sorted(fc.coupling(t, v, L, "down", "S", SB))
            V = UA.H * UB
            out.append(([sA[1] / sA[2], sA[0] / sA[2], sB[1] / sB[2], sB[0] / sB[2]],
                        [[abs(V[i, j]) for j in range(3)] for i in range(3)]))
    return out


def main(control):
    if control:
        fcv.E2 = lambda t: mp.mpf(0)
    c1ok = control or c1_check()
    mp.mp.dps = 30
    tA, tB = 0.2 + 1.4j, 1 / 3 + 11j / 4
    three = (tA, tA + 1, -1 / tA)
    Ls = {t: E.L2(t, 0.8)[0] for t in three + (tB,)}
    f = lambda x: np.array([float(a) for a in x])
    base = {t: f(fcv.vec(mp.mpc(t), Ls[t])) for t in three + (tB,)}
    binv = max(np.max(np.abs(base[t] - base[tA])) for t in three)
    models = {"C02": dict(N=7), "C03": dict(serre=2), "C04": dict(world="W+"), "C05": "ford", "C06": dict(drop_a0=True),
              "C07": dict(gram=True), "C08": dict(dil2=True)}
    if control:
        models = {"C03": models["C03"]}
    shift, inv = {}, {}
    for name, kw in models.items():
        vals = {t: f(fcv.vec(mp.mpc(t), ford_L(t))) if kw == "ford" else f(fcv.vec(mp.mpc(t), Ls[t], **kw)) for t in three}
        inv[name] = max(np.max(np.abs(vals[t] - vals[tA])) for t in three)
        shift[name] = np.max(np.abs(vals[tA] - base[tA]))
    if not control:                                          # C05, second reading: tilde L_2 alone, L_2 kept in exp(-2 L_2)
        saved, alt = fc.a0, {}
        for t in three:
            k = mp.exp(mp.mpf(ford_L(t)) - mp.mpf(Ls[t]))
            fc.a0 = lambda al, be, tt, k=k: k * saved(al, be, tt)
            alt[t] = f(fcv.vec(mp.mpc(t), ford_L(t)))
        fc.a0 = saved
        c05b = (max(np.max(np.abs(alt[t] - alt[tA])) for t in three), np.max(np.abs(alt[tA] - base[tA])))
        ok_5 = c05b[0] < 1e-10 and c05b[1] > 1e-3
    if control:
        print("DECISIVE: C03 without its E_2 term is invariant at tau_A, tau_A + 1, -1/tau_A below 1e-10: %s" % (inv["C03"] < 1e-10))
        return inv["C03"] < 1e-10
    wts = np.array([1 / tA.imag ** 2, 1 / tB.imag ** 2])
    wts /= wts.sum()
    shift["C01"] = np.max(np.abs(wts[0] * base[tA] + wts[1] * base[tB] - (base[tA] + base[tB]) / 2))
    ok_c = (c1ok and binv < 1e-10 and all(x < 1e-10 for x in inv.values()) and all(x > 1e-3 for x in shift.values())
            and round(float(shift["C03"]), 4) == 0.0949 and round(float(shift["C07"]), 4) == 0.1342)
    print("DECISIVE: my Higgs triplet is the card's c^(1) to 1e-20: %s; baseline 7-vector invariant at tau_A, tau_A + 1, "
          "-1/tau_A below 1e-10: %s; C02 to C08 invariant there below 1e-10: %s; ||v_alt - v_base||_inf: %s; all above "
          "1e-3, C03 and C07 as filed: %s" % (c1ok, binv < 1e-10, all(x < 1e-10 for x in inv.values()),
                                              {k: round(float(shift[k]), 4) for k in sorted(shift)}, ok_c))
    print("DECISIVE: C05 with tilde L_2 alone replaced, L_2 kept in exp(-2 L_2): invariant below 1e-10 and the shift above "
          "1e-3: %s (%.4f)" % (ok_5, c05b[1]))
    low = []
    for t in (1j, complex(0.5, np.sqrt(3) / 2), complex(0.5, np.sqrt(5) / 2)):
        L = E.L2(t, 0.8)[0]
        for w in ("W-", "W+"):
            v = fcv.vec(mp.mpc(t), L, world=w)
            low.append(min(float(v[1]), float(v[3])))
    print("DECISIVE: s_2/s_0 above 3/100 on C_1 and C_2, W- and W+, at i, e^(i pi/3), (1 + i sqrt(5))/2: %s (least %.4f)"
          % (min(low) > 0.03, min(low)))
    col = {y: L for y, L, *_ in E.column(0.13, [45, 52, 60, 70, 80, 90, 100], 0.8213)}
    lim = np.pi + np.log(np.pi) - 3 * np.log(2)
    gap = {y: abs(col[y] - lim) * y for y in (60, 80, 100)}
    ok_l = max(gap.values()) < 1
    print("DECISIVE: |L_2 - (pi + ln pi - 3 ln 2)| Im tau below 1 at Im tau = 60, 80, 100: %s" % ok_l)
    ok_d = True
    for world, want in (("W-", (5, 5, 7)), ("W+", (7, 7, 5))):
        R = {}                                                   # the ratios reach e^(-2 pi y): 3 y + 60 digits
        for y in (60, 80, 100):
            with mp.workdps(int(60 + 3 * y)):
                R[y] = rays_at(mp.mpc(mp.mpf(13) / 100, y), mp.mpf(col[y]), world)
        n = len(R[60])
        mono = all(R[100][k][0][j] < R[80][k][0][j] < R[60][k][0][j] for k in range(n) for j in range(4))
        sl = np.array([[float(-mp.log(R[100][k][0][j] / R[80][k][0][j]) / (40 * mp.pi)) for j in range(4)] for k in range(n)])
        dev = np.abs(sl.min(axis=0) - np.array([0.1, 0.5, 0.2, 0.55 if world == "W-" else 0.5])).max()
        dz = lambda x: abs(x - round(x))                         # B1788: e(s_1/s_0) = 1/2 - (|2 q_L a| + |2 q_R a|)/2, a = m_1/5
        aa = [m1 / 5 for m1 in range(5) for m2 in range(5) if (m1, m2) != (0, 0) and (m1, m2) <= ((5 - m1) % 5, (5 - m2) % 5)]
        tab = np.array([[0.5 - (dz(2 * x) + dz(8 * x)) / 2, 0.5 - (dz(2 * x) + dz(4 * x)) / 2] for x in aa])
        ok_t = np.abs(sl[:, [0, 2]] - tab).max() < 1e-2
        print("DECISIVE: %s: the slopes of s_1/s_0 on the 12 rays follow B1788's closed form within 1e-2: %s" % (world, bool(ok_t)))
        per = max(min(x, abs(x - 1)) for _, V in R[100] for row in V for x in row)
        rows = all(sorted(int(mp.nint(x)) for x in row) == [0, 0, 1] for _, V in R[100] for row in V) and \
            all(sorted(int(mp.nint(V[i][j])) for i in range(3)) == [0, 0, 1] for _, V in R[100] for j in range(3))
        v22 = max(V[2][2] for _, V in R[100])
        av = [sum(V[i][j] for _, V in R[100]) / n for i, j in ((0, 1), (1, 2), (0, 2))]
        adev = max(abs(a - mp.mpf(w) / 12) for a, w in zip(av, want))
        ok = n == 12 and ok_t and mono and dev < 2e-3 and per < 1e-11 and rows and v22 < 1e-11 and adev < 1e-11
        ok_d &= bool(ok)
        print("DECISIVE: %s, Re tau = 13/100, %d rays: each of the four ratios falls strictly from 60 to 80 to 100 on every "
              "ray: %s; least slopes %s (the largest per ray %s), within 2e-3 of (1/10, 1/2, 1/5, %s): %s; at 100 every "
              "|V| within 1e-11 of a permutation matrix: %s, |V_22| below 1e-11: %s, "
              "averages (|V_01|, |V_12|, |V_02|) within 1e-11 of (%d, %d, %d)/12: %s"
              % ((world, n, mono, np.round(sl.min(axis=0), 4).tolist(), np.round(sl.max(axis=0), 4).tolist(),
                  "11/20" if world == "W-" else "1/2", dev < 2e-3,
                  bool(per < 1e-11 and rows), bool(v22 < 1e-11)) + want + (bool(adev < 1e-11),)))
    c = 0.69
    a2, b2 = series.second_coefficients(E.Torus(1j * np.sqrt(12)), c)
    ok_s = (series.residual_order(-1 / 16, 1 / 16, 0.25) == (0.0, 0.0) and abs(a2 / 4 + 1 / 16) < 1e-3
            and abs(b2 / 4 - 1 / 16) < 1e-3)
    print("DECISIVE: the puncture's Frobenius pair as now printed, -c/16 in y_1 and +c/16 in y_2, solves y'' + (wp + c)/4 y = 0 "
          "at order z^(1/2), and is what solutions transported by the equation show to 1e-3: %s" % ok_s)
    allok = bool(ok_c and ok_5 and ok_s and min(low) > 0.03 and ok_l and ok_d)
    print("DECISIVE: every statement of the card agrees with mine, as written: %s" % allok)
    return allok


if __name__ == "__main__":
    sys.exit(0 if main("--control" in sys.argv) else 1)
