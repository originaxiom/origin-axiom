#!/usr/bin/env python3
"""M58: PLAN.md, by machine. Exact. python3 rule.py"""
import itertools
from math import gcd
from collections import defaultdict, Counter
def mend(w):                                                # the least that is written behind w so that it reads the same both ways
    for i in range(len(w) + 1):
        if w[i:] == w[i:][::-1]: return w + w[:i][::-1]
def P(c):
    w = ""
    for x in c: w = mend(w + x)
    return w
kind = lambda w: "between" if len(w) % 2 == 0 else "on " + w[len(w) // 2]
rows = [c for n in range(1, 11) for c in itertools.product("ab", repeat=n)]
# 1. kinds and signs. The new record P(c)ab has counts (|a| + 1, |b| + 1), and is never even in both; a sign on the records is told by its two values
cl = defaultdict(set)
for c in rows: w = P(c); cl[kind(w)].add(((w.count("a") + 1) % 2, (w.count("b") + 1) % 2))
print("1. kind -> (a odd, b odd) of the record P(c)ab, on %d rows: %s" % (len(rows), {k: sorted(v) for k, v in cl.items()}))
move = defaultdict(set)
for c in rows:
    if len(c) < 10:
        for x in "ab": move[x, kind(P(c))].add(kind(P((x,) + c)))
print("   a choice put first takes the kinds:", {k: sorted(v) for k, v in sorted(move.items())})
ren = {k: {kind(P(c).translate(str.maketrans("ab", "ba"))) for c in rows if kind(P(c)) == k} for k in cl}; print("   renaming the letters:", ren)
# with n letters
for n in (2, 3, 4, 5): print("   %d letters: %d kinds" % (n, len({(len(w) % 2, w[len(w) // 2] if len(w) % 2 else "") for L in range(1, 6 if n < 4 else 5) for c in itertools.product("abcde"[:n], repeat=L) for w in (P(c),)})), end=";")
# 3. rings that remember, by the number of gaps
def canon(t): return min(t[i:] + t[:i] for i in range(len(t)))
print("\n3. rings with g gaps, each up to 3: remember / all:", {g: (sum(canon(t) != canon(t[::-1]) for t in R), len(R)) for g in range(1, 6) for R in [{canon(t) for t in itertools.product(range(4), repeat=g)}]})
least = {}
for L in range(1, 9):
    for w in itertools.product("ab", repeat=L):
        if canon(w) != canon(w[::-1]): least.setdefault((w.count("a"), w.count("b")), "".join(canon(w)))
print("   least rings that remember, by letters (a, b):", {k: v for k, v in sorted(least.items(), key=lambda q: sum(q[0]))[:6]})
# line 4: numbers
tick = [len(P(("ab" * 6)[:n])) for n in range(1, 11)]; print("4. letters written when taking turns:", tick, "; with the two last:", [x + 2 for x in tick])
H = Counter(len(P(c)) for c in {P(c): c for c in rows if len(P(c)) <= 10}.values()); print("   histories that write n letters (up to renaming: half):", dict(sorted(H.items())), "; 'just one, up to renaming' for a whole of n + 2 letters:", [n + 2 for n in sorted(H) if H[n] == 2])
# line 13: signs that a closed odd history keeps: choices as a row of runs with an odd number of exchanges; matrix of the choices
def tr(runs):
    M = ((1, 0), (0, 1)); mul = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    for r in runs: M = mul(M, ((r, 1), (1, 0)))
    return M[0][0] + M[1][1]
hist = {k: [t for t in itertools.product(range(1, 6), repeat=k) if min(t[i:] + t[:i] for i in range(k)) == t] for k in (1, 3, 5)}
for k, T in hist.items(): print("13. %d exchange(s): %d histories, with room for a sign %d; taking turns only: trace %d, %s" % (k, len(T), sum(tr(t) % 2 == 0 for t in T), tr((1,) * k), "room" if tr((1,) * k) % 2 == 0 else "no room"))
# 5. bridges: every number that a thing on the closed list has, and what a sentence with 'one family for each' or 'as many as the least ... needs' gives
B = [("the letters", 2, "each"), ("the last letters that differ", 2, "each"), ("the kinds of words that read the same both ways", 3, "each"), ("the kinds with a letter in the middle", 2, "each"), ("the kinds with none", 1, "each"), ("the ways of two things to be odd or even", 4, "each"), ("the letters of the least seed", 1, "as many"), ("the letters of the least seed that crosses itself", 4, "as many"), ("the gaps of the least ring that remembers", 3, "as many"), ("the letters of the least ring that remembers", 6, "as many"), ("the crossings of the least that crosses", 1, "as many"), ("the crossings of the least that remembers", 2, "as many"), ("the letters of the next seed, that does not remember", 5, "as many"), ("the gaps of the greatest ring that cannot remember whatever its gaps", 2, "as many")]
by = defaultdict(list)
for t, n, how in B: by[n].append(t)
print("5. bridges without a number, by the number of families they give:"); [print("   %d: %s" % (n, by[n])) for n in sorted(by)]
