# the group F2 / <psi(x) = x>: what a flat SU(5) background with T in the centre can be, on small unturned runs (sympy coset enumeration)
import sys, time
from sympy.combinatorics.free_groups import free_group
from sympy.combinatorics.fp_groups import FpGroup
F, a, b = free_group("a, b")
def psi(word):
    x, y = a, b
    for m in word: x, y = {"L": (x, y * x), "R": (x * y, y), "P": (y, x)}[m]
    return x, y
for w in sys.argv[1:]:
    t = time.time(); x, y = psi(w); G = FpGroup(F, [x * a**-1, y * b**-1])
    try: n = G.order()
    except Exception as e: n = repr(e)[:60]
    ab = G.abelian_invariants() if hasattr(G, "abelian_invariants") else None
    print(w, "order", n, "abelian invariants", ab, "%.1f s" % (time.time() - t), flush=True)
