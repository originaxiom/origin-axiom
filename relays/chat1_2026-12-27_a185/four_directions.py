"""Card CHAT1_P971, points 1 and 2. For every way of every ring of up to six letters: into which pieces do the four
directions of the self-adjoint two-by-two matrices fall under X -> g X g*, and with which signs of det?"""
import sys, os, json
import numpy as np
from collections import Counter
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, "..", "chat1_2026-12-26_a178"))
from by_numbers import solve
from ways import even_rings, odd_rings
B = [np.eye(2)+0j, np.array([[0, 1], [1, 0]])+0j, np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])+0j]
G = np.diag([1., -1, -1, -1])                                   # det of the sum of t B0 + ...
def pair(x, y, z):
    """a, b with tr a = x, tr b = y, tr ab = z, det 1"""
    l = (x+np.sqrt(x*x-4+0j))/2
    if abs(l-1/l) < 1e-9: raise ValueError
    a = np.diag([l, 1/l]); p = (z-y/l)/(l-1/l); q = y-p         # b = [[p, 1], [pq-1, q]]
    return a, np.array([[p, 1], [p*q-1, q]])
def four(g): return np.array([[np.trace(B[i]@g@B[j]@g.conj().T).real/2 for j in range(4)] for i in range(4)])
def pieces(ms):
    """the matrices that commute with all: their number tells the pieces; a chance one splits the space"""
    n = 4; A = np.vstack([np.kron(np.eye(n), m.T)-np.kron(m, np.eye(n)) for m in ms])
    u, s, v = np.linalg.svd(A); null = v[sum(s > 1e-7*s[0]):]
    return len(null), null
def signs(ms, null):
    if len(null) == 1: return ['+---']
    rng = np.random.default_rng(3); C = sum(rng.normal()*w.reshape(4, 4) for w in null); w, V = np.linalg.eig(C); out = []
    left = list(range(4))
    while left:
        k = left[0]; grp = [i for i in left if abs(w[i]-w[k]) < 1e-6]; left = [i for i in left if i not in grp]
        S = np.linalg.svd(V[:, grp])[0][:, :len(grp)]; S = (S@np.linalg.pinv(S)); S = np.linalg.svd(S.real)[0][:, :len(grp)]
        out.append(''.join('+' if e > 0 else '-' for e in sorted(np.linalg.eigvalsh(S.T@G@S), reverse=True)))
    return sorted(out, key=lambda s: (len(s), s))
def own_mirror(v): return any(np.abs(v.conj()-np.array(s)*v).max() < 1e-6 for s in [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)])
if __name__ == "__main__":
    qa, qb = np.array([[1j, 0], [0, -1j]]), np.array([[0, 1+0j], [-1, 0]]); m = [four(qa), four(qb)]; k, null = pieces(m)
    print("quaternions: matrices that commute", k, "pieces", signs(m, null))
    tally = Counter(); rings = 0
    for n in range(1, 7):
        for w in (even_rings(n) if n > 1 else [])+odd_rings(n):
            ways = solve(w, 700); rings += 1
            for v in ways:
                a, b = pair(*v); assert abs(np.trace(a@b)-v[2]) < 1e-7 and abs(np.trace(a@b@np.linalg.inv(a)@np.linalg.inv(b))+2) < 1e-6
                m = [four(a), four(b)]; k, null = pieces(m)
                assert all(np.allclose(x.T@G@x, G, atol=1e-6) for x in m)
                tally[("own mirror image up to signs" if own_mirror(v) else "not", k, tuple(signs(m, null)))] += 1
    print("rings", rings)
    for key, c in sorted(tally.items(), key=str): print("  ", key[0], "| commuting matrices", key[1], "| pieces", key[2], "|", c, "ways")
    print("the real representations of the group in which -1 does nothing, by size:", sorted({(p+1)**2 if p == q else 2*(p+1)*(q+1) for p in range(5) for q in range(5) if (p+q) % 2 == 0})[:5])
