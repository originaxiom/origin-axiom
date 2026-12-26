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
# 3. closed histories that are a line beside a surface: three ticks (m = 2) and more adds at one place
def rot(a): c, s = np.cos(a), np.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.]])
def boost(d): c, s = np.cosh(d), np.sinh(d); return np.array([[c, 0, s], [0, 1, 0], [s, 0, c]])
def sh(a, b): return np.array([[1, 0, a], [0, 1, b], [0, 0, 1.]])
mul = lambda p, q: (p[0] @ q[0], p[1] * q[1], p[2] + p[1] * q[2])
def build(m, d=1.9, off=.4, a=1.):
    mv = sh(d, 0) if m == 2 else boost(d); T = (rot(np.pi), -1, 0.); x = (mv @ rot(2 * np.pi / m) @ np.linalg.inv(mv), 1, a / m); v = mul(T, x)
    if m == 2: M = sh(0, off) @ np.diag([1., -1, 1]) @ sh(0, -off)
    else: G = np.diag([1., 1, -1]); w, u = np.linalg.eig(v[0]); k = int(np.argmin(abs(w - 1))); n = np.real(u[:, k]); n /= np.sqrt(n @ G @ n); M = np.eye(3) - 2 * np.outer(n, n @ G)
    return {"a": x, "b": (v[0] @ M, -1, a / 2 - a / m)}
def hear(w, g):                                             # what lengths can hear: trace and sense of the surface's part, the shift along the line
    p = g[w[0]]
    for c in w[1:]: p = mul(p, g[c])
    s = p[0]; surf = (float(np.trace(s)), round(float(np.linalg.det(s)), 3))
    if p[1] == 1: line = ("shift", round(abs(p[2]), 6))
    else: line = ("turned over",)
    ax = None
    if abs(s[2, 2] - 1) < 1e-9 and abs(s[2, 0]) < 1e-9:     # flat: length of the shift along the kept direction
        A = s[:2, :2]; b = s[:2, 2]; e, u = np.linalg.eigh((A + A.T) / 2); keep = u[:, abs(e - 1) < 1e-9]; ax = round(float(np.linalg.norm(keep.T @ b)), 6) if keep.size else 0.0
    return surf, line, ax
def alike(w, g):                                            # the two sets of numbers, compared by size (traces grow large) and not by decimals
    (s1, l1, a1), (s2, l2, a2) = hear(w, g), hear(w[::-1], g); near = lambda x, y: x == y if isinstance(x, str) or x is None else abs(x - y) <= 1e-6 * max(1, abs(x), abs(y))
    return all(near(x, y) for x, y in zip(s1 + l1, s2 + l2)) and near(a1, a2)
mem = [w for x in seen for w in seen[x] if canon(w) != canon(w[::-1]) and len(w) <= 12]; print("3. seeds that remember, up to 12 letters: %d" % len(mem))
for m in range(2, 8): g = build(m); told = [w for w in sorted(mem, key=len) if not alike(w, g)]; print("   m = %d: told from their reverse by length, shift or turning over: %d %s" % (m, len(told), told[:4]))
# by hand, and checked: with the letters a in gaps g1 .. gk between the b's (k even), the shift along the line is g1 - g2 + g3 - ... , the same but for a sign when read backwards
def alt(w): w = w[w.index("b") + 1:] + w[:w.index("b") + 1]; g = [len(x) for x in w[:-1].split("b")]; return abs(sum((-1) ** i * x for i, x in enumerate(g))) if len(g) % 2 == 0 else None
print("   the alternating sum of the gaps is the same backwards for all of them:", all(alt(w) == alt(w[::-1]) for w in mem))
