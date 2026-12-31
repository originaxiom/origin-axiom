"""B2150: sm2's attack on "what gives weight, as two halves that pair" (P-1005), its three main points again by main, by other ways.
1. From the 24 changes of five letters, on two tens: the pull that makes Q with u into the doublet, and Q with Q into its coloured partner, share by share
   for colour, the weak force and the label; a tie while the three strengths are one; and which way it leans as they part.
2. A thing that hears a phase never lies lower than the same thing that hears none, whatever V is (Kato): exact lowest values on rooms drawn by lot.
3. What stays without weight: the numbers that the force keeps, those that three pairs break, and those that the weak force takes up.
python3 a_pair_that_gives_weight.py"""
import itertools
from fractions import Fraction as Q
import numpy as np
TEN = list(itertools.combinations(range(5), 2)); COL, WEAK = (0, 1, 2), (3, 4)
def on_ten(X):
    M = np.zeros((10, 10), complex)
    for j, (a, b) in enumerate(TEN):
        for c in range(5):
            for old, pair in ((a, (c, b)), (b, (a, c))):
                if X[c, old] and pair[0] != pair[1]: s = 1 if pair[0] < pair[1] else -1; M[TEN.index(tuple(sorted(pair))), j] += s*X[c, old]
    return M
def changes():
    out = []
    for i, j in itertools.combinations(range(5), 2):
        kind = 'colour' if j < 3 else 'weak' if i > 2 else 'parted'
        for v in (1, -1j): X = np.zeros((5, 5), complex); X[i, j] = v/2; X[j, i] = np.conj(v)/2; out.append((kind, X))
    for kind, d in (('colour', (1, -1, 0, 0, 0)), ('colour', (1, 1, -2, 0, 0)), ('weak', (0, 0, 0, 1, -1)), ('label', (2, 2, 2, -3, -3))): d = np.array(d, float); out.append((kind, np.diag(d/np.sqrt(2*(d*d).sum())).astype(complex)))
    return out
G = [(k, on_ten(X)) for k, X in changes()]
def five(k):                                                                  # two tens, alike in their hands, into the five that lacks the letter k
    v = np.zeros((10, 10)); rest = [i for i in range(5) if i != k]
    for p in itertools.permutations(rest):
        if p[0] < p[1] and p[2] < p[3]: s = np.linalg.det(np.eye(4)[[rest.index(x) for x in p]]); v[TEN.index(p[:2]), TEN.index(p[2:])] += round(s)
    return v/np.linalg.norm(v)
def split(k):
    """the five that lacks k, cut into Q with u (or u with Q) and Q with Q, u with e and so on: by how many colours each of the two holds"""
    v = five(k); n = [sum(l in COL for l in p) for p in TEN]; parts = {}
    for i in range(10):
        for j in range(10):
            if v[i, j]: parts.setdefault(tuple(sorted((n[i], n[j]))), np.zeros((10, 10)))[i, j] = v[i, j]
    return {q: w/np.linalg.norm(w) for q, w in parts.items()}
def pull(v, kind): return -2*sum(np.vdot(v, T@v@T.T).real for k, T in G if k == kind)
def main():
    whole = sum(-2*np.vdot(five(4), T@five(4)@T.T).real for _, T in G); print('1 two tens into a five, all 24: pull %s' % Q(whole).limit_denominator(100))
    D, C = split(4)[1, 2], split(0)[1, 1]; tab = {n: {k: Q(pull(v, k)).limit_denominator(100) for k in ('colour', 'weak', 'label')} for n, v in (('Q with u, the doublet', D), ('Q with Q, its coloured partner', C))}
    for n, t in tab.items(): print('  %-32s' % n, {k: str(x) for k, x in t.items()}, 'together', sum(t.values()))
    a, b = tab.values(); own = {'colour': Q(11), 'weak': Q(22, 3), 'label': Q(0)}; print('  as the distance grows the tie leans to the doublet by', sum((a[k] - b[k])*own[k] for k in own), 'from the forces, by', sum((a[k] - b[k])*Q(-4, 3) for k in own), 'from a whole family')
    rng = np.random.default_rng(4); least = 9
    for _ in range(40):
        n = 24; V = np.diag(rng.uniform(-3, 3, n)); plain, heard = V.astype(complex), V.astype(complex)
        for i, j in [(i, (i + 1) % n) for i in range(n)] + [tuple(rng.choice(n, 2, replace=False)) for _ in range(20)]:
            w = rng.uniform(.2, 2); z = np.exp(2j*np.pi*rng.integers(3)/3)
            for M, u in ((plain, 1), (heard, z)): M[i, i] += w; M[j, j] += w; M[i, j] -= w*u; M[j, i] -= w*np.conj(u)
        least = min(least, np.linalg.eigvalsh(heard)[0] - np.linalg.eigvalsh(plain)[0])
    print('2 forty rooms by lot, any V: what hears a cube root lies above what hears nothing, by at least %.4f' % least); assert least > 0
    # 3: numbers N1 N2 N3 of tens, F1 F2 F3 of five-bars, and the label Y; three pairs Q_i u_i, each with two of N_i, no F, and the label of what gives weight
    P = np.array([[2, 0, 0, 0, 0, 0, 1], [0, 2, 0, 0, 0, 0, 1], [0, 0, 2, 0, 0, 0, 1]]); knots = np.array([3, 3, 3, 1, 1, 1])                    # waves in the smallest knot: a ten three, a five-bar one
    u, d, v = np.linalg.svd(knots[None, :].astype(float)); free = v[1:]                                                                             # combinations of the six that the force itself does not spoil
    moved = np.linalg.matrix_rank(P[:, :6]@free.T); taken = np.linalg.matrix_rank(P[:, 6:]); both = np.linalg.matrix_rank(np.hstack([P[:, :6]@free.T, P[:, 6:]]))
    print('3 three pairs, each of a family with itself: phases that can be moved at no cost %d, taken up by the weak force %d, left without weight %d' % (both, taken, both - taken))
    one = P.sum(0, keepdims=True)/3; print('  the control, one pair shared by the three:', np.linalg.matrix_rank(np.hstack([one[:, :6]@free.T, one[:, 6:]])) - 1, 'left'); return a, b, both - taken
if __name__ == '__main__': main()
