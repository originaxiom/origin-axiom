"""What is the argument's own parting (a sign on two of the five letters) worth on a whole closed history, all closed ways together, at a fixed curving?  Own lists of closed ways, those that turn space over with them (where_the_sign_is_heard.py).   python3 sign_worth.py RUN longest"""
import sys, json
sys.path[:0] = ["../../sm_M135_B2120", ".."]
import numpy as np, where_the_sign_is_heard as W, one_alone as O
rows = json.load(open("../../sm_M136_B2122/rows.json"))
for r, (X, sg) in rows.items(): O.FOUND.setdefault(r, ([complex(*z) for z in X], tuple(sg)))
run, longest = sys.argv[1], float(sys.argv[2]); D, _, _, a, b = W.closed_ways(run, longest); N = O.trace(run); th = np.arccos(np.clip(a["cos"], -1, 1)); w = a["share"] / (2 * (np.cosh(a["l"]) - a["cos"])); wb = b["share"] / (2 * np.sinh(b["l"]))
def worth(sa, sb, end):
    """sa, sb: the sign of each way; five letters with the sign on two"""
    u, q = np.polynomial.legendre.leggauss(160); lo, hi = np.log(1e-4), np.log(end); ts = np.exp(lo + (u + 1) / 2 * (hi - lo)); dt = q / 2 * (hi - lo) / ts ** 2; tot = np.zeros(len(a["l"])); totb = np.zeros(len(b["l"]))
    for t, d in zip(ts, dt):
        h, g = np.exp(-a["l"] ** 2 / 4 / t) / np.sqrt(4 * np.pi * t), np.exp(-b["l"] ** 2 / 4 / t) / np.sqrt(4 * np.pi * t); e = np.exp(-t); f = 1.5 * e + np.cos(th); m = 2 * (2 * e + 2 * np.cos(th)) + 2 * (2 * e ** 4 + 4 * np.cos(th) * e ** 3 + 2 * np.cos(2 * th)); n = 12 + 12 * sa; tot += d * w * h * (f * n - m * (1 + (3 + 2 * sa) + (3 + 1 + 6 * sa))); totb += d * wb * g * 1.5 * e * (12 + 12 * sb)
    return tot, totb
for c in ((0, 1), (1, 0), (1, 1)):
    if O.after(run, c) != c: continue
    sa, sb = 1 - 2 * ((a["rec"] @ np.array(c)) % 2), 1 - 2 * ((b["rec"] @ np.array(c)) % 2)
    if N % 2: continue
    t, tb = worth(sa, sb, 1.0); t2, tb2 = worth(sa, sb, 3.0); i = np.argsort(-np.abs(t))[:400]; short = {}
    for j in i: k = (round(a["l"][j], 3), int(sa[j]), int(round(np.degrees(th[j])))); short[k] = short.get(k, 0) + t[j]
    top = sorted(short.items(), key=lambda z: -abs(z[1]))[:4]; print("%-10s sign %d%d  volume %6.3f | the argument's sign is worth %9.0f (times up to 1), %9.0f (up to 3); of it the ways that turn space over %5.0f | the strongest ways: %s" % (run, *c, D["vol"], t.sum() + tb.sum(), t2.sum() + tb2.sum(), tb.sum(), "; ".join("%.3f %s%d deg: %.0f" % (k[0], "signed " if k[1] < 0 else "", k[2], v) for k, v in top)), flush=True)
