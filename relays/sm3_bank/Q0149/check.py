"""sm3 (fam1-v1-unset-06): banking recomputation for Q0149, the parts decidable from the card's definitions.

Reuses my own end, frame and tables from relays/sm3_bank/Q0163 (see that script). Decided here: the deep-cusp limits at
tau = 1/7 + 80 i (my end continued to height 80, the frame at 30 + 2 Im tau digits); the C2 = (1, 2) and C3 = (-3, 6)
relation at all 24 points; the four options against BIG_RUN_VALUES_v2.json under rule A15 and B1932's file failing it on
the area options; and h_flow(mu_move), read as the uniform-letter word measure, against 0.90. Not decidable from the card
and not computed: the level-5 {L, R}^+ monoid, the Lyndon (177) and trace (37) sets and the 7-vector on them, the float64
underflow fraction, e_s in A15 (I use my own error).
Plain run: DECISIVE lines, exit 0. --control plants C3 = (-3, 5) in place of (-3, 6); the singular values then differ and
the run exits 1.
"""
import sys, os, json, glob, hashlib, warnings
warnings.filterwarnings("ignore")
import numpy as np
import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(HERE, "..", "Q0163")
sys.path.insert(0, BANK)
import end_mine as E
import frame_np as F
import frame_mp as M
import options as O
import geod


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]


def root():
    d = HERE
    while d != "/" and not os.path.isdir(os.path.join(d, "frontier")):
        d = os.path.dirname(d)
    return d


def main(control):
    # 1. the deep cusp, tau = 1/7 + 80 i
    ys = [45, 55, 65, 80]
    col = E.column(1 / 7, ys, 0.8213)
    L80 = col[-1][1]
    top = M.Fbar(1 / 7, 80, L80)
    lim = {"W-": (0, 0, 0, 0, 5 / 12, 5 / 12, 7 / 12), "W+": (0, 0, 0, 0, 7 / 12, 7 / 12, 5 / 12)}
    dev = max(max(abs(p - q) for p, q in zip(top[w], lim[w])) for w in lim)
    print("DECISIVE: at tau = 1/7 + 80 i (my end continued to height 80, its checks below 1e-9: %s) the 7-vectors lie within "
          "1e-9 of (0, 0, 0, 0, 5/12, 5/12, 7/12) for W- and (0, 0, 0, 0, 7/12, 7/12, 5/12) for W+: %s"
          % (max(r[3] for r in col) < 1e-9 and max(r[4] for r in col) < 1e-9, dev < 1e-9))
    # 2. C2 and C3
    if control:
        F.SECT["C3"] = (-3, 5)
    t, L = 0.23 + 1.37j, 2.5
    lt = L + 0.5 * np.log(t.imag) - F.EUL - np.log(np.pi)
    S = F.Smat(F.higgs(t))
    Y2 = {v: F.Ymat(S, F.Mw(t, v, L, "B", lt)) for v in F.POINTS}
    Y3 = {v: F.Ymat(S, F.Mw(t, v, L, "C3", lt)) for v in F.POINTS}
    sv = sum(np.allclose(np.linalg.svd(Y2[v])[1], np.linalg.svd(Y3[v])[1], rtol=1e-12, atol=0) for v in F.POINTS)
    tr = sum(np.max(np.abs(Y3[v] - Y2[v].T)) < 1e-12 * np.max(np.abs(Y2[v])) for v in F.POINTS)
    print("DECISIVE: C2 and C3 at tau = 0.23 + 1.37 i: equal singular values at %d of 24 points; Y_C3 = Y_C2^T at %d of 24 "
          "(the axis points); the card does not state which object its 'exact transpose equality' is" % (sv, tr))
    # 3. the options against the two files, rule A15 (my own errors in place of the card's undefined e_s)
    Lg = json.load(open(os.path.join(BANK, "L2_grid.json")))
    Fg = json.load(open(os.path.join(BANK, "F_grid.json")))
    mc = json.load(open(os.path.join(BANK, "mc_check.json")))
    mine, lens = {}, None
    for w in ("W-", "W+"):
        I = O.Interp(Fg, Lg, w)
        av, aerr, _ = O.option_a(I, nwords=20000)
        bv, _ = O.option_b(I)
        bias = np.abs(mc[w]["mean"]) + 2 * np.array(mc[w]["sem"])
        mine[w] = {"a": av, "a_e": np.sqrt(aerr ** 2 + (bias / av) ** 2), "b": bv, "b_e": bias / bv}
    R = root()
    worst = {}
    for arc, name, h in (("B1940", "BIG_RUN_VALUES_v2.json", "9ece85e154238ae9"), ("B1932", "BIG_RUN_VALUES.json", "df1c9bee002ecf5e")):
        p = glob.glob(os.path.join(R, "frontier", arc + "_*", "verification", name))[0]
        assert sha(p) == h
        for opt, rv in json.load(open(p))["options"].items():
            w, k = ("W-" if opt.startswith("W-") else "W+"), ("a" if "|a" in opt else "b")
            s, mv = mine[w][k], np.array(rv["values"])
            r = np.abs(np.log(s / mv)) / (3 * np.sqrt((np.array(rv["error"]) / mv) ** 2 + mine[w][k + "_e"] ** 2 + 0.0054 ** 2))
            worst[(arc, opt[:4])] = r.max()
    v2ok = all(worst[("B1940", o)] <= 1 for o in ("W-|a", "W-|b", "W+|a", "W+|b"))
    v1b = [worst[("B1932", o)] for o in ("W-|b", "W+|b")]
    print("DECISIVE: rule A15 against BIG_RUN_VALUES_v2.json: all four options within the bar: %s; B1932's area options "
          "beyond the bar on both: %s, beyond 1.5 times it on both: %s" % (v2ok, all(x > 1 for x in v1b), all(x > 1.5 for x in v1b)))
    # 4. the flow entropy of the uniform-letter measure: ln 2 per letter over the mean length per letter
    rng = np.random.default_rng(3)
    ell = []
    for _ in range(20000):
        wd = "".join(rng.choice(["L", "R"], 40))
        if wd in ("L" * 40, "R" * 40):
            continue
        ell.append(geod.axis(geod.word_mat(wd))[3] / 40)
    h = np.log(2) / np.mean(ell)
    print("DECISIVE: h_flow of the uniform-letter word measure (ln 2 over the mean length per letter, 40-letter words): "
          "below 0.90: %s, above 0.80: %s; h_flow of the area measure is 1 (the Liouville measure)" % (h < 0.90, h > 0.80))
    print("DECISIVE: not decidable from the card: the level-5 {L, R}^+ monoid, the Lyndon set of 177 and the trace set of 37 "
          "and the 7-vector on each, the '> 30%' bifurcation, the float64 underflow fraction, and e_s in A15; the card is "
          "returned whole")
    return sv == 24 and dev < 1e-9 and v2ok


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
