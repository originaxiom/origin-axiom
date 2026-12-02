"""Listening 32: is the order-6 character trivial on a point's stabilizer, where it factors? With H acting on
orbit x Z/6 (C adds 2, sigma adds 3), when rho factors the H-orbit of (p, 0) has |orbit| points exactly when rho is
trivial on p's stabilizer; otherwise |orbit| * [S_p : S_p n ker rho].
    python3 -B stabilizer.py"""
import pathlib
from sympy.combinatorics import Permutation, PermutationGroup
HERE = pathlib.Path(__file__).resolve().parent
rf = {}; exec(compile(open(HERE / 'rho_factors.py').read().split('cases = [')[0], 'rho', 'exec'), rf)
def probe(N, v, note):
    O = rf['orbit'](N, v); idx = {p: i for i, p in enumerate(O)}; n = len(O)
    pc = [idx[(b, c, a)] for a, b, c in O]; ps = [idx[(b, a, (a * b - c) % N)] for a, b, c in O]
    G = PermutationGroup([Permutation(pc), Permutation(ps)])
    H = PermutationGroup([Permutation([6 * pc[i] + (j + 2) % 6 for i in range(n) for j in range(6)]),
                          Permutation([6 * ps[i] + (j + 3) % 6 for i in range(n) for j in range(6)])])
    fits = G.order() == H.order()
    i0 = idx[v]; horb = len(H.orbit(6 * i0))
    print('mod %d %s (%s): %d points, rho fits: %s, H-orbit of (p, 0): %d -> rho on the stabilizer: %s'
          % (N, v, note, n, fits, horb, ('trivial' if horb == n else 'nontrivial (index %d)' % (horb // n)) if fits else '-'), flush=True)
for N, v, note in [(27, (3, 3, 3), "halves (a), C fixes 3"), (27, (3, 3, 12), "halves (a), C fixes 3"),
                   (27, (3, 3, 15), "halves (a'), C fixes none"), (81, (3, 9, 9), "halves (a')"),
                   (81, (3, 3, 15), "halves (a')"), (81, (3, 3, 3), "halves (a)"),
                   (81, (0, 3, 3), "does not halve, leaf 18"), (81, (0, 3, 24), "does not halve, leaf 18"),
                   (243, (9, 9, 9), "halves (a)"), (243, (9, 9, 153), "halves (a')"), (729, (3, 81, 81), "halves (a')")]:
    probe(N, v, note)
