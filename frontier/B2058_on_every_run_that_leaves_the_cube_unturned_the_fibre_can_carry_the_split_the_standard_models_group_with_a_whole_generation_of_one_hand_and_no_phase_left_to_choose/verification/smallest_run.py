"""P-896: every flat SU(5) background with T in the centre on L P L P L P, the smallest closed run that leaves the cube unturned. No data.
With T central, x and psi(x) must have the same holonomy: the background is a representation of the group < a, b | psi(a) = a, psi(b) = b >. It is finite here, so the list is finite.
    python3 smallest_run.py"""
import itertools
import numpy as np
from sympy.combinatorics.fp_groups import FpGroup
from sympy.combinatorics.free_groups import free_group
qi, qj = np.diag([1j, -1j]), np.array([[0, 1], [-1, 0]], complex)
def group_order(word):
    F, a, b = free_group("a, b"); x, y = a, b
    for m in word: x, y = {"L": (x, y * x), "R": (x * y, y), "P": (y, x)}[m]
    G = FpGroup(F, [x * a ** -1, y * b ** -1]); return G.order()
def quaternion_group():
    el = [np.eye(2, dtype=complex)]
    for M in el:
        for g in (qi, qj):
            N = M @ g
            if not any(np.allclose(N, E) for E in el): el.append(N)
    return el
def backgrounds():
    """the five-dimensional representations of the quaternion group with determinant one: how many of the trivial, of the three sign characters, and of the doublet"""
    out = []
    for n in itertools.product(range(6), repeat=4):
        for m in range(3):
            if sum(n) + 2 * m == 5 and (n[1] - n[2]) % 2 == 0 and (n[2] - n[3]) % 2 == 0: out.append((*n, m))           # the product of the three characters is trivial, the doublet has determinant one
    return out
def left(rep): return sorted([k for k in rep if k], reverse=True), sum(k * k for k in rep) - 1                                        # the blocks and the dimension of the group left of SU(5)
def main():
    n = group_order("LPLPLP"); Q = quaternion_group(); print("L P L P L P: the group has %d elements; the common point's holonomies are %d of them, so it is the quaternion group" % (n, len(Q)))
    B = backgrounds(); sm = [r for r in B if left(r)[0] == [3, 2] and r[4] == 0]; print("flat SU(5) backgrounds with T in the centre: %d; those that leave S(U(3) x U(2)), dimension 12: %s   (order: trivial, the three parities, the doublet)" % (len(B), sm))
    assert all(r[0] == 3 and left(r)[1] == 12 for r in sm); print("in each the 3 is untouched and the 2 carries one parity; the 2 untouched and the 3 carrying a parity has determinant -1 and is not among them")
    print("all, by the group left: " + "; ".join("%s: %d" % (k, sum(str(left(r)) == k for r in B)) for k in sorted({str(left(r)) for r in B})))
if __name__ == "__main__":
    main()
