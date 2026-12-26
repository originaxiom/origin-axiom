"""What has room in matter's own law?  Matter on a closed odd history: forms of every degree with a direction beside, every product of five letters; its hand goes by the degree, so that the free motion in the four leaves the parity of the degree and a mass changes it.
A change of a letter, on a form w of the history that has no difference: w x (theta^s d/dtheta_a).  Put into the law without a difference of its own it stands either with a direction of the four, and then it leaves the hand and has to be its own opposite, or alone, and then it changes the hand and its opposite is added.
1. Of which changes is the opposite a change as well?  By matrices on the products of letters: is the adjoint of each a sum of changes?   2. On forms: the opposite of w x is taking w away, a change only if w is a number.
3. What stands with every letter turned (three ticks), without and with a sign on the records that two letters carry: which has room as a force, which as a scalar, which not at all?   4. Has any scalar a part that the known forces leave alone?   python3 what_has_room.py"""
import itertools, pathlib, sys
from collections import Counter
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; (NEXT,) = HERE.parents[1].glob('B2098_*/verification'); sys.path.insert(0, str(NEXT))
import with_the_sign as ws
def algebra(n):
    B = [s for k in range(n + 1) for s in itertools.combinations(range(n), k)]; ix = {s: i for i, s in enumerate(B)}; put = []
    for a in range(n):
        M = np.zeros((len(B),)*2, int)
        for s in B:
            if a not in s: M[ix[tuple(sorted(s + (a,)))], ix[s]] = (-1)**sum(t < a for t in s)
        put.append(M)
    return B, ix, put
def changes(n, k, put):
    """theta^s d/dtheta_a for all s of k letters, as matrices on the products"""
    out = []
    for s in itertools.combinations(range(n), k):
        P = np.eye(len(put[0]), dtype=int)
        for x in s: P = P @ put[x]
        out += [P @ put[a].T for a in range(n)]
    return [M for M in out if M.any()]
def rank(rows): return np.linalg.matrix_rank(np.array([r.ravel() for r in rows], float)) if rows else 0
def opposite_is_a_change(n=5):
    """for each k: how many dimensions the changes of a letter to k letters have, and how many of them have an opposite that is a change of a letter to any number of letters"""
    B, ix, put = algebra(n); all_ = {k: changes(n, k, put) for k in range(n + 1)}; every = [M for k in all_ for M in all_[k]]; r = rank(every); out = {}
    for k, C in all_.items():
        d = rank(C); adj = [M.T for M in C]; out[k] = (int(d), int(d + r - rank(every + adj)))                           # dimension of (adjoints) cap (changes)
    return out
def room(signed):
    """{(room, letters gone to, degree): weights}"""
    out = {}
    for p, k, W in ws.changes((3, 4) if signed else (), (1, 0)): kind = 'force' if p == 0 and k == 1 else 'scalar' if p % 2 else 'no room'; out[kind, k, p] = W
    return out
if __name__ == '__main__':
    r = opposite_is_a_change(); print('changes of a letter to k letters: how many, and how many of them have an opposite that is a change:', r); assert all((b == a) if k == 1 else (b == 0) for k, (a, b) in r.items())
    for signed in (False, True):
        R = room(signed); print('with a sign on the records:' if signed else 'no sign:', {x: sum(sum(W.values()) for (y, _, _), W in R.items() if y == x) for x in ('force', 'scalar', 'no room')})
        for (kind, k, p), W in sorted(R.items()): print('   %-8s a letter goes to %d, degree %d: %3d  %s' % (kind, k, p, sum(W.values()), ws.w.write(ws.w.kinds(W))))
        alone = [(kind, k, p) for (kind, k, p), W in R.items() for (d, _, t, y), n in ws.w.kinds(W).items() if d == 1 and t == 1 and y == 0]; print('   with a part that the known forces leave alone:', alone)
