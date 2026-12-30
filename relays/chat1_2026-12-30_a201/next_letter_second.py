#!/usr/bin/env python3
"""(1) The chance of the next letter by gravity's even spread, given the whole past w: exact. Expected w/(1+w), the share.
(2) Any smooth spread of the ratio r/s: after n letters done, how far is the chance of the next from the share of the two records? Records: the two
    denominators of the interval of ratios that is left (they grow by p -> p + q or q -> p + q).
(3) How many letters fit into a finite time: free flight between walls, ln a_i = p_i ln t + const, walls at ln a_i = 0. Per factor in |ln t|."""
import sympy as sp, random, math
u, w = sp.symbols('u w', positive=True); d = 1/(u + w)**2
print("(1) add:", sp.simplify(sp.integrate(d, (u, 1, sp.oo))/sp.integrate(d, (u, 0, sp.oo))), "| exchange first:", sp.simplify(sp.integrate(d, (u, 0, 1))/sp.integrate(d, (u, 0, sp.oo))))
random.seed(3)
spreads = {"even in r/(r+s)": lambda x: x/(1+x) if x < math.inf else 1.0, "bell in ln(r/s)": lambda x: 0.5*(1+math.erf(math.log(x)/1.3)) if 0 < x < math.inf else float(x > 0),
           "lopsided": lambda x: 1 - math.exp(-x**1.0) if x < math.inf else 1.0}
print("(2) largest and mean distance from the share, 4000 starts:")
for name, F in spreads.items():
    row = []
    for n in (2, 4, 6, 8, 10):
        dist = []
        for _ in range(4000):
            a, b, c, e = 0, 1, 1, 0                                        # ratios between a/b and c/e
            val = lambda x, y: F(x/y) if y else F(math.inf)
            for _k in range(n):
                m, k = a + c, b + e; lo = val(m, k) - val(a, b); hi = val(c, e) - val(m, k)
                if random.random() < lo/(lo + hi): c, e = m, k
                else: a, b = m, k
            m, k = a + c, b + e; lo = val(m, k) - val(a, b); hi = val(c, e) - val(m, k)
            if lo + hi > 1e-9: dist.append(abs(lo/(lo + hi) - e/(b + e)))   # interval lengths 1/(b k) and 1/(e k): the lower one has the share e/(b+e)
        row.append(f"{max(dist):.3f}/{sum(dist)/len(dist):.4f}")
    print(f"    {name:18s} after 2, 4, 6, 8, 10 letters:", row)
def flight(steps, seed):
    R = random.Random(seed); x = R.random(); q = 1/x if x else 2; r, s = q, 1.0
    N = r*r + r*s + s*s; p = [r*(r+s)/N, s*(r+s)/N, -r*s/N]; b = [-R.random()-.2, -R.random()-.2, -R.random()-.2]; T = -sum(b); logs = []   # T = |ln t|
    b = [q for q in b]; tot = 0.0
    for k in range(steps):
        i = min(range(3), key=lambda j: p[j]); dt = b[i]/p[i]                # toward the beginning ln a = b - p dT; the one with p < 0 climbs to 0
        b = [b[j] - p[j]*dt for j in range(3)]; b[i] = 0.0; T += dt; g = 1 + 2*p[i]; np_ = [(p[j] + 2*p[i])/g for j in range(3)]; np_[i] = -p[i]/g; p = np_
        # after the bounce volume runs slower in the old time, ln t is again the sum of the logs
        T = -sum(b); b = [q/T for q in b]; tot += math.log(T); T = 1.0; logs.append(tot)
    return logs
print("(3) letters (bounces) and turns of the exchange that fit, as |ln t| grows from 1 to L:")
res = {}
for seed in range(3000):
    lg = flight(60, seed); base = lg[19]
    for L in (46, 92, 138): res.setdefault(L, []).append(sum(1 for v in lg[19:] if v - base < math.log(L)))
for L, v in res.items(): v.sort(); print(f"    time longer by 10^{round(L/math.log(10))}: median {v[len(v)//2]} bounces, one in ten less than {v[len(v)//10]}, one in ten more than {v[9*len(v)//10]}")
