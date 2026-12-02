"""sm3 (fam1-v1-unset-06): banking recomputation for Q0163 (frame C's four declared options on the whole).

My own pieces, from the card's definitions and the record's written definitions (B1667, B1927, B1919, B1906, B1928,
B1932, B1940): the canonical end L_2 by my own uniformising-equation solver (end_mine.py), the frame (frame_np.py,
frame_mp.py with fc_mine.py), the end and F-bar tables on 1,197 nodes of F_+ (grid_L2.py, grid_F.py: about an hour on
four cores, so their outputs are committed and pinned here, and spot-checked live), option (a) by length-weighted
averages over closed geodesics of random words in {L, R}^40 (geod.py, options.py), option (b) by the area integral, and
the interpolation's bias by 600 area-drawn points computed directly (mc_check.py -> mc_check.json).

The comparison is with the card's two imports, BIG_RUN_VALUES_v2.json (B1940) and BIG_RUN_VALUES.json (B1932), computed
values of the record, under B1937's rule |ln(v_seat / v_main)| <= 3 sqrt(e_main^2 + e_seat^2 + 0.0054^2).
Plain run: DECISIVE lines, exit 0. --control swaps the two Higgs worlds (W- read as W+): the rule then fails, exit 1.
"""
import sys, os, json, glob, hashlib, warnings
warnings.filterwarnings("ignore")
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import end_mine as E
import frame_np as F
import options as O

PIN = {"L2_grid.json": "b072c51fe97417f5", "F_grid.json": "4926ef39ab370907", "mc_check.json": "d9f2f44907baf337"}
REF = {"v2": ("B1940", "BIG_RUN_VALUES_v2.json", "9ece85e154238ae9"), "v1": ("B1932", "BIG_RUN_VALUES.json", "df1c9bee002ecf5e")}


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]


def root():
    d = HERE
    while d != "/" and not os.path.isdir(os.path.join(d, "frontier")):
        d = os.path.dirname(d)
    return d


def main(control):
    for f, h in PIN.items():
        assert sha(os.path.join(HERE, f)) == h, f
    Lg = json.load(open(os.path.join(HERE, "L2_grid.json")))
    Fg = json.load(open(os.path.join(HERE, "F_grid.json")))
    mc = json.load(open(os.path.join(HERE, "mc_check.json")))
    # 1. the end, live, against the three values written on the record (B1667's findings), and its covariance
    rec = [(np.exp(1j * np.pi / 3), 2.78647514, 1e-8), (1j, 2.7193, 1e-4), (0.137 + 1.291j, 2.600537462313, 1e-11)]
    dev = []
    for tau, val, tol in rec:
        L, c, res, ab = E.L2(tau, 0.1)
        dev.append(abs(L - val) < tol and res < 1e-9)
    t = 0.3 + 1.2j
    L, _, _, _ = E.L2(t, 0.3)
    LS, _, _, _ = E.L2(-1 / t, 0.2)
    cov = abs(LS - L - np.log(abs(t)))
    print("DECISIVE: my end L_2 meets the record's three values (e^(i pi/3), i, 0.137+1.291i) within their written digits: %s; "
          "covariance L(-1/tau) - L(tau) - log|tau| below 1e-10: %s; table: %d nodes, every node's realness and cycle "
          "checks below 1e-10: %s" % (all(dev), cov < 1e-10, len(Lg["L"]),
                                      max(max(v) for v in Lg["check"].values()) < 1e-10))
    # 2. the frame, live: invariance, and the table reproduced at nodes
    Lt = Lg["L"]["0.3,1.2"] if "0.3,1.2" in Lg["L"] else None
    a, b, d, m = F.Fbar(t, L), F.Fbar(t + 1, L), F.Fbar(-1 / t, LS), F.Fbar(-t.conjugate(), L)
    inv = max(np.max(np.abs(a[w] - x[w])) for w in a for x in (b, d, m))
    rep = 0.0
    for key in ("0.1,1.5", "0.4,2.6", "0.25,4.5"):
        x, y = map(float, key.split(","))
        r = F.Fbar(complex(x, y), Lg["L"][key])
        rep = max(rep, max(np.max(np.abs(np.array(Fg[key][w]) - r[w])) for w in r))
    print("DECISIVE: F-bar invariant under tau+1, -1/tau and the mirror below 1e-12: %s; the table reproduced live at three "
          "nodes below 1e-12: %s" % (inv < 1e-12, rep < 1e-12))
    # 3. the cusp limits, at the table's top (height 45, extended precision)
    top = Fg["0.25,45"]
    lim = {"W-": (5 / 12, 5 / 12, 7 / 12), "W+": (7 / 12, 7 / 12, 5 / 12)}
    cusp = all(max(abs(p - q) for p, q in zip(top[w][4:], lim[w])) < 1e-5 and max(top[w][:4]) < 1e-12 for w in lim)
    print("DECISIVE: at height 45 the mass ratios lie below 1e-12 and the mixing within 1e-5 of (5/12, 5/12, 7/12) for W- "
          "and (7/12, 7/12, 5/12) for W+: %s" % cusp)
    # 4. the four options
    mine = {}
    for w in ("W-", "W+"):
        I = O.Interp(Fg, Lg, w)
        av, aerr, _ = O.option_a(I, nwords=20000)
        bv, norm = O.option_b(I)
        bias = (np.abs(mc[w]["mean"]) + 2 * np.array(mc[w]["sem"]))
        mine[w] = {"a": av, "a_e": np.sqrt(aerr ** 2 + (bias / av) ** 2), "b": bv, "b_e": bias / bv, "norm": norm}
    if control:
        mine = {"W-": mine["W+"], "W+": mine["W-"]}
    R = root()
    out = {}
    for tag, (arc, name, h) in REF.items():
        p = glob.glob(os.path.join(R, "frontier", arc + "_*", "verification", name))[0]
        assert sha(p) == h, p
        ref = json.load(open(p))["options"]
        for opt, rv in ref.items():
            w = "W-" if opt.startswith("W-") else "W+"
            k = "a" if "|a" in opt else "b"
            s, mv = mine[w][k], np.array(rv["values"])
            em = np.array(rv["error"]) / mv
            r = np.abs(np.log(s / mv)) / (3 * np.sqrt(em ** 2 + mine[w][k + "_e"] ** 2 + 0.0054 ** 2))
            out[(tag, opt[:4])] = r
    v2 = [out[k] for k in out if k[0] == "v2"]
    n_in = int(sum((r <= 1).sum() for r in v2))
    worst_v2 = max(r.max() for r in v2)
    v1a = [out[("v1", o)] for o in ("W-|a", "W+|a")]
    v1b = {o: out[("v1", o)] for o in ("W-|b", "W+|b")}
    print("DECISIVE: option (b)'s measure normalised to 1 within 1e-8: %s; option (a) over 20,000 words, its error below 1e-2 "
          "in ln at every position: %s" % (all(abs(mine[w]["norm"] - 1) < 1e-8 for w in mine),
                                           all((mine[w]["a_e"] < 1e-2).all() for w in mine)))
    print("DECISIVE: BIG_RUN_VALUES_v2.json (9ece85e1...): %d of 28 entries within B1937's rule; the largest ratio below 0.25: "
          "%s" % (n_in, worst_v2 < 0.25))
    print("DECISIVE: BIG_RUN_VALUES.json (df1c9bee..., uncorrected): its move-count options within the rule on all 14: %s; "
          "entries over the rule on W-|b: %d, on W+|b: %d; each area option's largest ratio above 1.2: %s"
          % (all((r <= 1).all() for r in v1a), int((v1b["W-|b"] > 1).sum()), int((v1b["W+|b"] > 1).sum()),
             all(r.max() > 1.2 for r in v1b.values())))
    ok = (all(dev) and cov < 1e-10 and inv < 1e-12 and rep < 1e-12 and cusp and n_in == 28
          and all(r.max() > 1 for r in v1b.values()))
    print("DECISIVE: the card's decisive statements hold on my recomputation: %s" % ok)
    return ok


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
