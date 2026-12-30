"""B2136: main's own check of the web seat's A201, with nothing of its programs opened for it.  No data.
1. Einstein's law for a closed space of the round kind with three unlike lengths (x = 2 ln length, time counted by the volume), solved by number toward the beginning.
   Between two turns the three rates stand; from them alone u = (largest)/(middle).  Does each turn do u -> u - 1, or 1/(u - 1) if that is below one?
   In amounts, u = r/s: the smaller is taken from the larger, and the names are changed if need be: our add and our exchange, undone.
2. The control: a flat space, the same start: no turn at all.   3. Which of the three goes against the two others.
4. The next letter, by walking one long history from a random start and counting, and not by the integral.   python3 gravity_writes.py"""
import numpy as np, random
from scipy.integrate import solve_ivp
def field(t, y, k):
    x, v = y[:3], y[3:]; e = np.exp(np.clip(x, -700, 60)); return np.concatenate([v, k * np.array([(e[1] - e[2]) ** 2 - e[0] ** 2, (e[2] - e[0]) ** 2 - e[1] ** 2, (e[0] - e[1]) ** 2 - e[2] ** 2])])
def constraint(y, k):
    x, v = y[:3], y[3:]; e = np.exp(np.clip(x, -700, 60)); return v[0] * v[1] + v[1] * v[2] + v[2] * v[0] - k * (np.sum(e ** 2) - 2 * (e[0] * e[1] + e[1] * e[2] + e[2] * e[0]))
def run(u, k=1.0, turns=9):
    p = np.array([-u, 1 + u, u * (1 + u)]) / (1 + u + u * u); y = np.concatenate([[-9.0, -14.0, -18.0], -p]); out = []; against = []
    y[3:] = -p; T = 0
    # mend the constraint by the last rate
    v = y[3:]; e = np.exp(y[:3]); rhs = k * (np.sum(e ** 2) - 2 * (e[0] * e[1] + e[1] * e[2] + e[2] * e[0])); v[2] = (rhs - v[0] * v[1]) / (v[0] + v[1])
    for _ in range(60 * turns):
        rate = y[3:]; q = rate / rate.sum(); grow = rate > 0; span = min([max(-(y[i]) / rate[i], 0) for i in range(3) if grow[i]] + [30 / np.abs(rate).max()])
        s = solve_ivp(field, (0, max(span * .35, .4 / np.abs(rate).max())), y, args=(k,), method="DOP853", rtol=1e-12, atol=1e-14); y = s.y[:, -1]; q = y[3:] / y[3:].sum(); flat = np.abs(field(0, y, k)[3:]).max() < 1e-11 * np.abs(y[3:]).max() ** 2
        if flat:
            o = np.sort(q); uu = o[2] / o[1]
            if not out or abs(uu - out[-1]) > 1e-4: out.append(uu); against.append(int(np.argmin(q)) + 1)
        if len(out) > turns: break
    return out, against, abs(constraint(y, k)) / np.abs(y[3:]).max() ** 2
step = lambda u: u - 1 if u >= 2 else 1 / (u - 1)
if __name__ == "__main__":
    for u in (3.7182818, 2.4142136 + .3, 5.123):
        o, a, c = run(u); pred = [o[0]]
        for _ in o[1:]: pred.append(step(pred[-1]))
        print("u by Einstein's law :", " ".join("%.5f" % x for x in o)); print("u by taking away    :", " ".join("%.5f" % x for x in pred)); print("   goes against the two others:", a, "| the law kept to %.0e" % c)
    o, a, c = run(3.7182818, k=0.0); print("control, a flat space: u", ["%.5f" % x for x in o], "turns:", len(o) - 1)
    R = random.Random(5); n = 0; bins = {}
    # the even spread du dw/(u+w)^2 is the spread of the two ends of a line drawn at random; walk a long history from a random start and count
    N = 10 ** 6000; r, s = R.randrange(1, N), R.randrange(1, N); letters = []
    while r and s and len(letters) < 9000:
        if r > s: letters.append("r"); r -= s
        else: letters.append("s"); s -= r
    letters = letters[::-1]; x, y = 1, 1; hit = {}
    for L in letters:
        share = x / (x + y); b = min(int(share * 10), 9); h = hit.setdefault(b, [0, 0, 0.0]); h[0] += 1; h[1] += L == "r"; h[2] += share
        if L == "r": x += y
        else: y += x
    print("share of r, and how often r grows next, counted on one long history (%d letters):" % len(letters)); print("  ", "  ".join("%.2f:%.2f (%d)" % (h[2] / h[0], h[1] / h[0], h[0]) for _, h in sorted(hit.items())))
