#!/usr/bin/env python3
"""After shared.py, whose S1 failed: its group has order 8, but the two ties reach opposite things among the 8. Corrected statement,
written before this run: the structure obeying two ties at once has as many things as <a, w1^-1 w2> has cosets in the group
<a, b | both ties>.  Expected: first tie with the rule done: 4 (T_4, the sign gone).  First tie with the rule undone: 8 (T_4 with
its sign).  The rule done and undone together: 4 or fewer or 8, no expectation.  Coset enumeration, standard library."""
def index(rels, sub, limit=60000):
    T = [{}]; par = [0]
    def f(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    def join(i, j):
        s = [(i, j)]
        while s:
            i, j = s.pop(); i, j = f(i), f(j)
            if i == j: continue
            i, j = min(i, j), max(i, j); par[j] = i
            for c, k in list(T[j].items()):
                k = f(k)
                if c in T[i]: s.append((T[i][c], k))
                else: T[i][c] = k
                C = c.swapcase()
                if C in T[k]: s.append((T[k][C], i))
                else: T[k][C] = i
    def st(i, c):
        i = f(i)
        if c not in T[i]:
            T.append({c.swapcase(): i}); par.append(len(T) - 1); T[i][c] = len(T) - 1
        return f(T[i][c])
    def trace(i, r):
        j = i
        for c in r: j = st(j, c)
        join(i, j)
    for r in sub: trace(0, r)
    i = 0
    while i < len(T):
        if len(T) > limit: return None
        if f(i) == i:
            for r in rels: trace(i, r)
            if f(i) == i:
                for c in "abAB": st(i, c)
        i += 1
    return sum(f(i) == i for i in range(len(T)))
inv = lambda w: w[::-1].swapcase()
rel = lambda w: w + "a" + inv(w) + "B"
def things(*ws): return index([rel(w) for w in ws], ["a"] + [inv(ws[0]) + w for w in ws[1:]])
def show(n): return "does not close below the limit" if n is None else str(n)
print("control, R_3's and T_4's own equations: aa > b = b with the first tie:", index([rel("ab"), "aabAAB"], ["a", "bb"]),
      "| aaa > b = b with it, sign kept:", index([rel("ab"), "aaabAAAB"], ["a"]))
print("first tie alone:", show(things("ab")), "| the rule alone:", show(things("aaB")))
print("first tie with the rule done:", show(things("ab", "aaB")))
print("first tie with the rule undone:", show(things("ab", "AAb")))
print("the rule done with the rule undone:", show(things("aaB", "AAb")))
print("the rule with the rule twice:", show(things("aaB", "aBAb")), "| first tie with the rule twice:", show(things("ab", "aBAb")))
