#!/usr/bin/env python3
"""M75, question 3: the turn T on those first ways of the punctured surface (space-time for coefficients) that are nothing on the loop round the puncture. By hand: two of them, T has determinant - 1 there, so its two numbers are lam and - 1/lam.
Taken from the determinant of the relator's derivative with x for each step along the history (Alexander's polynomial with coefficients), which must be x^k (x + 1)^2 (x x - tau x - 1), tau = lam - 1/lam (the loop itself is turned over: - 1 twice). python3 lam.py"""
import sys; from ways import *
def f(G, gens, E, e, x):                                    # det of the derivative with one generator left out, over det(x^t rho - 1) of that one
    d = 4; one = [[mp.mpf(i == j) for j in range(d)] for i in range(d)]; h = gens[1] if e[gens[0]] else gens[0]; g0 = gens[0] if h == gens[1] else gens[1]
    m = {g: mp.matrix(E[g]) * x ** e[g] for g in gens}; P = mp.eye(4); D = mp.zeros(4)
    for c in G.relators()[0]:
        g = c.lower()
        if c == g: D += P if g == h else 0 * P; P = P * m[g]
        else: P = P * m[g] ** -1; D -= P if g == h else 0 * P
    return mp.det(D) / mp.det(m[g0] - mp.eye(4))
def one(name):
    N = snappy.ManifoldHP(name); G = N.fundamental_group(); gens = G.generators()
    if len(gens) != 2 or len(G.relators()) != 1: return name, None
    n = [sum((c == g) - (c == g.upper()) for c in G.relators()[0]) for g in gens]; import math; q = math.gcd(*n); e = dict(zip(gens, (n[1] // q, -n[0] // q))); E = {g: [[mp.mpf(str(x).replace(" ", "")) for x in r] for r in G.O31(g)] for g in gens}
    R = lambda x: f(G, gens, E, e, mp.mpf(x)) / (mp.mpf(x) + 1) ** 2; x = mp.mpf("1.7"); k = mp.log(abs(R(x) / R(-1 / x)), x) / 2 - 1; ki = int(mp.nint(k)); S = lambda x: R(x) / mp.mpf(x) ** ki; y = mp.mpf("2.3"); r = S(x) / S(y); tau = (x * x - 1 - r * (y * y - 1)) / (x - r * y); z = mp.mpf("0.6"); err = abs(S(z) / S(y) - (z * z - tau * z - 1) / (y * y - tau * y - 1))
    return name, float(N.volume()), float(tau), float(abs(k - ki) + err)
if __name__ == "__main__":
    names = sorted({"b-" + s + min(w[i:] + w[:i] for i in range(n)) for n in range(1, 8) for w in map("".join, itertools.product("RL", repeat=n)) for s in "+-"})
    with Pool(4) as p: res = p.map(one, names)
    ok = [r for r in res if r[1]]; print(len(ok), "of", len(names), "names; the form holds to", "%.0e" % max(r[3] for r in ok)); ok.sort(key=lambda r: abs(r[2])); print("smallest |tau| (nought would be lam = 1):", [(r[0], round(r[1], 3), round(r[2], 4)) for r in ok[:8]]); print("some others:", [(r[0], round(r[2], 4)) for r in ok[len(ok) // 2::12]])
