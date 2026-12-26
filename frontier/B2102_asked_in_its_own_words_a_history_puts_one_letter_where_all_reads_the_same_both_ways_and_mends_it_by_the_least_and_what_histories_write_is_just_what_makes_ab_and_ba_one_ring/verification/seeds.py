"""What is it that a history happens to?  Every ring of two letters is a seed with a history: undo choices as long as one can.  What does the seed keep?
1. a choice x writes x before every other letter; it can be undone if no other letter stands twice in a row.   2. memory (told from itself read backwards) is the seed's.
3. how often the closed path crosses its own track, counted on the surface with a hole.   python3 seeds.py"""
import itertools, math
from collections import Counter
import numpy as np
from who_remembers import ring, words
def torus(x, y):
    """two motions of the half plane with traces x and y and a loop round both that is a shift (Jorgensen's form)"""
    z = (x*y - math.sqrt(x*x*y*y - 4*(x*x + y*y)))/2; return np.array([[x - y/z, x/z**2], [x, y/z]]), np.array([[y - x/z, -y/z**2], [-y, x/z]]), z
def inv(M): return np.array([[M[1, 1], -M[0, 1]], [-M[1, 0], M[0, 0]]])/(M[0, 0]*M[1, 1] - M[0, 1]*M[1, 0])
other = {'a': 'b', 'b': 'a'}
def undo(r):
    """all ways to undo one choice"""
    out = []
    for x in 'ab':
        y = other[x]
        if y in r and y + y not in r + r[0]:
            k = r.index(y); v = r[k + 1:] + r[:k + 1]                                  # ends with y, begins with x
            s = ''; i = 0
            while i < len(v):
                if v[i] == x and i + 1 < len(v) and v[i + 1] == y: s += y; i += 2
                else: s += v[i]; i += 1
            if s.count(y) == v.count(y) and len(s) == len(v) - v.count(y): out.append((x, ring(s)))
    return out
def seed(r):
    h = ''
    while len(set(r)) == 2:
        u = undo(r)
        if not u: break
        x, r = u[0]; h = x + h
    return r, h
# crossings
A, B, z = torus(3.137, 3.391); M = {'a': A, 'b': B}
def act(g, t): a, b, c, d = g.flatten(); return a/c if t is None else (None if abs(c*t + d) < 1e-14 else (a*t + b)/(c*t + d))
V = [None, act(inv(A), None), act(inv(B) @ inv(A), None), act(inv(B), None)]                # corners of the piece of surface, in order round it
def where(e, f):
    """the two places where the line from e to f goes through the piece's sides, as numbers round it"""
    out = []
    for k in range(4):
        p, q = V[k], V[(k + 1) % 4]; T = lambda t: (0.0 if t == p else None if t == q else ((t - p) if q is None else (1/(t - q)) if p is None else (t - p)/(t - q)) if t is not None else ((None if q is None else 1.0) if p is not None else 0.0))
        u, v = T(e), T(f)
        if u is None or v is None or u*v >= 0: continue
        s = 0.5*math.log(-u*v); out.append((k, s))
    return out
def crossings(w):
    n = len(w); P = []
    for i in range(n):
        g = np.eye(2)
        for c in w[i:] + w[:i]: g = g @ M[c]
        a, b, c, d = g.flatten(); r = math.sqrt((a + d)**2 - 4); P.append(where((a - d - r)/(2*c), (a - d + r)/(2*c)))
    assert all(len(p) == 2 for p in P), (w, [len(p) for p in P])
    cnt = 0
    for p, q in itertools.combinations(P, 2):
        if any(m[0] == n[0] and abs(m[1] - n[1]) < 1e-7 for m in p for n in q): cnt += 0.5; continue      # they meet on a side, at the middle of it: seen from both pieces
        lo, hi = sorted(p); cnt += (lo < q[0] < hi) != (lo < q[1] < hi)
    assert cnt == int(cnt); return int(cnt)
def main():
    tab = {}
    for n in range(1, 13):
        R = sorted({ring(w) for w in words(n)}); S = Counter(); bad = 0
        for r in R:
            s, h = seed(r); S[s] += 1; bad += (ring(r[::-1]) != r) != (ring(s[::-1]) != s); w = s
            for x in h: w = ''.join(c if c == x else x + c for c in w)                        # the history done again gives the ring back
            bad += ring(w) != r
        new = [s for s in S if len(s) == n]; print('%2d letters: %4d rings, %4d of them seeds; memory lost or made on the way, or a history that does not lead back: %d' % (n, len(R), len(new), bad)); tab[n] = new
    print('the seeds with up to seven letters: how often the path crosses its own track, and whether it can be told from itself run backwards')
    for n in range(1, 8): print('  ', n, [(s, crossings(s) if len(set(s)) == 2 or len(s) == 1 else None, 'remembers' if ring(s[::-1]) != s else '') for s in tab[n]])
    primitive = lambda w: all(w != w[:k]*(len(w)//k) for k in range(1, len(w)) if len(w) % k == 0); C = Counter(); keep = 0; seen = 0; odd = []
    for n in range(1, 11):
        for r in {ring(w) for w in words(n)}:
            if not primitive(r): continue
            c = crossings(r); s, h = seed(r); C[(c == 0, len(s) == 1)] += 1; seen += 1; same = primitive(s) and crossings(s) == c; keep += same; odd += [] if same else [(r, c, s, h)]
    print('rings of up to ten letters (no ring that is one ring gone round more than once):', seen, '; (never crosses its own track, grown from a single letter):', dict(C), '; the number of crossings is the seed\'s:', keep, 'of', seen, odd[:6])
if __name__ == '__main__': main()
