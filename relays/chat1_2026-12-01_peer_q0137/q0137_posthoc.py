"""Post hoc, after q0137_check.py's run 1 (written after its output was read): which degenerate (v_1, v_2) give the
trivial pair's K_128 = 24 and which 32, by the line they span and whether its direction is a square in F_25. Not a
condition; nothing here is decisive."""
import importlib.util
import pathlib
import sys
from collections import Counter

here = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("q0137_check", here / "q0137_check.py")
sys.argv = ["q0137_check.py"]
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
B = set(C.bases())
G, idx, pairs, pdata, rel = C.pair_data()
triv = [p for p in pairs if pdata[p]["order"] == 1][0]
squares = set(C.fmul(x, x) for x in C.ELEMS if x != (0, 0))
tally = Counter()
for v1 in C.ELEMS:
    for v2 in C.ELEMS:
        if (v1, v2) in B or (v1, v2) == ((0, 0), (0, 0)):
            continue
        _, c64, _ = C.lattice_data(v1, v2)
        Ks = sorted(set(sum(C.k128(c64, pdata[triv]["dbl"], al).values()) for al in C.ALPHAS))
        v = v1 if v1 != (0, 0) else v2
        kind = "v_1 = 0" if v1 == (0, 0) else ("v_2 = 0" if v2 == (0, 0) else "both nonzero")
        tally[(kind, "direction a square" if v in squares else "direction a non-square", tuple(Ks),
               c64.get((0, 0), 0))] += 1
for k, n in sorted(tally.items()):
    print("%s, %s: K_128 %s, (0, 0) %d times among the 64: %d lattices" % (k[0], k[1], k[2], k[3], n))
