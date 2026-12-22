"""sm3 (fam1-v1-unset-06): banking recomputation for Q0218 (refiling Q0149): frame C's four options, the deep cusp, the
binary64 test, C2 and C3, and the Lyndon bifurcation across C01.

My own end, frame and tables (end_mine.py: L_2 from Lame's equation by monodromy; fc_mine.py and frame_mp.py: frame C in
mpmath; F_grid.json and L2_grid.json, my tables of Q0163; options.py, geod.py: the area integral and closed geodesics;
words.py: the word sets). splitmix64's letters: one output per letter, R when the low bit is 1 (the card does not say),
every word-dependent statement also checked with the top bit. "binary64 SVD": numpy's SVD of each coupling computed at
160 digits and rounded to binary64. Plain run: DECISIVE lines, exit 0. --control plants C3 = (-3, 5) in place of (-3, 6);
the singular-value ratios then differ and the run exits 1."""
import glob
import hashlib
import json
import os
import sys
import warnings

warnings.filterwarnings("ignore")
import mpmath as mp
import numpy as np

import end_mine as E
import fc_mine as fc
import frame_mp as M
import options as O
import words as W

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = {"B1940": ("BIG_RUN_VALUES_v2.json", "9ece85e154238ae9c1fc3dc1664fbb3230a818096a3fcb608a5e22efca168115"),
         "B1932": ("BIG_RUN_VALUES.json", "df1c9bee002ecf5eeb7f1f360e497a5c091bf092cdbaa499352ea3201d02b536")}
CUSP = {"W-": (0, 0, 0, 0, 5 / 12, 5 / 12, 7 / 12), "W+": (0, 0, 0, 0, 7 / 12, 7 / 12, 5 / 12)}


def root():
    d = HERE
    while d != "/" and not os.path.isdir(os.path.join(d, "frontier")):
        d = os.path.dirname(d)
    return d


def binary64(x, y, L, dps=160):
    """W-'s 7-vector at x + i y at dps digits, and from numpy's SVD of the same couplings rounded to binary64"""
    with mp.workdps(dps):
        t, L = mp.mpc(x, y), mp.mpf(L)
        S = fc.higgs(t)
        ai, aj, ak = M.split(S)
        St = M.build(mp.conj(ai), mp.conj(aj), mp.conj(ak))
        am, af = np.zeros(7), np.zeros(7)
        for m1, m2 in M.POINTS:
            v = (mp.mpf(m1) / 5, mp.mpf(m2) / 5)
            YA, YB = fc.coupling(t, v, L, "up", "S", St), fc.coupling(t, v, L, "down", "S", S)
            sA, UA = fc.svd_sorted(YA)
            sB, UB = fc.svd_sorted(YB)
            V = UA.H * UB
            am += [float(q) for q in (sA[1] / sA[2], sA[0] / sA[2], sB[1] / sB[2], sB[0] / sB[2], abs(V[0, 1]),
                                      abs(V[1, 2]), abs(V[0, 2]))]

            def asc(Y):
                Yf = np.array([[complex(Y[i, j]) for j in range(3)] for i in range(3)])
                U, s, _ = np.linalg.svd(Yf)
                k = np.argsort(s)
                return s[k], U[:, k]
            a, Ua = asc(YA)
            b, Ub = asc(YB)
            Vf = Ua.conj().T @ Ub
            af += [a[1] / a[2], a[0] / a[2], b[1] / b[2], b[0] / b[2], abs(Vf[0, 1]), abs(Vf[1, 2]), abs(Vf[0, 2])]
    return am / 24, af / 24


def main(control):
    # the end at i and e^(i pi/3): the A and B cycles agree, the Fuchsian residual
    endchk = []
    for tau in (1j, complex(0.5, np.sqrt(3) / 2)):
        L, c, res, ab = E.L2(tau)
        endchk.append(max(res, abs(ab[0][0] - ab[1][0])))
    # the deep cusp
    col = E.column(1 / 7, [45, 55, 65, 80], 0.8213)
    Ls = {y: L for y, L, *_ in col}
    top = M.Fbar(1 / 7, 80, Ls[80])
    cusp = max(max(abs(p - q) for p, q in zip(top[w], CUSP[w])) for w in CUSP)
    print("DECISIVE: my end at i and e^(i pi/3) checked (Fuchsian residual and the A and B cycles) below 1e-8: %s; at "
          "1/7 + 80 i the 7-vectors lie within 1e-9 of (0, 0, 0, 0, 5/12, 5/12, 7/12) for W- and (0, 0, 0, 0, 7/12, 7/12, "
          "5/12) for W+: %s" % (max(endchk) < 1e-8, cusp < 1e-9))
    # C2 and C3 at 50 digits
    mp.mp.dps = 50
    t, L = mp.mpc("0.23", "1.37"), mp.mpf("2.5")
    if control:
        fc.SECTORS["lep"] = (-3, 5)
    c23 = mp.mpf(0)
    for m1, m2 in M.POINTS:
        v = (mp.mpf(m1) / 5, mp.mpf(m2) / 5)
        s2, _ = fc.svd_sorted(fc.coupling(t, v, L, "down"))
        s3, _ = fc.svd_sorted(fc.coupling(t, v, L, "lep"))
        c23 = max(c23, abs(s2[1] / s2[2] - s3[1] / s3[2]), abs(s2[0] / s2[2] - s3[0] / s3[2]))
    c23ok = c23 < mp.mpf(10) ** -35
    print("DECISIVE: C2 = (1, 2) and C3 = (-3, 6) singular-value ratios equal at all 24 points below 1e-35: %s" % c23ok)
    if control:
        return c23ok
    # binary64
    m45, f45 = binary64(1 / 7, 45, Ls[45])
    loss = abs(f45[1] - m45[1]) / m45[1]
    ov = max(max(abs(a - b) for a, b in zip(binary64(x, y, Ls[y])[1][4:], CUSP["W-"][4:]))
             for y in (45, 55, 65) for x in (1 / 7, 8 / 7))
    print("DECISIVE: binary64 SVD at 1/7 + 45 i loses more than 0.999999 of s_2/s_0(C1): %s; its largest overlap error "
          "against (5/12, 5/12, 7/12) on the six points exceeds 0.15: %s" % (loss > 0.999999, ov > 0.15))
    # the four options under rule A15, both readings of the letters
    Lg = json.load(open(os.path.join(HERE, "L2_grid.json")))
    Fg = json.load(open(os.path.join(HERE, "F_grid.json")))
    R = root()
    files = {}
    for arc, (name, h) in FILES.items():
        p = glob.glob(os.path.join(R, "frontier", arc + "_*", "verification", name))[0]
        assert hashlib.sha256(open(p, "rb").read()).hexdigest() == h
        files[arc] = json.load(open(p))["options"]
    worst, wash, hflow = {}, [], {}
    I = {w: O.Interp(Fg, Lg, w) for w in ("W-", "W+")}
    area = {w: O.option_b(I[w])[0] for w in I}
    moves = {}
    for bit in ("low", "high"):
        ws = W.move_words(bit=bit)
        hflow[bit] = np.log(2) / np.mean([W.geod.axis(W.geod.word_mat(x))[3] / 240 for x in ws])
        for w in I:
            moves[(bit, w)] = W.move_option(I[w], ws)
            for arc in files:
                for opt, rv in files[arc].items():
                    if not opt.startswith(w):
                        continue
                    s, e = moves[(bit, w)] if "|a" in opt else (area[w], np.zeros(7))
                    m, em = np.array(rv["values"]), np.array(rv["error"])
                    r = np.abs(np.log(s / m)) / (3 * np.sqrt((em / m) ** 2 + (e / s) ** 2 + 0.0054 ** 2))
                    worst[(bit, arc, opt[:4])] = r.max()
                    wash.append(s[0])
    a15 = all(worst[(b, "B1940", o)] <= 1 for b in ("low", "high") for o in ("W-|a", "W-|b", "W+|a", "W+|b"))
    b32 = [worst[("low", "B1932", o)] for o in ("W-|b", "W+|b")]
    print("DECISIVE: rule A15 against BIG_RUN_VALUES_v2.json, all four options within the bar on both readings of the "
          "letters: %s; B1932's area options beyond 1.5 times the bar: %s; s_1/s_0(C1) above 0.20 on all four: %s; "
          "h_flow(mu_move) below 0.90 on both readings: %s" % (a15, all(x > 1.5 for x in b32), min(wash) > 0.20,
                                                               all(h < 0.90 for h in hflow.values())))
    # the Lyndon bifurcation
    ly = W.lyndon(10)
    s10 = [x for x in ly if W.level5(x)]
    t15 = [x for x in W.lyndon(15) if W.trace(x) <= 15 and W.level5(x)]
    mono, gap = True, True
    for w in I:
        v10, v15, va = W.weighted(I[w], s10), W.weighted(I[w], t15), area[w]
        mono = mono and all(v10[j] > v15[j] > va[j] for j in (0, 2)) and all(v10[j] < v15[j] < va[j] for j in (4, 6))
        for bit in ("low", "high"):
            gap = gap and max(abs(va - moves[(bit, w)][0]) / moves[(bit, w)][0]) > 0.30
        gap = gap and max(abs(va - v10) / v10) > 0.30
    print("DECISIVE: Lyndon words with both letters, |w| <= 10: %d; level-5 filtered %d; with tr <= 15 filtered %d; the "
          "7-vector monotone from the |w| <= 10 set to the trace set to the area measure for W- and W+: %s; relative gap "
          "above 0.30 against the move-count measure and the |w| <= 10 set: %s" % (len(ly), len(s10), len(t15), mono, gap))
    ok = (max(endchk) < 1e-8 and cusp < 1e-9 and c23ok and loss > 0.999999 and ov > 0.15 and a15
          and all(x > 1.5 for x in b32) and min(wash) > 0.20 and all(h < 0.90 for h in hflow.values())
          and (len(ly), len(s10), len(t15)) == (224, 177, 37) and mono and gap)
    print("DECISIVE: every statement of the card agrees: %s" % ok)
    return ok


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((1 if not ok else 0) if control else 0)
