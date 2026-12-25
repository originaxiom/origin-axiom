"""The golden comparison (the tick's own group < A, B, T | T A T^-1 = B A, T B T^-1 = A >) when comparing k times over is nothing, T^k = 1: how many things are there (cosets of <T>), and what is the comparison? Todd-Coxeter, main's own. No data."""
import sys
def tc(rels, sub, gens, limit=60000):
    """coset enumeration (HLT with coincidences); letters as in rels, capitals inverted; returns the table or None"""
    inv = {}; 
    for g in gens: inv[g], inv[g.swapcase()] = g.swapcase(), g
    letters = [x for g in gens for x in (g, g.swapcase())]; T = [{}]; par = [0]
    def find(c):
        while par[c] != c: par[c] = par[par[c]]; c = par[c]
        return c
    def merge(a, b):
        st = [(a, b)]
        while st:
            a, b = st.pop(); a, b = find(a), find(b)
            if a == b: continue
            a, b = min(a, b), max(a, b); par[b] = a
            for x, d in list(T[b].items()):
                d = find(d); T[b].pop(x)
                if T[d].get(inv[x]) is not None and find(T[d][inv[x]]) == a and T[d][inv[x]] == b: T[d][inv[x]] = a
                if x in T[a]: st.append((T[a][x], d))
                else: T[a][x] = d
                e = T[d].get(inv[x])
                if e is None: T[d][inv[x]] = a
                elif find(e) != a: st.append((e, a))
    def new(c, x): T.append({inv[x]: c}); par.append(len(par)); T[c][x] = len(T) - 1; return len(T) - 1
    def scan(c, w, fill):
        f = c; i = 0; b = c; j = len(w) - 1
        while True:
            f = find(f); b = find(b)
            while i <= j and w[i] in T[f]: f = find(T[f][w[i]]); i += 1
            if i > j:
                if f != b: merge(f, b)
                return
            while j >= i and inv[w[j]] in T[b]: b = find(T[b][inv[w[j]]]); j -= 1
            if j < i: merge(f, b); return
            if j == i: T[f][w[i]] = b; T[b][inv[w[i]]] = f; return
            if not fill: return
            new(f, w[i])
    for w in sub: scan(0, w, True)
    c = 0
    while c < len(T):
        if find(c) == c:
            for w in rels:
                if find(c) != c: break
                scan(c, w, True)
            if find(c) == c:
                for x in letters:
                    if x not in T[c]: new(c, x)
        c += 1
        if len(T) > limit: return None
    live = [i for i in range(len(T)) if find(i) == i]; ix = {v: k for k, v in enumerate(live)}
    return [{x: ix[find(T[v][x])] for x in letters} for v in live]
base = ['TAtab', 'TBta']                                                      # T A T^-1 (B A)^-1, T B T^-1 A^-1
for k in range(1, 9):
    t = tc(base + ['T' * k], ['T'], 'ABT'); g = tc(base + ['T' * k], [], 'ABT', 200000)
    if t is None: print('k = %d: no end up to %d cosets' % (k, 60000)); continue
    n = len(t); perm = [t[i]['T'] for i in range(n)]; cyc = []; seen = set()
    for i in range(n):
        if i in seen: continue
        c = 0; j = i
        while j not in seen: seen.add(j); j = perm[j]; c += 1
        cyc.append(c)
    print('k = %d: %d things, group of order %s; comparing with one of them turns the others in rings of %s' % (k, n, len(g) if g else 'not found', sorted(cyc)))
