"""The closed ways of a history, one line for each kind: length | how much it turns on one round, in radians, with its hand | turns space over (1) or not (0) | what it leaves on the two records, modulo the trace | how many.
'How many' counts each way in both directions; a shorter one gone round k times counts 1/k, and for those that turn space over 2/k, since the least that keeps space goes round twice.
python3 closed_ways.py 4.4 FFFFFL > closed_ways/FFFFFL.txt        python3 closed_ways.py --use closed_ways/FFFFFL.txt   makes the counts of the page again from the file alone"""
import sys
import numpy as np
def lists(run, L):
    import where_the_sign_is_heard as W, one_alone as O
    ETA = O.ETA; D = W.history(run); R = D["radius"]; t = O.trace(run); reach = 2 * np.arcsinh(np.sqrt(np.sinh(L / 2) ** 2 * np.cosh(R) ** 2 + np.sinh(R) ** 2)); G, E = W.ball(D, reach, t); G, E = G[1:], E[1:]; out = []
    for over in (0, 1):
        H = D["T"] @ G if over else G; tr1 = np.einsum("nii->n", H) / 2; tr2 = np.einsum("nij,nji->n", H, H) / 2
        if over: ch, cs = tr1, np.zeros(len(H))
        else: s = np.sqrt(np.maximum(2 * (tr2 + 2) / 2 - tr1 ** 2, 0)); ch, cs = (tr1 + s) / 2, np.clip((tr1 - s) / 2, -1, 1)
        l = np.arccosh(np.maximum(ch, 1)); k = (l <= L) & (ch > 1 + 1e-9); h, l, cs, e = H[k], l[k], cs[k], E[k]
        def mid(M, v, c=cs): w = np.einsum("nij,nj->ni", M, v); u = np.einsum("nij,nj->ni", M, w); return u - v if over else u - 2 * c[:, None] * w + v
        s = W.inside(D, h, np.exp(-l), mid); k = s > 0; h, l, cs, e, s = h[k], l[k], cs[k], e[k], s[k]
        F = (h @ ETA - ETA @ np.swapaxes(h, 1, 2)) / 2; hand = np.sign(F[:, 0, 1] * F[:, 2, 3] - F[:, 0, 2] * F[:, 1, 3] + F[:, 0, 3] * F[:, 1, 2]); turn = np.zeros(len(l)) if over else hand * np.arccos(cs)
        key = np.stack([np.round(l * 1e5), np.round(np.abs(turn) * 1e4) * np.sign(turn), e[:, 0], e[:, 1]], 1).astype(np.int64); _, i, j = np.unique(key, axis=0, return_index=True, return_inverse=True); n = np.bincount(j.ravel(), s) / l[i]; out += [(l[a], turn[a], over, *e[a], b) for a, b in zip(i, n)]
    return D["vol"], t, sorted(out)
def read(path):
    head = open(path).readline().split(); return float(head[3].rstrip(";")), np.loadtxt(path, ndmin=2)
def counts(vol, X, chi, t):
    """numbers, steps, bendings, numbers with the turn put in, at the time t, less exp(-t) for the first and the last; the closed ways' part and the places' part"""
    l, th, o, a, b, n = X.T; sg = np.where((a * chi[0] + b * chi[1]) % 2, -1., 1.); h = np.exp(-l * l / (4 * t)) / np.sqrt(4 * np.pi * t); w = np.where(o == 1, 0., sg * n * l * h / (2 * (np.cosh(l) - np.cos(th)))); g = 1 / np.sqrt(4 * np.pi * t)
    return w.sum() + vol / (4 * np.pi * t) ** 1.5, (2 * np.cos(th) * w).sum() + vol / np.pi * (1 + 1 / (2 * t)) * g, (2 * np.cos(2 * th) * w).sum() + vol / np.pi * (4 + 1 / (2 * t)) * g, (np.where(o == 1, sg * n * l * h / (2 * np.sinh(l)), 0.)).sum()
if __name__ == "__main__":
    if sys.argv[1] == "--use":
        for path in sys.argv[2:]:
            vol, X = read(path); print(path, "lines", len(X), "| how many, all together, is whole for each length to %.0e" % max(abs(k * x - round(k * x)) for x in [X[(np.abs(X[:, 0] - u) < 1e-5) & (X[:, 2] == o), 5].sum() for u, o in {(round(r[0], 4), r[2]) for r in X[:40]}] for k in [min(range(1, 40), key=lambda k: abs(k * x - round(k * x)))]))
            for chi in ((0, 0), (0, 1), (1, 0), (1, 1)): c = counts(vol, X, chi, .8); print("   sign %d%d, at the time 0.8: numbers %.4f steps %.4f bendings %.4f, the turned ways' part %.4f" % (*chi, c[0] * np.exp(-.8), c[1], c[2], c[3] * np.exp(-.8)))
    else:
        L, run = float(sys.argv[1]), sys.argv[2]; vol, t, rows = lists(run, L); print("# %s volume %.8f; trace %d; every closed way up to the length %.2f. length, turning, space turned over, records a and b modulo the trace, how many" % (run, vol, t, L))
        for r in rows: print("%.6f %.5f %d %d %d %.5f" % r)
