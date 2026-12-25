"""B2067, section 1: that the versions with a hand number the odd part of the trace, for every run and not only for the 42 classes gone through. What a run
does to the cube is told by its matrix modulo 4 (B2058), so the trace modulo 8 for each turn is a finite question: go through all moves modulo 8.
L: a -> a, b -> a b; P: a <-> b; on the undisturbed state a = i, b = j. No data."""
from collections import defaultdict
def mul(X, Y, m=None): Z = tuple(tuple(sum(X[i][k]*Y[k][j] for k in range(len(Y))) for j in range(len(Y[0]))) for i in range(len(X))); return tuple(tuple(v % m for v in r) for r in Z) if m else Z
# a move: its matrix on the counts (columns: what a and b go to), its rotation of the three units (columns: what i, j, k go to)
L = (((1, 1), (0, 1)), ((1, 0, 0), (0, 0, -1), (0, 1, 0)))        # i -> i, j -> i j = k, k -> i k = -j
P = (((0, 1), (1, 0)), ((0, 1, 0), (1, 0, 0), (0, 0, -1)))        # i <-> j, k = i j -> j i = -k
one = (((1, 0), (0, 1)), ((1, 0, 0), (0, 1, 0), (0, 0, 1))); seen, todo = {one}, [one]
while todo:
    M, R = todo.pop()
    for N, Q in (L, P):
        n = (mul(M, N, 8), mul(R, Q))
        if n not in seen: seen.add(n); todo.append(n)
by4 = defaultdict(set)
for M, R in seen: by4[tuple(tuple(v % 4 for v in r) for r in M)].add(R)
print('moves modulo 8 with what they do to the cube:', len(seen), '; the turn is told by the matrix modulo 4:', all(len(s) == 1 for s in by4.values()))
name = {3: 'nothing', 1: 'a quarter', 0: 'a third', -1: 'a half'}; res, keep = defaultdict(set), defaultdict(set)
for M, R in seen:
    if (M[0][0]*M[1][1] - M[0][1]*M[1][0]) % 8 != 7: continue                      # an odd number of swaps: determinant -1
    turn = name[R[0][0] + R[1][1] + R[2][2]]; res[turn].add((M[0][0] + M[1][1]) % 8)
    keep[turn].add(sum(((M[0][0]*p + M[1][0]*q - p) % 2, (M[0][1]*p + M[1][1]*q - q) % 2) == (0, 0) for p in (0, 1) for q in (0, 1)))      # signs (p, q) on a, b that the run leaves
for turn in ('nothing', 'a quarter', 'a third', 'a half'):
    print('the cube turned by %-9s: the trace modulo 8 is one of %s; signs kept %s' % (turn, sorted(res[turn]), sorted(keep[turn])))
odd = lambda t: t if t % 2 else odd(t//2) if t else 0
assert res['nothing'] == {4} and keep['nothing'] == {4} and res['a quarter'] == {2, 6} and keep['a quarter'] == {2} and res['a third'] == {1, 3, 5, 7} and keep['a third'] == {1}
print('so where the undisturbed state has a hand the trace over the number of signs kept is odd: it is the odd part of the trace, for every run')
