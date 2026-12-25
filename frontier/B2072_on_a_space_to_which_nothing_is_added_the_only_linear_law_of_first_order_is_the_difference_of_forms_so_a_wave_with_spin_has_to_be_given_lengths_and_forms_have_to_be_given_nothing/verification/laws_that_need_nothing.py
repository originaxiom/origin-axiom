"""Which linear laws of first order can be written on a space to which nothing is added: no lengths, no straight lines, no sense?
D phi = sigma^l d_l phi for a field of tensors E (an irreducible representation of gl(n), any weight of density). D is left as it is by every
change of names exactly if sigma is equivariant and, from the changes of second order, sigma^l E^j_k + sigma^j E^l_k = 0 for all l, j, k.
So the most general such law is the quotient of V* (x) E by the span K of e^l (x) E^j_k v + e^j (x) E^l_k v, and there is one if K is not everything.
Exact linear algebra modulo a large prime, every irreducible of gl(2), gl(3), gl(4) in the range named. No data."""
import itertools, sys
P = 2147483629
def rank(rows, ncol):
    rows = [dict((k, x % P) for k, x in r.items() if x % P) for r in rows]; piv = {}
    for r in rows:
        while r:
            k = min(r)
            if k in piv:
                f = r[k]; p = piv[k]
                for q, x in p.items():
                    y = (r.get(q, 0) - f*x) % P
                    if y: r[q] = y
                    else: r.pop(q, None)
            else:
                inv = pow(r[k], P - 2, P); piv[k] = {q: x*inv % P for q, x in r.items()}; break
        if len(piv) == ncol: break
    return len(piv)
def tensor_irrep(n, lam):
    """the irreducible of highest weight lam (a partition) inside V^(x)|lam|, by lowering the highest weight vector: a basis and the matrices of E_ij (v_j -> v_i)"""
    cols = [sum(1 for x in lam if x > c) for c in range(lam[0])] if lam and lam[0] else []
    import math
    def wedge(p): return {perm: sgn for perm, sgn in ((q, (-1)**sum(1 for i in range(p) for j in range(i + 1, p) if q[i] > q[j])) for q in itertools.permutations(range(p)))}
    hw = {(): 1}
    for p in cols: hw = {a + b: x*y for a, x in hw.items() for b, y in wedge(p).items()}
    def E(i, j, v):
        out = {}
        for t, x in v.items():
            for k, s in enumerate(t):
                if s == j: u = t[:k] + (i,) + t[k + 1:]; out[u] = (out.get(u, 0) + x) % P
        return {k: x for k, x in out.items() if x}
    piv, basis = {}, []                                                             # piv: pivot -> (vector, its coordinates in the basis)
    def reduce(v):
        v = dict(v); c = {}
        while v:
            k = min(v)
            if k not in piv: return v, c
            f = v[k]; w, cw = piv[k]
            for q, x in w.items():
                y = (v.get(q, 0) - f*x) % P
                if y: v[q] = y
                else: v.pop(q, None)
            for q, x in cw.items(): c[q] = (c.get(q, 0) + f*x) % P
        return v, c
    def add(v):
        r, c = reduce(v)
        if not r: return False
        m = len(basis); basis.append(v); k = min(r); inv = pow(r[k], P - 2, P); cw = {q: -x*inv % P for q, x in c.items()}; cw[m] = inv; piv[k] = ({q: x*inv % P for q, x in r.items()}, cw); return True
    add(hw); i = 0
    while i < len(basis):
        for r in range(n - 1): add(E(r + 1, r, basis[i]))
        i += 1
    M = {}
    for a in range(n):
        for b in range(n):
            M[a, b] = []
            for v in basis:
                r, c = reduce(E(a, b, v)); assert not r; M[a, b].append({k: x for k, x in c.items() if x})
    return len(basis), M
def law(n, lam, w):
    """dimension of (V* (x) E) / K for E = (irreducible lam) (x) det^w. The change of names acts by E^j_k = E_kj on vectors (diagonal weight +1 on a vector, -1 on a covector)."""
    d, M = tensor_irrep(n, lam); idx = lambda l, v: l*d + v; rows = []
    def act(j, k, v):                                                              # E^j_k: takes v_j to v_k; its weight is e_k - e_j; plus w on the diagonal
        c = dict(M[k, j][v])
        if j == k: c[v] = (c.get(v, 0) + w) % P
        return c
    for k in range(n):
        for l in range(n):
            for j in range(l, n):
                for v in range(d):
                    r = {}
                    for q, x in act(j, k, v).items(): r[idx(l, q)] = (r.get(idx(l, q), 0) + x) % P
                    for q, x in act(l, k, v).items(): r[idx(j, q)] = (r.get(idx(j, q), 0) + x) % P
                    if r: rows.append(r)
    return d, n*d - rank(rows, n*d)
from math import comb
if __name__ == '__main__':
    for n, top, ws in ((2, 6, range(-7, 4)), (3, 4, range(-5, 3)), (4, 2, range(-3, 2))):
        tried, got = 0, []
        for lam in itertools.product(range(top + 1), repeat=n - 1):
            if any(lam[i] < lam[i + 1] for i in range(len(lam) - 1)): continue
            for w in ws:
                d, q = law(n, tuple(lam) + (0,), w); tried += 1
                if q: got.append((tuple(x + w for x in lam) + (w,), d, q))
        forms = [(tuple([0]*(n - p) + [-1]*p), comb(n, p), comb(n, p + 1)) for p in range(n)]
        print('n = %d: %3d kinds of field tried; a law is left for %d: %s' % (n, tried, len(got), got)); print('        the forms of degree 0 to %d, with the target the forms of one degree more: %s; the same: %s' % (n - 1, forms, sorted(got) == sorted(forms))); assert sorted(got) == sorted(forms)
