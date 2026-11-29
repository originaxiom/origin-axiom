"""Exterior algebra model of the chiral spinor: Fock occupation bit strings."""
from collections import Counter
from itertools import combinations
import sys

even = [s for s in range(32) if s.bit_count()%2 == 0]
counts = Counter()
for i in range(5):
    # A gamma insertion toggles bit i. Top-degree pairing requires the
    # other spinor's subset to be the complement of the result.
    for s in even:
        t = 31 ^ (s ^ (1<<i))
        assert t in even and t != s
        if s < t:
            counts[i, (s>>i)&1] += 1
assert set(counts.values()) == {4} and len(counts) == 10
weak = {3,4} if "--wrong-rank" not in sys.argv else {4}
kept = sum(v for (i,occupation),v in counts.items() if i in weak)
if kept != 16:
    print("FAIL doublet count");sys.exit(1)
# All ten coordinate 2-planes give the same cardinality. Only one
# equals the designated weak plane when the colour/weak split is fixed.
planes = list(combinations(range(5),2))
assert all(sum(v for (i,_),v in counts.items() if i in p)==kept for p in planes)
print("DECISIVE: 40 unordered support terms split into 16 retained and 24 removed")
print("DECISIVE: all ten coordinate two-planes retain sixteen; one is the specified weak plane")
