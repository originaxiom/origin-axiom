"""M14, against B2091. (1) Its table again by other code: the sums of what stands, exact, at random fractions. (2) The same from the words alone, by the ladder of M12, with and without a sign on the records.
(3) What stands, listed: changes that move a place, changes that move a letter, and things; and what the things are if they are a field with the history's own spin. (4) What a still field can be that leaves
the known forces whole, and a turn that takes letters to opposites. No data."""
import itertools, pathlib, sys
from fractions import Fraction as Q
from math import factorial
import random
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent/'M12'))
from ladder import after, ladder, moves
random.seed(3); p = 1000003; one = np.array([[1]]); bad = 0
def vanish(stands, N, D):
    """no part of degree D/2 + 1, D/2 - 1, ... in the sum of net(S) e^(charge of S), charges adding up to nothing"""
    for _ in range(3):
        x = [Q(random.randint(-9, 9), random.randint(1, 5)) for _ in range(N - 1)]; x.append(-sum(x))
        for d in range(D//2 + 1, -1, -2):
            if sum(n*sum((x[i] for i in S), Q(0))**d for S, n in stands.items()): return False
    return True
def hand(stands, N, D):
    """a net hand: the opposite of a wave has the other letters, and the other hand if four divides D and the same hand if not"""
    return any(n + (1 if D % 4 else -1)*stands.get(tuple(i for i in range(N) if i not in S), 0) for S, n in stands.items())
subsets = lambda N: [S for k in range(N + 1) for S in itertools.combinations(range(N), k)]
def by_hand(N, m):
    """odd changes of places: degree one with an even number of letters, degree two (the other hand) with an odd one; T: (-1)^(degree + 1) times -1 for each of the first m letters"""
    out = {}
    for S in subsets(N):
        t = sum(i < m for i in S); k = len(S); n = (3 if k % 2 == 0 and t % 2 == 0 else 0) - (3 if k % 2 and t % 2 else 0)
        if n: out[S] = n
    return out
WANT = {0: [4], 1: [], 2: [4], 3: [], 4: [2, 4], 5: [4]}
got = {m: [D for D in range(2, 13, 2) if vanish(by_hand(5, m), 5, D) and hand(by_hand(5, m), 5, D)] for m in range(6)}; bad += got != WANT; print('(1) five letters, m of them turned, further dimensions: %s; as on the page: %s' % (got, got == WANT))
# (2) words alone: three ticks; a direction is the three signs of two records, T as -1; a product of letters has T as -1 for each turned one, and a sign s on the records for letters 4 and 5
signs = [(1, -1), (-1, 1), (-1, -1)]; w = moves('FFF')
def net(s, t):
    """what stands of the direction times a sign s on the records, T as -t"""
    A, B = np.diag([a*s[0] for a, b in signs]), np.diag([b*s[1] for a, b in signs]); r = ladder(w, A, B, -t*np.eye(3, dtype=np.int64), p, 1, 2); assert r[0]; return r[1]
table = {(s, t): net(s, t) for s in [(1, 1)] + signs for t in (1, -1)}; ok2 = True
for s in [(1, 1)] + signs:
    for m in range(6):
        out = {}
        for S in subsets(5):
            v = sum(i >= 3 for i in S) % 2; h = table[s if v else (1, 1), (-1)**sum(i < m for i in S)]; k = len(S) % 2; n = (h[1] + h[3])*(k == 0) - (h[0] + h[2])*(k == 1)      # odd, degree and letters together; the hand goes by the degree
            if n: out[S] = n
        ok2 &= [D for D in range(2, 13, 2) if vanish(out, 5, D) and hand(out, 5, D)] == WANT[m]
bad += not ok2; print('(2) from the words of three ticks alone, no place named, with no sign and with each of three signs on the records: the same table: %s' % ok2)
print('    what stands of a direction, by the rungs: T leaves the product %s, T takes it over %s; with a sign %s and %s' % (table[(1, 1), 1], table[(1, 1), -1], sorted({table[s, 1] for s in signs}), sorted({table[s, -1] for s in signs})))
# (3) all five turned
one_ = {t: ladder(w, one, one, t*one, p, 1, 2)[1] for t in (1, -1)}; C = lambda n, k: factorial(n)//factorial(k)//factorial(n - k); lists = {}
for name, own, mult in (('moves a place', -1, None), ('moves a letter', -1, 5), ('a thing', 1, 1)):
    for k in range(6):
        t = own*(-1)**k; h = table[(1, 1), (-1)**k] if name == 'moves a place' else one_[t]
        for deg in range(4):
            if h[deg]: odd = (deg + k + (name == 'moves a letter')) % 2; lists.setdefault((name, 'odd' if odd else 'even'), []).append('degree %d, to %d letters: %d' % (deg, k, h[deg]*C(5, k)*(mult or 1)))
for key, v in sorted(lists.items()): print('(3) %-14s %-4s  %s' % (*key, '; '.join(v)))
bad += ('moves a letter', 'odd') in lists or ('a thing', 'odd') in lists or ('moves a place', 'even') in lists
things = {S: one_[(-1)**len(S)] for S in subsets(5)}; fam = {S: h[0] - h[1] + h[2] - h[3] for S, h in things.items()}
print('    the things as a field, hand by the degree: %d of the one hand with an even number of letters, %d of the other with an odd one; no anomaly and a net hand in dimensions %s' % (sum(n > 0 and len(S) % 2 == 0 for S, n in fam.items()), sum(n < 0 and len(S) % 2 == 1 for S, n in fam.items()), [D for D in range(2, 13, 2) if vanish(fam, 5, D) and hand(fam, 5, D)]))
# (4)
E = lambda i, j: np.outer(np.eye(5)[i], np.eye(5)[j]); gens = [E(i, j) for i in range(5) for j in range(5) if (i < 3) == (j < 3)]
K = np.vstack([np.kron(g, np.eye(5)) - np.kron(np.eye(5), g.T) for g in gens]); null = np.linalg.svd(K)[2][np.linalg.matrix_rank(K):]; diag = all(np.allclose(M, np.diag([M[0, 0]]*3 + [M[3, 3]]*2)) for M in null.reshape(-1, 5, 5))
print('(4) what commutes with the strong and the weak force and the charge: %d numbers, one on the three letters and one on the two: %s; so all values commute' % (len(null), diag)); bad += len(null) != 2 or not diag
bare = {m: [D for D in range(2, 13, 2) if vanish(by_hand(5, m), 5, D)] for m in range(6)}; print('    without asking for a net hand the table would be %s' % bare)
print('    a turn that takes letters to opposites leaves of 24 forces %d, of rank 2; the known forces have 12, of rank 4' % sum(1 for i in range(5) for j in range(i)))
print('DECISIVE: the table stands, from the words alone as well; no odd change of a letter and no odd thing stands; a still field that leaves the known forces whole has values that commute: %s' % ('yes' if not bad else 'NO')); sys.exit(bool(bad))
