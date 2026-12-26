"""If every term that can stand does, which of the 184 states of B2088's list can have no mass, and with what do the nineteen numbers come?   python3 what_has_no_mass.py
Group after the split: SU(3) x SU(2) x U(1) in SU(5), the first three letters and the last two.  Invariants by characters with whole numbers; names by the rank of what they do to couplings taken at random."""
import itertools, sys
from collections import Counter
import numpy as np
from numbers_in_books import R, opp, add, norm, rho, times, adams
SM = [p for p in itertools.permutations(range(5)) if set(p[:3]) == {0, 1, 2}]                       # the group of exchanges inside three and inside two
sgn = lambda p: round(np.linalg.det(np.eye(5)[list(p)]))
W = Counter()
for p in SM: W[norm(tuple(rho[p[i]] - rho[i] for i in range(5)))] += sgn(p)
inv = lambda c: sum(s*c.get(tuple(-x for x in w), 0) for w, s in W.items())
def top(l): return l[0] >= l[1] >= l[2] and l[3] >= 0
def pieces(c):
    out = Counter()
    for l in {tuple(w[i] + s[i] for i in range(4)) for w in c for s in W}:
        if top(l):
            m = sum(e*c.get(tuple(l[i] - s[i] for i in range(4)), 0) for s, e in W.items())
            if m: out[l] = m
    return out
def name(l):
    """(colours, weak, six times the hypercharge) of a highest weight; the letters have hypercharge -1/3 three times and 1/2 twice"""
    a, b, c, d = l; p, q = a - b, b - c; Y = (-2*(a + b + c) + 3*d)                                                         # the last letter is set to nothing, all five alike change nothing
    return '(%d%s, %d)_%+d/6' % ((p+1)*(q+1)*(p+q+2)//2, '' if p >= q else '*', d + 1, Y)
half = lambda c, k=2: Counter({w: m//2 for w, m in add((times(c, c), 1), (adams(c, 2), 1)).items() if m})
gen = add((R['1'], 1), (R['10'], 1), (R['5bar'], 1)); charged = add((R['10'], 1), (R['5bar'], 1))
print('matter, one generation:', [(name(l), m) for l, m in pieces(gen).items()])
print('two of matter and nothing else, one generation: with the neutral one', inv(half(gen)), ' without it', inv(half(charged)))
three = lambda c: add((c, 3))
print('three generations: masses that can stand %d (complex), all of them of the neutral ones: %s' % (inv(half(three(gen))), inv(half(three(charged))) == 0))
v = pieces(R['24']); print('the force:', [(name(l), m) for l, m in v.items()])
stay = [l for l in v if name(l) in ('(8, 1)_+0/6', '(1, 3)_+0/6', '(1, 1)_+0/6')]; print('   of its 24 states the split leaves', sum(((l[0]-l[1]+1)*(l[1]-l[2]+1)*(l[0]-l[2]+2)//2)*(l[3]+1)*v[l] for l in stay))
S = {'24': 1, '40bar': 1, '5': 3, '10bar': 3, '1': 3}
print('scalars, pieces of each kind; each has a mass with its own opposite:'); doublets = 0
for r, n in S.items():
    P = pieces(R[r]); print('   %d x %-6s %s' % (n, r, [name(l) + ('' if m == 1 else ' twice') for l, m in P.items()]))
    doublets += n*sum(m for l, m in P.items() if name(l) in ('(1, 2)_+3/6', '(1, 2)_-3/6'))
print('   among them weak doublets with the charge that gives mass:', doublets)
light = 12 + 45; print('states for which no mass can stand: 12 + 45 =', light, ' of 184;  known: 59 = those and one doublet of two')
# where the nineteen sit
F = three(charged); d = [w for w in R['5'] if name(w) == '(1, 2)_+3/6'] or None
H = Counter({w: 1 for w in (norm((0, 0, 0, 1, 0)), norm((0, 0, 0, 0, 1)))}); HH = add((H, 1), (opp(H), 1))
yuk = inv(times(half(F), HH)); print('two of matter and a doublet, three generations: %d complex couplings' % yuk)
rng = np.random.default_rng(0); c3 = lambda: rng.normal(size=(3, 3)) + 1j*rng.normal(size=(3, 3)); Yu, Yd, Ye = c3(), c3(), c3(); rows = []
E = [np.eye(3)[[i]].T @ np.eye(3)[[j]] for i in range(3) for j in range(3)]; A = [1j*(e + e.T)/2 for e in E] + [(e - e.T)/2 for e in E]; A = [a for a in A if np.abs(a).sum() > 0]
B = []                                                                                                 # nine antihermitian ones
for a in A:
    if np.linalg.matrix_rank(np.array([np.r_[x.real.ravel(), x.imag.ravel()] for x in B + [a]])) > len(B): B.append(a)
for k in range(5):
    for a in B:
        q, u, dn, l, e = [a if i == k else 0*a for i in range(5)]; rows.append(np.concatenate([x.ravel() for x in (q.T @ Yu + Yu @ u, q.T @ Yd + Yd @ dn, l.T @ Ye + Ye @ e)]))
M = np.array([np.r_[r.real, r.imag] for r in rows]); rk = np.linalg.matrix_rank(M, tol=1e-9)
pot = [inv(HH), inv(half(HH)), None, None]; print('names of matter: %d, of which %d change something; masses and mixings left: %d' % (len(rows), rk, 2*yuk - rk))
print('without the doublet: 3 numbers, the strengths; an angle beside them can be taken up by matter that has no mass.  With it: 3 + %d + 2 (its own mass and its own coupling) + 1 (the angle) = %d, so %d come with it' % (2*yuk - rk, 6 + 2*yuk - rk, 3 + 2*yuk - rk))
