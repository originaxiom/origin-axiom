#!/usr/bin/env python3
"""W-G1, post hoc (after wg1_home.py's run; committed before it runs). Three points the card did not ask for.
1. Any scalars. wg1_home.py twisted by characters of G sending both generators to one value. Here each generator gets its own arbitrary scalar:
   T L2(F*)(A) c_A = rest(A) T and the same for B. The determinants leave 10 values for each, so 100 pairs for each five. Expected: none. The same with
   L2(F) in place of L2(F*). Expected: none.
2. One element at a time. Is the meridian alone, up to a scalar, conjugate into Spin(10)? Its sixteen eigenvalues would have to be v, v e_i e_j,
   v e_i e_j e_k e_l for five numbers e. Every eigenvalue is tried as v and every five of the rest as the last kind. No expectation; and how many
   of the group's elements fail this alone.
3. Control: random elements of Spin(10) x U(1)'s torus with 8th-root entries pass test 2.
    python3 relays/chat1_2026-12-23_wg1/wg1_posthoc.py
"""
import itertools
import json
import pathlib
import sys
from collections import Counter

import numpy as np

sys.dont_write_bytecode = True
import wg1_home as H

d = json.loads(pathlib.Path(__file__).with_name("wg1_input.json").read_text())
gens = [tuple(zip(*d[k])) for k in "AB"]
w = d["wave"]
gens = [(g[0], tuple((k - g[1][w]) % 8 for k in g[1])) for g in gens]
fives = [o for o in H.orbits(gens) if len(o) == 5]
for star in (True, False):
    hits, tried = [], 0
    for i, F in enumerate(fives):
        R = [x for x in range(16) if x != w and x not in F]
        E = [H.mat(H.part(g, F)) for g in gens]
        L = [H.ext2(np.conj(e) if star else e) for e in E]
        r = [H.mat(H.part(g, R)) for g in gens]
        cs = []
        for a, b in zip(L, r):
            q = np.angle(np.linalg.det(b) / np.linalg.det(a)) / 10
            cs.append([np.exp(1j * (q + 2 * np.pi * k / 10)) for k in range(10)])
        for ca, cb in itertools.product(*cs):
            tried += 1
            K = np.vstack([np.kron(np.eye(10), (c * a).T) - np.kron(b, np.eye(10)) for c, a, b in zip((ca, cb), L, r)])
            if np.linalg.svd(K, compute_uv=False)[-1] < 1e-9:
                hits.append(i)
    print("1. any scalars, L2(F%s): %d trials, intertwiners found %d" % ("*" if star else "", tried, len(hits)))


def spectrum(g):
    """exponents modulo 80 (eighth roots, and roots of order 2 or 5 of them)"""
    seen, out = set(), []
    for i in range(16):
        if i in seen:
            continue
        j, m, n = i, 0, 0
        while j not in seen:
            seen.add(j)
            m += g[1][j]
            j, n = g[0][j], n + 1
        out += [(10 * m // n + 80 * k // n) % 80 if (10 * m) % n == 0 else None for k in range(n)]
    return out


def spin(M):
    """is the multiset of 16 exponents (modulo 80) that of a scalar times an element of Spin(10)?"""
    full = Counter(M)
    for v in full:
        left = Counter(M)
        left[v] -= 1
        vals = sorted(x for x in left if left[x])
        for five in itertools.combinations_with_replacement(vals, 5):
            c = Counter(five)
            if any(c[x] > left[x] for x in c):
                continue
            q = [x - v for x in five]                                        # q_k = D - e_k with 4 D = sum q, D modulo 80
            if sum(q) % 4:
                continue
            for t in range(4):
                D = (sum(q) // 4 + 20 * t) % 80
                e = [D - x for x in q]
                if Counter([v % 80] + [(v + a + b) % 80 for a, b in itertools.combinations(e, 2)] + [x % 80 for x in five]) == full:
                    return True
    return False


rng = np.random.default_rng(3)
good = 0
for _ in range(200):
    e, v = 10 * rng.integers(0, 8, 5), 10 * int(rng.integers(0, 8))
    good += spin([v % 80] + [int(v + a + b) % 80 for a, b in itertools.combinations(e, 2)] + [int(v + sum(e) - x) % 80 for x in e])
print("3. control: %d of 200 torus elements of Spin(10) x U(1) pass" % good)
sA = spectrum(gens[0])
print("2. the meridian alone is, up to a scalar, an element of Spin(10) for some choice of basis:", spin(sA))
G, _, _ = H.group(gens)
cls = Counter(tuple(sorted(spectrum(g))) for g in G)
res = {s: spin(list(s)) for s in cls}
bad = sum(n for s, n in cls.items() if not res[s])
perm = tuple(range(16))
diag = [tuple(sorted(spectrum(g))) for g in G if g[0] == perm]
print("   of the %d elements %d fail alone (%d of %d spectra); among the %d diagonal ones %d fail" % (
    len(G), bad, sum(not v for v in res.values()), len(res), len(diag), sum(not res[s] for s in diag)))
