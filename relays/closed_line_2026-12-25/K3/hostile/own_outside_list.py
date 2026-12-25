"""K3, the hostile reader: one family of flat bundles that is NOT on the task's list, and whether it has room
(standard library only; exact; no data). An aside to the package; it bears on one sentence of the second computation
and on the plan's explored note.

Let w be a character of F2 = <a, b> with values in Z/m (a -> x, b -> y) that psi turns into its negative:
w(psi(a)) = -x, w(psi(b)) = -y modulo m. Then a, b -> the shifts by x, y of Z/m and T -> the mirror k -> -k is a
homomorphism of Gamma(run, n) onto a dihedral group (T a T^-1 is the shift by -x = w(psi(a)); T T = 1). The real
functions on Z/m are a representation by permutation matrices: the trivial line and planes on which a and b turn and T
is a mirror. Its H^1 is the free rank of the subgroup of index m that keeps the point 0 (the lemma on induced modules,
from memory), and the trivial line gives 0 on a closed run, so what is found is the room in the planes.

For every run with a hand and every m that divides the order of Z^2 / (psi_ab + 1), which is tr psi_ab, every such w
of exact order m is found by trying all (x, y), one for each line, and dim H^1 is computed for the open and the
closed run by multiplying the relators out in the affine group (own_affine.py).

    python3 own_outside_list.py > own_outside_list_out.txt
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import own_affine as base      # noqa: E402


def perm_matrix(m, image):
    M = [[0] * m for _ in range(m)]
    for k in range(m):
        M[image(k)][k] = 1
    return M


def characters(ab, m):
    """the (x, y) of exact order m with (x, y) o psi = -(x, y) modulo m, one for each line"""
    out = []
    for x in range(m):
        for y in range(m):
            if base.gcd(base.gcd(x, y), m) != 1:
                continue
            on_a = (ab[0][0] * x + ab[0][1] * y) % m           # w(psi(a))
            on_b = (ab[1][0] * x + ab[1][1] * y) % m
            if on_a == (-x) % m and on_b == (-y) % m:
                if not any((u * x - c) % m == 0 and (u * y - d) % m == 0 for (c, d) in out for u in range(1, m) if base.gcd(u, m) == 1):
                    out.append((x, y))
    return out


def main():
    print("Planes on which a and b turn and T is a mirror (through a dihedral image), not on the task's list.")
    found_closed = []
    faults = 0
    for run in base.necklaces(base.MAX_ADDS):
        st = base.setup(run)
        if st["n"] is None:
            continue
        ab = st["ab"]
        tr = ab[0][0] + ab[1][1]
        rows = []
        for m in range(3, tr + 1):
            if tr % m:
                continue
            for (x, y) in characters(ab, m):
                rho = {1: perm_matrix(m, lambda k: (k + x) % m), 2: perm_matrix(m, lambda k: (k + y) % m),
                       3: perm_matrix(m, lambda k: (-k) % m)}
                if not base.is_rep(rho, st["relators"]):
                    faults += 1
                    continue
                h0, h1 = base.h0_h1(rho, st["relators"])
                _, h1o = base.h0_h1(rho, st["relators_open"])
                rows.append("m = %d, a -> shift by %d, b -> shift by %d: open %d, closed %d" % (m, x, y, h1o - 1, h1))
                if h1:
                    found_closed.append((run, m, x, y, h1))
        print("%-7s %-9s n = %d  tr psi_ab = %-2d  %s" % (run, st["cls"], st["n"], tr, "; ".join(rows) or "no such character of order 3 or more"))
    print("")
    print("(open: the room in the planes, the trivial line's 1 taken off; closed: the trivial line gives 0)")
    print("closed runs with room in such a plane: %s" % (", ".join("%s (m = %d, shifts %d, %d: %d)" % t for t in found_closed) or "none"))
    print("faults: %d" % faults)
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
