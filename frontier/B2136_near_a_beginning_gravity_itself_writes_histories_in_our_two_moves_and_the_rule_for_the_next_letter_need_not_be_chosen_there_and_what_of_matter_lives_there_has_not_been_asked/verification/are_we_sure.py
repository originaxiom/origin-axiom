"""Main against main's own four 'sober' sentences on B2136.  No data.
A. 'nothing closes there': do our closed histories stand there as rhythms that come back?   Take a closed word, its number u, and walk gravity's turns.
B. each of gravity's turns: does it turn space over (determinant - 1)?  How many turns has a closed odd word before it comes back, and is that number odd?
C. 'the space has to be curved in the right way': a FLAT space with three force fields, one along each direction: does it turn, and by the same rule?
D. 'in empty space': light and dust put in (they weigh as V^(-4/3) and V^(-1)); a stiff scalar as the control that ends it."""
import numpy as np, itertools
from fractions import Fraction
from math import isqrt
# --- A, B: exact, on pairs of whole numbers with a root: u = (p + q sqrt D)/r is kept as its continued fraction
def cf_word(ks):                                                     # closed history: adds k1, exchange, adds k2, exchange ...
    return ks
def turns(ks, n):
    """gravity's walk on the triple e1+e2+e3=0 for u with periodic fraction ks; returns the list of (which direction goes against) and the running determinant"""
    K = (ks * 200)[:200]; h, k, h1, k1 = 1, 0, 0, 1
    for a in reversed(K): h, k, h1, k1 = a * h + h1, h, h, k            # convergent, whole numbers far out
    a, b = 1, 0
    for q in reversed(K): a, b = q * a + b, a
    r, s = a, b; e = [(1, 0), (0, 1), (-1, -1)]; val = lambda x: x[0] * r + x[1] * s; out = []; det = 1
    for _ in range(n):
        v = [-val(e[1]) * val(e[2]), -val(e[0]) * val(e[2]), -val(e[0]) * val(e[1])]; i = min(range(3), key=lambda j: v[j]); big = sorted(abs(val(x)) for x in e); out.append((i, Fraction(big[1], big[0]) if big[0] else None))
        j, l = [q for q in range(3) if q != i]; m = [None] * 3; m[j] = e[j]; m[l] = tuple(-x for x in e[l]); m[i] = tuple(x - y for x, y in zip(e[l], e[j])); e = m; det = -det
        d = e[0][0] * e[1][1] - e[0][1] * e[1][0]; assert d == det
    return out
def comes_back(ks):
    o = turns(ks, 60); us = [float(x[1]) for x in o]; who = [x[0] for x in o]
    for n in range(1, 30):
        if all(abs(us[i] - us[i + n]) < 1e-9 for i in range(12)):
            perm = {}; ok = all(perm.setdefault(who[i], who[i + n]) == who[i + n] for i in range(12)); return n, ok and tuple(perm.get(k) for k in range(3))
# --- C, D
from scipy.integrate import solve_ivp
def rhs(t, y, curv, flux, rad, dust):
    x, v = y[:3], y[3:]; e = np.exp(np.clip(2 * x, -600, 60)); a = curv * np.array([(e[1] - e[2]) ** 2 - e[0] ** 2, (e[2] - e[0]) ** 2 - e[1] ** 2, (e[0] - e[1]) ** 2 - e[2] ** 2]) / 2
    f = flux * e; a = a + np.array([-f[0] + f[1] + f[2], f[0] - f[1] + f[2], f[0] + f[1] - f[2]]); V = x.sum(); a = a + rad * np.exp(2 * V / 3) + dust * np.exp(V); return np.concatenate([v, a])
def constraint_v3(x, v, curv, flux, rad, dust, scal):
    e = np.exp(2 * x); V = x.sum(); w = curv * (np.sum(e ** 2) - 2 * (e[0] * e[1] + e[1] * e[2] + e[2] * e[0])) / 4 + flux * e.sum() + 3 * rad * np.exp(2 * V / 3) + 2 * dust * np.exp(V) + scal; return (w - v[0] * v[1]) / (v[0] + v[1])
def run(u, curv=0., flux=0., rad=0., dust=0., scal=0., n=6):
    p = np.array([-u, 1 + u, u * (1 + u)]) / (1 + u + u * u); x = np.array([-4.5, -7., -9.]); v = -p.copy(); v[2] = constraint_v3(x, v, curv, flux, rad, dust, scal); y = np.concatenate([x, v]); out = []; signs = []
    for _ in range(400):
        rate = y[3:]; mx = np.abs(rate).max(); s = solve_ivp(rhs, (0, min([max(-y[i] / rate[i], 0) * .3 for i in range(3) if rate[i] > 0] + [12 / mx]) + .2 / mx), y, args=(curv, flux, rad, dust), method="DOP853", rtol=1e-11, atol=1e-13); y = s.y[:, -1]
        if np.abs(rhs(0, y, curv, flux, rad, dust)[3:]).max() < 1e-10 * np.abs(y[3:]).max() ** 2:
            q = np.sort(y[3:] / y[3:].sum()); uu = q[2] / q[1]
            if q[0] > 1e-9 and scal: out.append("all three the same way: ended"); break
            if not out or abs(uu - out[-1]) > 1e-4: out.append(uu)
        if len(out) > n: break
    return out
step = lambda u: u - 1 if u >= 2 else 1 / (u - 1)
def show(name, o):
    pr = [o[0]]
    for q in o[1:]: pr.append(step(pr[-1]) if not isinstance(q, str) and not isinstance(pr[-1], str) else q)
    print("  ", name, "|", " ".join(q if isinstance(q, str) else "%.4f" % q for q in o), "| keeps to our rule:", all(isinstance(a, str) or abs(a - b) < 2e-3 for a, b in zip(o, pr)), "| turns", sum(not isinstance(q, str) for q in o) - 1)

if __name__ == "__main__":
    print("A, B. closed histories as rhythms: the adds between exchanges | turns until the rates come back | odd number of turns = space turned over | what the three directions have done")
    for ks in ([1], [2], [3], [1, 1, 1], [2, 1, 1], [1, 1, 2, 2, 1][:3], [2, 2, 1, 1, 1], [1, 2]):
        n, perm = comes_back(ks); print("  ", ks, "exchanges", len(ks), "(odd)" if len(ks) % 2 else "(even)", "| turns", n, "| turned over:", bool(n % 2), "| directions go", perm)
    print("C. what makes it turn"); show("curved, empty                       ", run(3.7182818, curv=1.)); show("FLAT, three force fields            ", run(3.7182818, flux=1.)); show("flat, empty (control)               ", run(3.7182818))
    print("D. what stops it"); show("curved, with light                  ", run(3.7182818, curv=1., rad=1.)); show("curved, with dust                   ", run(3.7182818, curv=1., dust=1.)); show("curved, a scalar, 0.05 (control)    ", run(3.7182818, curv=1., scal=.05))
