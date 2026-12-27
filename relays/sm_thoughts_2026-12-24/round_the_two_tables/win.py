import sys, numpy as np, where_the_sign_is_heard as W
run, L, chis, t = sys.argv[1], float(sys.argv[2]), sys.argv[3].split(), 1.8; D, m, r, a, b = W.closed_ways(run, L); x = np.arange(0, 8.01, .5) if len(sys.argv) < 5 else np.arange(float(sys.argv[4]), float(sys.argv[5]) + .01, .5); V = D["vol"]
def window(chi, n):
    s = np.where((a["rec"] @ chi) % 2, -1., 1.); th = np.arccos(a["cos"]); w = s * a["share"] / (2 * (np.cosh(a["l"]) - a["cos"])) * (2 * np.cos(n * th) if n else 1.) * np.exp(-a["l"] ** 2 / (4 * t)) / np.sqrt(4 * np.pi * t); f = 2 if n == 0 else 1; return f * (V / np.pi * (1 if n else .5) * (n * n + 1 / (2 * t) + x ** 2) / np.sqrt(4 * np.pi * t) + np.array([(w * np.cos(a["l"] * y)).sum() for y in x]))
G = lambda v: (np.exp(-t * (x[:, None] - v) ** 2) + np.exp(-t * (x[:, None] + v) ** 2)).sum(1); f = lambda y: " ".join("%6.2f" % q for q in y); name = {0: "numbers", 1: "steps", 2: "bendings"}
print("v0:                 ", f(x))
for chi in chis:
    c = np.array([int(q) for q in chi]); no = chi == "00"
    for n in (0, 1, 2):
        v = np.concatenate([np.load("T_%s/clean_%s_%s.npz" % (run, k, chi))["v"] for k in ({0: ("0_1", "0_-1"), 1: ("1_0",), 2: ("2_0",)}[n])]); y = window(c, n); z = G(v) + ((2 * np.exp(t) * np.exp(-t * x ** 2) * np.cos(2 * t * x) if no else 0) if n == 0 else ((-1 if no else 1) if n == 1 else 2) * np.exp(-t * x ** 2)); print("%s %-8s ways    " % (chi, name[n]), f(y)); print("            less tones", f(y - z))
