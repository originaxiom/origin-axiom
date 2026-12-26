"""sm3's hostile reading of B2098 (M58), made again by main with its own program.  Exact.
1. Two of five letters turned: the multiplets 10 and 50 with one sign and 5, 15 and 45 with the other leave a net hand and no anomaly.  What is it, charge by charge?
2. How many waves has each product of letters, on three ticks and on the same space with an axis of order three (the tick closed flat), if matter carries nothing beside, one direction, two directions, two without order, an area?  By characters; the turn over takes every letter over, and a product may turn by thirds with the axis.
3. Of the 243 ways for five letters to turn by thirds, how many leave three alike and two alike, and so the known forces?
4. A sign on a flat space folded about points: how many of its special points hear it?  The box, the box with one screw, three ticks.   python3 what_is_carried.py"""
import itertools
from collections import Counter
from fractions import Fraction as F
import numpy as np
import a_field_behind_it as f
def the_five_multiplets():
    net = Counter()
    for shape, sign in (((1, 1), 1), ((2, 2), 1), ((1,), -1), ((2,), -1), ((2, 1, 1), -1)):
        for w, n in f.from_multiplet(f.weights(shape, 5), 2).items(): net[w] += sign*n
    return [sum(f.weights(s, 5).values()) for s in ((1, 1), (2, 2), (1,), (2,), (2, 1, 1))], f.net(net)
def cubes(c): x = (3, -7, 11, 2); return [sum(n*sum(a*b for a, b in zip(w, x))**d for w, n in c.items()) for d in (1, 3)]
D2 = [np.diag(v) for v in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]; C3 = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
def group(axis): return [(j, s, s*(np.linalg.matrix_power(C3, j) @ g)) for j in (range(3) if axis else (0,)) for g in D2 for s in (1, -1)]                    # j thirds of a turn; s = -1: turned over
def forms(M, p): return 1 if p == 0 else sum(round(np.linalg.det(M[np.ix_(c, c)])) for c in itertools.combinations(range(3), p))
CARRIED = {'nothing': lambda M: 1, 'one direction': lambda M: np.trace(M), 'two directions': lambda M: np.trace(M)**2, 'two without order': lambda M: (np.trace(M)**2 + np.trace(M @ M))//2, 'an area': lambda M: (np.trace(M)**2 - np.trace(M @ M))//2}
def waves(carried, k, third, axis):
    """by degree: what is the same everywhere, for a product of k letters that turns by so many thirds"""
    G = group(axis); out = []
    for p in range(4): x = sum(forms(M, p)*CARRIED[carried](M)*(1 if s == 1 else (-1)**k)*np.exp(2j*np.pi*j*third/3) for j, s, M in G)/len(G); assert abs(x - round(x.real)) < 1e-9; out.append(round(x.real))
    return out
def signs(kind):
    """motions x -> R x + v, v in half units, taken modulo twice the lattice, which no sign hears; every sign on the group; the special points, the middles of x -> v - x, up to the group"""
    I = (1, 1, 1); gen = {'the box': [(I, (2, 0, 0)), (I, (0, 2, 0)), (I, (0, 0, 2))], 'the box with one screw': [(I, (0, 2, 0)), (I, (0, 0, 2)), ((1, -1, -1), (1, 0, 0))], 'three ticks': [((1, -1, -1), (1, 1, 0)), ((-1, 1, -1), (0, 1, 1))]}[kind] + [((-1, -1, -1), (0, 0, 0))]
    mul = lambda a, b: (tuple(x*y for x, y in zip(a[0], b[0])), tuple((x*r + y) % 4 for x, r, y in zip(b[1], a[0], a[1]))); one = (I, (0, 0, 0)); found = []
    for s in itertools.product((1, -1), repeat=len(gen)):
        val, todo, ok = {one: 1}, [one], True
        while todo and ok:
            g = todo.pop()
            for h, c in zip(gen, s):
                x = mul(g, h)
                if x not in val: val[x] = val[g]*c; todo.append(x)
                elif val[x] != val[g]*c: ok = False; break
        if ok: found.append(val)
    G = list(found[0]); pts = {}
    for g in G:
        if g[0] == (-1, -1, -1):                                                                  # its point is v/2; it is carried by h to the point of h g h^-1
            if g not in pts:
                lab = len(set(pts.values()))
                for h in G:
                    inv = next(k for k in G if mul(h, k) == one); pts[mul(mul(h, g), inv)] = lab
    # points whose motions differ by twice the lattice are the same point moved by the lattice
    n = len(set(pts.values())); heard = []
    for v in found:
        if v[(-1, -1, -1), (0, 0, 0)] == 1: heard.append(tuple(sorted({(l, v[g]) for g, l in pts.items()})))
    return n, [sum(x < 0 for _, x in h) for h in heard]
if __name__ == '__main__':
    sizes, net = the_five_multiplets(); fam = f.net(f.family()); print('1. multiplets %s; sums of the charges and of their cubes %s; one family with every charge doubled: %s' % (sizes, cubes(net), net == {tuple(2*x for x in w): n for w, n in fam.items()}))
    print('2. waves the same everywhere, by degree, for a product with an even number of letters: without an axis; and with one, for a product that turns by none, one, two thirds')
    for c in CARRIED: print('   %-18s %s;  %s' % (c, waves(c, 0, 0, False), [waves(c, 0, t, True) for t in range(3)]))
    odd = {c: [waves(c, 1, t, True) for t in range(3)] for c in ('one direction', 'two directions')}; print('   the same for an odd number:', odd)
    ways = list(itertools.product(range(3), repeat=5)); print('3. of %d ways three letters alike and two alike: %d' % (len(ways), sum(sorted(Counter(w).values()) == [2, 3] for w in ways)))
    for kind in ('the box', 'the box with one screw', 'three ticks'): n, h = signs(kind); print('4. %-23s special points %d, signs %d; points that hear them %s' % (kind, n, len(h), sorted(h)))
