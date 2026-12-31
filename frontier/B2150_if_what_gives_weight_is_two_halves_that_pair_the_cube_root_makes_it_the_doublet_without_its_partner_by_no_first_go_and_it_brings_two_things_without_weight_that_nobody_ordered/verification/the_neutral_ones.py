"""B2150, sections 4 and 5, after sm2's hostile reading (M111): main's own check, made without its program.
(1) How many things are left without weight if the neutral ones of the families get theirs by pairs as well. Turnings: a of the tens, b of the five-bars, r of the neutral ones, t of the weak force.
    Left = rank of the pairs, less one for the weak force, less one if the sum that the force spoils (3 for a ten, 1 for a five-bar) is among what they break.
(2) Which terms that the common turning allows keep the parts a half and three halves of own spin with direction apart.
No measured number. `python3 the_neutral_ones.py`; with `plant` the neutral ones are left out of the count, and it fails."""
import sys
import numpy as np
import sympy as sp
PLANT = "plant" in sys.argv


def left(n, neutral, own=False):
    """n: how many families each kind holds; own: the neutral ones weigh something by themselves, so that they have no turning"""
    K = len(n); rows = []
    for k in range(K):
        a, b, r = ([1 if i == s * K + k else 0 for i in range(3 * K)] for s in range(3)); add = lambda x, y, t: [p + q for p, q in zip(x, y)] + [t]
        rows += [add(a, a, 1), add(a, b, -1)] + ([add(b, [0] * 3 * K if own else r, 1)] if neutral and not PLANT else [])
    M = sp.Matrix(rows); f = sp.Matrix([[3 * x for x in n] + list(n) + [0] * K + [0]])
    return M.rank() - 1 - int(M.col_join(f).rank() == M.rank())


def spin(j):
    d = int(2 * j + 1); m = [j - i for i in range(d)]; p = np.zeros((d, d), complex)
    for i in range(d - 1): p[i, i + 1] = np.sqrt(j * (j + 1) - m[i + 1] * (m[i + 1] + 1))
    return [(p + p.conj().T) / 2, (p - p.conj().T) / 2j, np.diag(m).astype(complex)]


def terms():
    two, three = np.eye(2), np.eye(3); put = lambda a, b, c: np.kron(np.kron(a, b), c)
    s = [put(x, two, three) for x in spin(.5)]; o = [put(two, x, three) for x in spin(.5)]; d = [put(two, two, x) for x in spin(1)]
    dot = lambda A, B: sum(x @ y for x, y in zip(A, B)); off = lambda A, B: np.abs(A @ B - B @ A).max()
    J = [x + y for x, y in zip(o, d)]; T = [x + y for x, y in zip(s, J)]
    return {name: (max(off(X, t) for t in T) < 1e-12, off(X, dot(J, J)) < 1e-12) for name, X in
            (("own spin with direction", dot(o, d)), ("true spin with the two together", dot(s, J)), ("true spin with direction", dot(s, d)), ("true spin with own spin", dot(s, o)))}


def main():
    ok = True; want = {(1,): (0, 1, 1), (1, 1, 1): (4, 7, 5), (1, 2): (2, 4, 3), (3,): (0, 1, 1)}
    print("what holds the families | u, d, e by pairs | the neutral ones too | the same, if these weigh something by themselves as well")
    for n, name in (((1,), "one family"), ((1, 1, 1), "three signs"), ((1, 2), "a direction, one and two"), ((3,), "one kind that holds all three")):
        x = left(n, False), left(n, True), left(n, True, True); print("%-30s | %d | %d | %d" % ((name,) + x)); ok &= x == want[n]
    for name, (allowed, apart) in terms().items(): print("%-32s allowed by the common turning: %s | keeps a half and three halves apart: %s" % (name, allowed, apart)); ok &= allowed and apart == (name in ("own spin with direction", "true spin with the two together"))
    return ok


if __name__ == "__main__": ok = main(); print("exit", 0 if ok else 1); sys.exit(0 if ok else 1)
