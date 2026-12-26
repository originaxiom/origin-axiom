#!/usr/bin/env python3
"""P-949, PLAN.md. numpy. python3 seeds.py"""
import itertools, numpy as np
from collections import defaultdict
SW = str.maketrans("ab", "ba"); canon = lambda w: min(w[i:] + w[:i] for i in range(len(w)))
def cls(w): return min(canon(v) for v in (w, w[::-1], w.translate(SW), w[::-1].translate(SW)))
prim = lambda w: all(w != w[:d] * (len(w) // d) for d in range(1, len(w)) if len(w) % d == 0)
# crossings: the ring drawn on the torus with one hole; ends of a lift are two-sided rows of letters. Order of the four ways out at a place, round the hole's surface: a, b, A, B
ORD = {c: i for i, c in enumerate("abAB")}; INV = {"a": "A", "b": "B", "A": "a", "B": "b"}
def crossings(w):
    n = len(w); fw = lambda i: (w[(i + k) % n] for k in itertools.count()); bw = lambda i: (INV[w[(i - 1 - k) % n]] for k in itertools.count())
    def cyc(x, y, z): return ((ORD[y] - ORD[x]) % 4 < (ORD[z] - ORD[x]) % 4)       # x, y, z in the order round
    tot = 0
    # pairs of places i < j, taken where the two tracks part behind; follow them until they part before
    for i in range(n):
        for j in range(n):
            if i == j: continue
            # same way
            if w[i - 1] != w[j - 1]:
                k = 0
                while w[(i + k) % n] == w[(j + k) % n] and k <= 2 * n: k += 1
                if k > 2 * n: continue
                p, q = INV[w[i - 1]], INV[w[j - 1]]; r, s = w[(i + k) % n], w[(j + k) % n]
                if k == 0:                                  # four ways out at one place: do i's two part j's two?
                    if len({p, q, r, s}) == 4: tot += cyc(p, q, r) != cyc(p, s, r)
                else:
                    f = w[i % n]; l = INV[w[(i + k - 1) % n]]; tot += cyc(f, p, q) == cyc(l, r, s)
            # opposite way: i's row against j's read backwards; for words in a and b alone they share no stretch, so one place only
    same = tot
    opp = 0
    for i in range(n):
        for j in range(i + 1, n):
            p, r, q, s = INV[w[i - 1]], w[i], INV[w[j - 1]], w[j]
            if len({p, q, r, s}) == 4: opp += 0             # counted above (k = 0)
    return same // 2
print("0. against main's four:", {w: crossings(w) for w in ("a", "ab", "aab", "abaab", "aabb", "aaabb", "aababb")})
R = {canon("".join(t)) for L in range(1, 11) for t in itertools.product("ab", repeat=L) if prim("".join(t))}; print("   rings of up to ten letters, not gone round more than once: %d; with no crossing: %d (main has 226 and 33)" % (len(R), sum(crossings(w) == 0 for w in R)))
seen = defaultdict(list); done = set()
for L in range(4, 15):
    for t in itertools.product("ab", repeat=L):
        w = "".join(t)
        if w[0] != "a" or w[-1] != "b" or w in done: continue
        c = canon(w)
        if c != w or "aa" not in w + w[0] or "bb" not in w + w[0] or not prim(w): continue
        k = cls(w)
        if k in done: continue
        done.add(k); seen[crossings(k)].append(k)
print("1. seeds (not gone round more than once) by crossings, up to renaming and reading backwards; how many remember; the longest:")
for x in range(1, 9): S = seen[x]; print("   %d: %d seeds, %d remember, longest %d letters; %s" % (x, len(S), sum(canon(w) != canon(w[::-1]) for w in S), max(map(len, S)), S[:6]))
# 2. going on
def tick(w): return "".join("ab" if c == "a" else "a" for c in w)
for s in ("aababb", "aabbab", "aaabbb", "aabb"):
    w = s; out = []
    for n in range(13):
        if n in (0, 4, 8, 12): out.append((len(w), round(len(w) / ((1 + 5 ** .5) / 2) ** n, 4), canon(w) != canon(w[::-1]) if len(w) < 600 else "-"))
        w = tick(w)
    print("2. %s: (letters, letters over the golden number to the n, remembers) after 0, 4, 8, 12 ticks: %s; crossings after 0, 2, 4: %s" % (s, out, [crossings(x) for x in (s, tick(tick(s)), tick(tick(tick(tick(s)))))]))
# 3. closed histories that are a line beside a surface: three ticks (m = 2) and more adds at one place, at 60 digits
import mpmath as mp; mp.mp.dps = 60
def build(m, d=mp.mpf("1.9"), off=mp.mpf("0.4")):           # a: an m-th turn about a point at distance d, 1/m along the line. b: (half-turn, line turned over) then a, then a mirror and half the line back
    c, s = mp.cosh(d), mp.sinh(d); t = 2 * mp.pi / m; R = mp.matrix([[mp.cos(t), -mp.sin(t), 0], [mp.sin(t), mp.cos(t), 0], [0, 0, 1]]); B = mp.matrix([[1, 0, d], [0, 1, 0], [0, 0, 1]]) if m == 2 else mp.matrix([[c, 0, s], [0, 1, 0], [s, 0, c]])
    X = B * R * B ** -1; v = mp.diag([-1, -1, 1]) * X
    if m == 2: M = mp.matrix([[1, 0, 0], [0, -1, 2 * off], [0, 0, 1]])
    else:
        G = mp.diag([1, 1, -1]); A = v - mp.eye(3); p, q = [A[0, k] for k in range(3)], [A[1, k] for k in range(3)]; n = mp.matrix([p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0]]); n = n / mp.sqrt((n.T * G * n)[0]); M = mp.eye(3) - 2 * n * (n.T * G)
    return {"a": (X, 1, mp.mpf(1) / m), "b": (v * M, -1, mp.mpf(1) / 2 - mp.mpf(1) / m)}
def hear(w, g, flat):                                       # trace of the surface's part; the shift along the line if the line is not turned over; flat: the shift along the kept direction. The sense of the surface is (-1)^(number of b)
    P, e, s = mp.eye(3), 1, mp.mpf(0)
    for c in w: q = g[c]; s += e * q[2]; e *= q[1]; P = P * q[0]
    out = [P[0, 0] + P[1, 1] + P[2, 2], abs(s) if e == 1 else mp.mpf(-1)]
    if flat: out += [abs(P[k, 2]) if abs(P[k, k] - 1) < mp.mpf(10) ** -40 else mp.mpf(-1) for k in (0, 1)]
    return out
mem = [w for x in seen for w in seen[x] if canon(w) != canon(w[::-1]) and len(w) <= 12]; print("3. seeds that remember, up to 12 letters: %d" % len(mem))
for m in range(2, 8):
    g = build(m); worst = mp.mpf(0)
    for w in mem: worst = max(worst, max(abs(x - y) / max(1, abs(x)) for x, y in zip(hear(w, g, m == 2), hear(w[::-1], g, m == 2))))
    print("   m = %d: greatest relative difference between a ring and its reverse, over trace and shift: below 1e-40: %s" % (m, worst < mp.mpf(10) ** -40))
# by hand, and checked: with the letters a in gaps g1 .. gk between the b's (k even), the shift along the line is g1 - g2 + g3 - ... , the same but for a sign when read backwards
def alt(w): w = w[w.index("b") + 1:] + w[:w.index("b") + 1]; g = [len(x) for x in w[:-1].split("b")]; return abs(sum((-1) ** i * x for i, x in enumerate(g))) if len(g) % 2 == 0 else None
print("   the alternating sum of the gaps is the same backwards for all of them:", all(alt(w) == alt(w[::-1]) for w in mem))
