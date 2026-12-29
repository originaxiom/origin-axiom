"""M162: whole tables of d and of e with what goes round put in, laws drawn at random, for the three laws, on the three computed histories that are their own reverse.
All in weights over the value (strength in four dimensions times the overlap): U = y11 s, a = y13 p, b = y31 p, block = y33 C.  Round the history: the force fills the corner, X c; the letter adds U a b/(16 pi pi) h to the block, and the neutral ones b n n (their leg alone: a size, not the whole).
law 1: all numbers as they come.  law 2: what gives mass does not count, y31 = - y13 alone.  law 3: law 2 and a little count, eps, in y11, y33, y13 + y31 and in the neutral ones' the same way.
python3 three_laws.py light_block.json"""
import sys, json
import numpy as np
Z = json.load(open(sys.argv[1])); K = 1 / (16 * np.pi ** 2); rng = np.random.default_rng(162); CORNER = {"LFLFLFFF 01": (6.0, 12.9), "FFFFFL 11": (3.4, 10.0), "LFLFFFF 11": (.13, .42)}
cx = lambda *s: rng.normal(size=s) / 2 ** .5 + 1j * rng.normal(size=s) / 2 ** .5
def tables(z, c, y11, y13, y31, y33, nn, X, hole=1., neutral=1.):
    """rows of d: step, A along, A lone; columns: size, B along the row, B lone.  of e, turned: the same with y13 and y31 changed about and the other corner"""
    rt = z["vol"] ** .5; s, p, C = z["s"] * rt, z["p"] * rt, np.diag(np.diag(np.array(z["C"]))) * rt; U, a, b = y11 * s, y13 * p, y31 * p; out = []
    for h, n, r, l, cc in ((z["h_d"], z["n_d"], a, b, c[0]), (z["h_e"], z["n_e"], b, a, c[1])):
        M = np.zeros((3, 3), complex); M[0, 0], M[0, 1], M[1, 0] = U, r, X * cc * l; M[1:, 1:] = y33 * C + K * (hole * np.conj(U) * a * b * np.diag(np.diag(np.array(h))) + neutral * b * nn * s * p * np.diag(np.diag(np.array(n)))); out.append(M)
    return out
lone = lambda M: abs(M[2, 2])
print("the lone pair, unlike over its own weight: the middle draw of 2000 (nine in ten below); by the lone d-kind's weight over the heaviest.  strengths about 1, X = 0.02")
for k, c in CORNER.items():
    z = Z[k]; C = np.array(z["C"]); print("==", k, "| own numbers: s/C lone %.2f, unlike h %.2f, neutral leg unlike %.2f" % (z["s"] / abs(C[1, 1]), z["h_d"][1][1] - z["h_e"][1][1], z["n_d"][1][1] - z["n_e"][1][1]))
    for eps in (1e-1, 1e-2, 1e-3, 1e-4):
        line = []
        for law, neutral in ((1, 0), (1, 1), (3, 1)):
            r, w, band = [], [], []
            for _ in range(2000):
                g = cx(8); n11, n13, n31, n33 = cx(4)
                if law == 1: y = g[0], g[1], g[2], eps * g[3]; nn = np.conj(n11) * n13 + np.conj(n31) * n33
                else: y = eps * g[0], g[1], -g[1] + eps * g[2], eps * g[3]; nn = eps * (np.conj(n11) * n13 - np.conj(n13) * n33)
                d, e = tables(z, c, *y, nn, .02, neutral=neutral); r.append(abs(lone(d) - lone(e)) / min(lone(d), lone(e))); w.append(lone(d) / np.linalg.norm(d)); rt = z["vol"] ** .5; U, a, b = abs(y[0]) * z["s"] * rt, abs(y[1]) * z["p"] * rt, abs(y[2]) * z["p"] * rt
                if not neutral: band.append(abs(lone(d) - lone(e)) / (K * U * a * b * abs(z["h_d"][1][1] - z["h_e"][1][1])))
            line.append("%.1e: %.2g (%.2g)%s" % (np.median(w), np.median(r), np.quantile(r, .9), "" if not band else ", never more than %.3f of the band" % max(band)))
        print("   eps %.0e | law 1, neutral ones left out  %s | law 1 with them  %s | law 3  %s" % (eps, *line))
print("\nlaw 3 on whole tables, eps = 0.003, X = 0.02, strengths about 1 (weights: singular values), 1000 draws: middle (one in twenty below, above)")
for k, c in CORNER.items():
    z = Z[k]; q = []
    for _ in range(1000):
        g = cx(4); g = g / np.abs(g); n = cx(4); eps = 3e-3; d, e = tables(z, c, eps * g[0], g[1], -g[1] + eps * g[2], eps * g[3], eps * (np.conj(n[0]) * n[1] - np.conj(n[1]) * n[3]), .02); sd, se = (np.linalg.svd(M)[1] for M in (d, e)); q.append((sd[0] / se[0], sd[1] / se[1], sd[2] / se[2]))
    f = lambda i: "%.3f (%.3f, %.3f)" % tuple(np.quantile(np.array(q)[:, i], (.5, .05, .95))); print("  %-12s heaviest d : e %s | middle %s, the corners' %.3f | lightest %s" % (k, f(0), f(1), c[0] / c[1], f(2)))
print("\nlaw 1: the most that U a b can be when the heaviest two weigh alike, M: %.4f M^3" % max(u * (1 - u * u) for u in np.linspace(0, 1, 20001)))
