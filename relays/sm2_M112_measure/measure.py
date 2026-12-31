#!/usr/bin/env python3
"""M112: matter's loop with a number k before what joins the nought-form to the steps. Flat room of three lengths, one phase: by adding levels with a soft end, less the endless room; against (1 + k^4)/2 times the plain one. python3 measure.py"""
import math
# windings: a level c|q| beside four directions gives - A c^4 sum over ways round w of cos(phase)/|w|^7; here made again from the levels by a heat sum
def theta(s, L, ph):                                       # sum over q = 2 pi (n + ph)/L of exp(- s q q), less its endless part, times sqrt(4 pi s)/L
    return sum(math.exp(-s*(2*math.pi*(n+ph)/L)**2) for n in range(-60, 61))*math.sqrt(4*math.pi*s)/L - 1
def cost(c, Ls, phs):                                      # integral ds s^-3 (sum e^{-s c c q q} less its endless part), four directions beside
    tot = 0.0; N = 600
    for i in range(N):
        x = -5 + 10*(i+.5)/N; s = math.exp(x); f = 1.0
        for L, p in zip(Ls, phs): f *= 1 + theta(s*c*c, L, p)
        tot += s**-3*(f-1)*(4*math.pi*s*c*c)**-1.5*s*10/N
    return tot
Ls = (1.0, 1.3, 1.7)
for phs in ((0, 0, 0), (.5, 0, 0), (1/3, 1/3, 0)):
    a = cost(1.0, Ls, phs)
    for k in (0.8, 1.2): print(f"phases {[round(p,2) for p in phs]}  k = {k}: gradients and curls together over the plain {(cost(k, Ls, phs)+a)/2/a:.4f}   (1 + k^4)/2 = {(1+k**4)/2:.4f}")
