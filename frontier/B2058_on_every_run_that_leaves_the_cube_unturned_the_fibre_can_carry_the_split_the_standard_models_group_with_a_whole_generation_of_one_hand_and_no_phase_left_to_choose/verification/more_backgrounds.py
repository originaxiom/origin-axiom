"""B2058, section 6: how many flat SU(5) backgrounds with T in the centre leave the Standard Model's group on each unturned run, main's check of agy-exp's count (M93). No data.
The group's centre is the circle z(x) = exp(2 pi i x 6Y), so such a background is a pair (x_a, x_b) of angles that the run keeps, M^t x = x modulo 1, M the run's matrix on the counts, not both of them fifths (then z is SU(5)'s own centre and nothing is split).
Counted here by listing the solutions one by one; agy-exp's formula: tr M - c, c the number of solutions modulo 5. The hand of a state does not depend on x: T is the same and the longitude is a commutator.
    python3 more_backgrounds.py [N]"""
import importlib.util, pathlib, sys
from fractions import Fraction as Fr
import numpy as np
H = pathlib.Path(__file__).resolve().parent
s = importlib.util.spec_from_file_location("b2058_split_on_the_fibre", H / "split_on_the_fibre.py"); sf = importlib.util.module_from_spec(s); s.loader.exec_module(sf)
def solutions(ca, cb):
    """every (x_a, x_b) in (Q/Z)^2 with ca . x = x_a and cb . x = x_b"""
    K = np.array([ca, cb], dtype=object) - np.eye(2, dtype=object).astype(int); d = abs(int(K[0, 0] * K[1, 1] - K[0, 1] * K[1, 0])); adj = [[K[1, 1], -K[0, 1]], [-K[1, 0], K[0, 0]]]; out = set()
    for i in range(d):
        for j in range(d):
            x = tuple(Fr(int(adj[r][0] * i + adj[r][1] * j), d) % 1 for r in (0, 1)); out.add(x)
            if len(out) == d: return d, out
    return d, out
def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 11; rows = {}
    for n, w in sf.runs(N):
        if abs(abs(np.trace(sf.cp.lift(w))) - 2) > 1e-9: continue
        (_, ca), (_, cb) = sf.fibre_images(w); tr = int(ca[0] + cb[1]); d, X = solutions(ca, cb); assert d == tr == len(X) and tr % 4 == 0
        for x in X: assert all((int(c[0]) * x[0] + int(c[1]) * x[1] - y) % 1 == 0 for c, y in ((ca, x[0]), (cb, x[1])))
        split = [x for x in X if any((5 * y) % 1 for y in x)]; half = [x for x in split if all((2 * y) % 1 == 0 for y in x)]; c5 = sum(all((5 * y) % 1 == 0 for y in x) for x in X); assert len(half) == 3 and len(split) == tr - c5
        rows.setdefault(n, []).append(len(split))
    for n, v in sorted(rows.items()): print("size %2d: %2d unturned runs; backgrounds that leave S(U(3) x U(2)), for each choice of T: from %d to %d; the three parities among them on every run" % (n, len(v), min(v), max(v)))
if __name__ == "__main__":
    main()
