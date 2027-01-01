"""A224, second program: the hand of the closed word far out."""
import numpy as np, random, sys
from multiprocessing import Pool
src = open(__file__.replace("far.py", "remember.py")).read().split("def one(")[0]; exec(src)
# top of the word: (letter, kind), kind 0 ends with the letter, 1 ends with S. steps 0 L, 1 R, 2 L undone, 3 R undone
IX = {(u, s): i for i, (u, s) in enumerate([(1, 0), (-1, 0), (1, 1), (-1, 1)])}
ADD, FLIP, REM = [], [], []
for (u, s), i in IX.items():
    if s == 0: ADD += [(i, IX[1, 0], 0), (i, IX[-1, 0], 1)]; (REM if u == 1 else FLIP).append((i, 0, 2) if u == 1 else (i, IX[1, 1], 2)); (REM if u == -1 else FLIP).append((i, 0, 3) if u == -1 else (i, IX[-1, 1], 3))
    else: ADD += [(i, IX[-1, 1], 2), (i, IX[1, 1], 3)]; (REM if u == -1 else FLIP).append((i, 1, 0) if u == -1 else (i, IX[-1, 0], 0)); (REM if u == 1 else FLIP).append((i, 1, 1) if u == 1 else (i, IX[1, 0], 1))
LET = np.array([1, -1, 1, -1]); KIND = np.array([0, 0, 1, 1])
def mats(q, z):
    """R: chance (weighted z per step) that a site started in state x is removed, leaving kind s"""
    R = np.zeros((4, 2)); same = lambda i, s: IX[(int(LET[i]), s)]
    for _ in range(3000):
        N = np.zeros((4, 2))
        for i, s, j in REM: N[i, s] += z*q[j]
        for i, t, j in FLIP: N[i] += z*q[j]*R[t]
        for i, t, j in ADD:
            for s in (0, 1): N[i] += z*q[j]*R[t, s]*R[same(i, s)]
        if abs(N-R).max() < 1e-14: break
        R = N
    K = np.zeros((4, 4)); A = np.zeros((4, 4))
    for i, t, j in FLIP: K[i, t] += z*q[j]
    for i, t, j in ADD:
        A[i, t] += z*q[j]
        for s in (0, 1): K[i, same(i, s)] += z*q[j]*R[t, s]
    return R, np.linalg.inv(np.eye(4)-K), A
def rate(q):
    R, G, A = mats(q, 1.); esc = 1-R.sum(1); P = G@A*esc[None]/esc[:, None]; w, v = np.linalg.eig(P.T); pi = np.real(v[:, np.argmax(np.real(w))]); pi /= pi.sum()
    b = float(sum(pi[x]*G[x, y]*LET[y]*A[y, t]*esc[t]/esc[x] for x in range(4) for y in range(4) for t in range(4)))
    h = 1e-5; _, G2, A2 = mats(q, 1-h); lam = max(np.real(np.linalg.eigvals(G2@A2))); return b*h/(1-lam)
def weights(s, r, f): return np.array([1+s+r+f, 1-s-r+f, 1-s+r-f, 1+s-r-f])/4     # s: hand of the steps, r: record, f: adding
def fixed(args):
    q, n, seed = args; g = random.Random(seed); w = []
    for j in g.choices(range(4), q, k=n):
        for x in ST[j]: put(w, x)
    return whole(w)
def start(args):
    p, n, seed = args; r = random.Random(seed); c = [0]*4; w = []
    for k in range(n):
        u = r.random()*k; j = 0
        if k == 0: j = r.randrange(4)
        else:
            while u >= c[j]: u -= c[j]; j += 1
            if r.random() >= p: j = (j+1+r.randrange(3)) % 4
        c[j] += 1
        for x in ST[j]: put(w, x)
    return c+[whole(w)]
if __name__ == "__main__":
    print("answer at even weights", round(rate(weights(0, 0, 0)), 8)); e = 1e-3; k1 = rate(weights(e, 0, 0))/e; e = .02
    terms = [(1, 0, 0), (0, 1, 1), (3, 0, 0), (1, 2, 0), (1, 0, 2), (2, 1, 1), (0, 3, 1), (0, 1, 3), (1, 2, 2), (5, 0, 0), (3, 2, 0), (3, 0, 2), (1, 4, 0), (1, 0, 4)]
    rng = np.random.default_rng(1); X = rng.uniform(-.25, .25, (900, 3)); Y = np.array([rate(weights(*x)) for x in X]); mono = lambda X: np.stack([X[:, 0]**a*X[:, 1]**b*X[:, 2]**c for a, b, c in terms], 1)
    co, *_ = np.linalg.lstsq(mono(X), Y, rcond=None); print("k:", round(k1, 5), "; the product term:", round(rate(weights(0, e, e))/e/e, 4), "; fit of the answer, worst miss", float(f"{abs(mono(X)@co-Y).max():.1e}"))
    with Pool(2) as po:
        for c in ((.3, 0, 0), (0, .3, .3), (.2, -.2, .4), (0, .5, 0)):
            q = list(weights(*c)); r = po.map(fixed, [(q, 4000, i) for i in range(1500)], 50); print("control, weights", c, ": worked out", round(rate(np.array(q)), 5), "; walked", round(np.mean(r)/4000, 5), "+-", round(np.std(r)/4000/1500**.5, 5))
        t = .25-k1*k1
        for p in (.5, .7, .8):
            r = np.array(po.map(start, [(p, 6400, int(1000*p)*10**6+i) for i in range(3000)], 20), float); C = np.repeat(r[:, :4], 20, 0); W = np.repeat(r[:, 4], 20); n = 6400.; rec = {6400: W.copy()}; rng = np.random.default_rng(int(p*100)); T = 6400; out = []
            while n < 6400*4**18:
                m = round(n*(2**.05-1)); m = min(m, T*4-n); F = C/n; q = p*F+(1-p)/3*(1-F); dev = rng.standard_normal(C.shape)*np.sqrt(q); dev -= q*dev.sum(1, keepdims=True)
                d = m*q+np.sqrt(m)*dev; x = d/m*4-1; s, rr, f = (x[:, 0]-x[:, 1]-x[:, 2]+x[:, 3])/4, (x[:, 0]-x[:, 1]+x[:, 2]-x[:, 3])/4, (x[:, 0]+x[:, 1]-x[:, 2]-x[:, 3])/4
                W = W+m*(mono(np.stack([s, rr, f], 1))@co)+rng.standard_normal(len(W))*np.sqrt(t*m); C += d; n += m
                if n >= 4*T-.5: out.append((T, round(float(np.mean(rec[T]*W > 0)), 3))); T *= 4; n = float(T); rec = {T: W.copy()}
            print(f"p {p}: same hand of the closed word from T to 4T (60000 followed, from 3000 walked):", "  ".join(f"{a:.0e}: {b}" for a, b in out), flush=True)
