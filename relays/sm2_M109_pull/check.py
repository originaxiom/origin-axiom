#!/usr/bin/env python3
"""M109, three small checks. Made-up rooms only, no measured number. python3 check.py"""
import math, random
from fractions import Fraction as Q
print("1. the pull of the kept forces alone, by the sizes of charges, colour a3, weak a2, label a1 (each 1 at the size of the history)")
Qu = {3: Q(8,3), 2: Q(0), 1: 2*Q(3,5)*Q(1,6)*Q(2,3)}; QQ = {3: Q(4,3), 2: Q(3,2), 1: -2*Q(3,5)*Q(1,36)}
print("   Q with u:", sum(Qu.values()), "  Q with Q, coloured:", sum(QQ.values()), "  a tie, exactly:", sum(Qu.values()) == sum(QQ.values()))
gauge = {3: Q(11), 2: Q(22,3), 1: Q(0)}; family = {i: -Q(4,3) for i in (1,2,3)}
lean = lambda b: sum((Qu[i]-QQ[i])*b[i] for i in b)
print("   how the tie leans as the distance grows, from the forces:", lean(gauge), " from each whole family:", lean(family))
print("\n2. a pair that hears a phase costs more than one that hears nothing, for every common V (rooms of 40 places drawn at random, lines between them)")
def lowest(n, edges, V, ph):                              # power iteration on c - H, H = -d d + V with phases on the lines
    c = 2*max(sum(1 for e in edges if i in e[:2]) for i in range(n)) + max(V) + 1; v = [complex(random.random()+.1, random.random()*.1) for _ in range(n)]
    for _ in range(1500):
        w = [(c - V[i])*v[i] for i in range(n)]
        for (i, j, k) in edges:
            u = complex(math.cos(ph*k), math.sin(ph*k)); w[i] += u*v[j] - v[i]; w[j] += u.conjugate()*v[i] - v[j]
        s = math.sqrt(sum(abs(x)**2 for x in w)); v = [x/s for x in w]
    return c - s
random.seed(9); worst = 9
for _ in range(12):
    n = 40; E = [(i, (i+1) % n, 0) for i in range(n)] + [(random.randrange(n), random.randrange(n), random.randrange(3)) for _ in range(40)]; E = [e for e in E if e[0] != e[1]]
    V = [random.uniform(-3, 3) for _ in range(n)]; worst = min(worst, lowest(n, E, V, 2*math.pi/3) - lowest(n, E, V, 0))
print("   least difference in 12 rooms:", round(worst, 4))
print("\n3. does the lead last at short distance once the heavy waves of matter are in? a ring of length one, four directions beside it, law stopped at L")
def loop(K, L, only=None):                                # pair of two halves with momenta P + K/2 and - P + K/2 along the ring; shift s puts the halves on their own waves
    tot = 0.0; s = K/2
    for n in range(-int(L/(2*math.pi))-2, int(L/(2*math.pi))+3):
        q = 2*math.pi*(n + 1/3) - s
        top = L*L - q*q
        if top <= 0: continue
        m = 400
        for i in range(m):
            p2 = top*(i+.5)/m; tot += p2*(p2 + q*q - K*K/4)/((p2 + (q+K/2)**2)*(p2 + (q-K/2)**2))*top/m
    return tot
for L in (10, 20, 40, 80, 160, 320): a, b = loop(0.0, L), loop(2*math.pi*2/3 - 2*math.pi, L); print(f"   L = {L:4d}: loop of the pair that hears nothing over the one that hears a third: {a/b:.4f}")
