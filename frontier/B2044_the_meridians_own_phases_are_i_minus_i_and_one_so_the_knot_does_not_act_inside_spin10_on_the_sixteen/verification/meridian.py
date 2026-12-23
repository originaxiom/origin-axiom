"""B2044 (the web seat's A136, section 4): the true meridian on the sixteen lines, its cycle products, and whether any element of the
Spin(10) torus times the bare permutation reproduces them (then the meridian lies in Spin(10) x U(1) for some matching of lines to states)."""
import glob, json, os, sys, itertools, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..', '..')
sys.path.insert(0, glob.glob(os.path.join(R, 'B2036_*', 'verification'))[0]); sys.path.insert(0, glob.glob(os.path.join(R, 'B2035_*', 'verification'))[0])
import sixteen as S6, waves as WV
W, orb, w0, five, mer, two, ok = S6.eight(); a_o, b_o = WV.figure_eight(W); z8 = np.exp(2j*np.pi/8)
def act_odd(i): j, m = W.line_of(a_o(W.lines[i])); return j, m
def act_even(i): j, m = W.line_of(W.u((1, 0), W.lines[i])); return j, m
img = {i: (act_odd(i) if W.parity[i] < 0 else act_even(i)) for i in range(16)}
# the cycles of the true meridian on the sixteen lines and their phase products
seen, cyc = set(), []
for i in range(16):
    if i in seen: continue
    c, j, m = [], i, 0
    while j not in c: c.append(j); seen.add(j); m += img[j][1]; j = img[j][0]
    cyc.append((tuple(c), m % 8))
# the Fock picture: wave = vacuum, even line pair(i, j) = e_i ^ e_j, odd line five[k] = the four-set without k (B2036's eight())
d = lambda i: tuple((p+q) % 2 for p, q in zip(W.label[i][0]+W.label[i][1], W.label[w0][0]+W.label[w0][1])); add = lambda p, q: tuple((x+y) % 2 for x, y in zip(p, q))
pair = {(i, j): next(k for k in range(16) if d(k) == add(d(five[i]), d(five[j]))) for i, j in itertools.combinations(range(5), 2)}
state = {w0: ()}; state.update({five[k]: tuple(x for x in range(5) if x != k) for k in range(5)}); state.update({v: k for k, v in pair.items()})
# a torus element t = (d_0..d_4) with the permutation mer on the modes, on the spinor (det^(-1/2) included), acts on the state S by sign * prod_{k in S} d_k * D^(-1/2)
def model_products(th, g):            # th: angles of d_k (in units of 2 pi), g: an extra overall phase (U(1) outside Spin(10)), returns each cycle's product phase / 2pi mod 1
    out = []
    for c, _ in cyc:
        tot = 0.
        for line in c:
            S = state[line]; tot += sum(th[k] for k in S)-0.5*sum(th)+g
        sg = 1
        S0 = state[c[0]]; perm = [mer[k] for k in S0]                 # the sign of carrying the ordered set S0 round the cycle back to itself
        L = len(c); Sk = list(S0)
        for _ in range(L): Sk = [mer[k] for k in Sk]
        # Sk is a permutation of S0 after L steps: its sign
        idx = [list(S0).index(x) for x in Sk]; inv = sum(1 for a in range(len(idx)) for b in range(a+1, len(idx)) if idx[a] > idx[b])
        out.append((tot+(0.5 if inv % 2 else 0.)) % 1.)
    return np.array(out)
target = np.array([m/8. for _, m in cyc]) % 1.
print("cycles of the true meridian (lines, phase product as a power of zeta_8):"); [print("  ", c, "zeta_8^%d" % m) for c, m in cyc]
# search: least squares on the circle over (th, g)
rng = np.random.default_rng(1); best = (9, None)
def loss(x):
    r = (model_products(x[:5], x[5])-target+.5) % 1.-.5; return float((r**2).sum())
from scipy.optimize import minimize
for _ in range(400):
    x0 = rng.uniform(0, 1, 6); res = minimize(loss, x0, method="Nelder-Mead", options={"xatol": 1e-12, "fatol": 1e-14, "maxiter": 6000})
    if res.fun < best[0]: best = (res.fun, res.x)
print("best fit, Spin(10) torus x U(1) x the bare permutation: residual", best[0])
best0 = (9, None)
for _ in range(400):
    x0 = rng.uniform(0, 1, 5); res = minimize(lambda x: loss(np.append(x, 0.)), x0, method="Nelder-Mead", options={"xatol": 1e-12, "fatol": 1e-14, "maxiter": 6000})
    if res.fun < best0[0]: best0 = (res.fun, res.x)
print("best fit inside Spin(10) alone (no extra phase): residual", best0[0])

# the control: B2036's own lift of the bare permutation, read on the same sixteen states, must fit with residual zero
P, det = S6.lift(mer); EV = S6.EVEN; NUM = S6.NUM
fock = {}                                    # Fock index of each even subset, from the number basis of S6.modes()
for idx in EV:
    occ = tuple(k for k in range(5) if (idx >> (4-k)) & 1); fock[occ] = idx
def fock_index(S): return fock[tuple(sorted(S))]
img_P = {}
for line, S in state.items():
    v = np.zeros(32, complex); v[fock_index(S)] = 1; w = P@v; j = int(np.argmax(np.abs(w))); assert abs(abs(w[j])-1) < 1e-9
    back = next(l for l, T in state.items() if fock_index(T) == j); img_P[line] = (back, np.angle(w[j])/(2*np.pi))
seenP, cycP = set(), []
for i in range(16):
    if i in seenP: continue
    c, j, ph = [], i, 0.
    while j not in c: c.append(j); seenP.add(j); ph += img_P[j][1]; j = img_P[j][0]
    cycP.append((tuple(c), ph % 1.))
same = sorted(c for c, _ in cycP) == sorted(c for c, _ in cyc)
print("the control: B2036's lift has the same cycles as the true meridian:", same)
targetP = np.array([dict(cycP)[c] for c, _ in cyc]) % 1.
bestP = (9, None)
for _ in range(200):
    x0 = rng.uniform(0, 1, 6); res = minimize(lambda x: float(((((model_products(x[:5], x[5])-targetP)+.5) % 1.-.5)**2).sum()), x0, method="Nelder-Mead", options={"xatol": 1e-12, "fatol": 1e-14, "maxiter": 6000})
    if res.fun < bestP[0]: bestP = (res.fun, res.x)
print("the control's fit residual (must be ~0):", bestP[0])

out = {"cycles of the true meridian, lines and the power of zeta_8": [[list(c), m] for c, m in cyc],
       "the five: fixed line, swaps, and the meridian squared on each swap": None,
       "best fit, Spin(10) torus with an extra U(1), residual": best[0], "best fit inside Spin(10), residual": best0[0],
       "the control: B2036's lift, same cycles": same, "the control's fit residual": bestP[0]}
ph5 = {i: img[i] for i in five}; fx = [i for i in five if ph5[i][0] == i]; sw = sorted({tuple(sorted((i, ph5[i][0]))) for i in five if ph5[i][0] != i})
out["the five: fixed line, swaps, and the meridian squared on each swap"] = {"fixed": fx, "on the fixed line, power of zeta_8": [ph5[i][1] for i in fx], "swaps": [list(p) for p in sw], "squared on each swap, power of zeta_8": [(ph5[i][1]+ph5[j][1]) % 8 for i, j in sw]}
A_, B_ = (np.zeros((5, 5), complex) for _ in range(2))
for col, i in enumerate(five):
    j, m = W.line_of(a_o(W.lines[i])); A_[five.index(j), col] = z8**m; j, m = W.line_of(b_o(W.lines[i])); B_[five.index(j), col] = z8**m
out["no combination of the five is kept: smallest singular value of [A - 1; B - 1]"] = float(np.linalg.svd(np.vstack([A_-np.eye(5), B_-np.eye(5)]), compute_uv=False).min())
json.dump(out, open(os.path.join(HERE, "meridian.json"), "w"), indent=1)
print("no combination of the five is kept: smallest singular value", out["no combination of the five is kept: smallest singular value of [A - 1; B - 1]"])
