"""One wave for every member of the family, nothing picked. The moves L, R and the swap P act on the free group <A, B> of the shared
fibre. All of them fix one representation in SU(2): the common point, A -> i, B -> j (traces 0, 0, 0). A member with an odd number of
swaps, psi = L^m1 P L^m2 P ... (k odd), is a space that cannot be oriented; its turn of orientation T acts on the common point by an
element U of the binary octahedral group, U R(x) U^-1 = R(psi(x)), fixed up to sign. The longitude is [A, B] -> -1, so all of the
doublet counts at the cusp. The index theorem of B2050 uses only the cusp's Klein bottle and T T = a, so it holds for every member:
with the lift U (one spin structure) the signs cancel, S = 0; with i U (the other) S = 2 sgn(tr U), and a wall if tr U = 0. No data."""
import itertools
from collections import Counter
import numpy as np
I2 = np.eye(2, dtype=complex); qi = np.array([[1j, 0], [0, -1j]]); qj = np.array([[0, 1], [-1, 0]], complex); inv = np.linalg.inv
def apply(move, a, b):                      # the images of (A, B) under one move, read in the group they generate
    return {"L": (a, b @ a), "R": (a @ b, b), "P": (b, a)}[move]
def images(word):                           # R(psi(A)), R(psi(B)) for psi = the composite of the moves
    a, b = qi, qj
    for m in word: a, b = apply(m, a, b)
    return a, b
def lift(word):
    a, b = images(word); M = np.vstack([np.kron(qi.T, I2) - np.kron(I2, a), np.kron(qj.T, I2) - np.kron(I2, b)])
    _, s, vh = np.linalg.svd(M); assert s[-1] < 1e-9 < s[-2]
    U = vh[-1].conj().reshape(2, 2, order="F"); return U / np.sqrt(np.linalg.det(U))
def S(X):                                   # the cusp's sign sum: eigenvalues +-e(alpha/2) of X, alpha in (0, 1); None at a wall
    s = 0
    for y in np.linalg.eigvals(X):
        if abs(y.imag) < 1e-9: return None
        s += 1 if y.imag > 0 else -1
    return s
def compositions(n, k):
    for c in itertools.combinations(range(1, n), k - 1): yield tuple(np.diff((0,) + c + (n,)))
def main():
    for g in "LRP": a, b = apply(g, qi, qj); assert np.allclose([np.trace(a), np.trace(b), np.trace(a @ b)], 0)      # every move keeps the common point
    U = lift("LP"); print("the Gieseking space, L P: |tr U| = %.3f; S with U: %s, with iU: %s (B2045's protected wave 2 x 0 has |S| = 2)" % (abs(np.trace(U)), S(U), S(1j * U)))
    tot, one = 0, 0
    for n in range(1, 15):
        res, members = Counter(), set()
        for k in range(1, n + 1, 2):
            for m in compositions(n, k): members.add(min(m[i:] + m[:i] for i in range(k)))
        for m in members:
            X = lift("".join("L" * x + "P" for x in m)); s0, s1 = S(X), S(1j * X); assert s0 in (0, None)
            res["one hand" if s1 in (2, -2) else "wall"] += 1; assert (s1 is None) == (abs(np.trace(X)) < 1e-9)
        tot += len(members); one += res["one hand"]
        print("size %2d: %4d members, one-handed common wave on %4d (%.3f)" % (n, len(members), res["one hand"], res["one hand"] / len(members)))
    print("all up to size 14: %d of %d = %.4f; 15 of the 24 rotations of the cube have tr U not 0: %.4f" % (one, tot, one / tot, 15 / 24))

if __name__ == "__main__":
    main()
