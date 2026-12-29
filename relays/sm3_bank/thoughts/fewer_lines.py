"""Two small counts for the pass through the fourteen lines (EXPECT_FEWER_LINES).
python3 fewer_lines.py [--control]       the control does not ask that the sums vanish"""
import sys
from itertools import combinations, combinations_with_replacement
from math import comb

CONTROL = "--control" in sys.argv[1:]


def sums(N, k):
    """what the products of k of N letters give to the sum of the force's own three, in units of one letter"""
    return sum((-1)**i*comb(N, k-1-i)*(i+1)**2 for i in range(k))


assert [sums(5, k) for k in range(6)] == [0, 1, 1, -1, -1, 0]
print("1. five letters: which products may matter hold, each once, with no product beside its opposite, a charge, and sums that vanish?")
pas = []
for r in range(1, 5):
    for c in combinations(range(1, 5), r):                # products of 1 to 4 letters; 0 and 5 have no charge and no say
        if any(5-k in c for k in c):
            continue
        if CONTROL or sum(sums(5, k) for k in c) == 0:
            pas.append(c)
print("   products of", pas, "letters")
halves = [(1, 3), (2, 4)]
ok = pas == halves
print("   only the odd ones and the even ones, but for the neutral state:", ok)

print("2. which labels give three families? a label of the spin j gives j + 1/2 (sorts j + 1/2, light for every law)")
ways = []
for n in range(1, 5):
    for js in combinations_with_replacement((1, 3, 5, 7), n):           # twice the spins
        if sum((j+1)//2 for j in js) == 3:
            ways.append(" and ".join("%d/2" % j for j in js))
print("  ", ways)
ok &= ways == ["5/2", "1/2 and 3/2", "1/2 and 1/2 and 1/2"]


def net(two_j):
    """light waves by sorts: matter has the space spin 1/2 with the label; sort s: spins s, s+2, .. against s+1, s+3, ..; s waves of the sort s"""
    W = [(two_j-1)//2, (two_j+1)//2]
    return {s: s*sum((1 if (w-s) % 2 == 0 else -1) for w in W if w >= s) for s in range(1, 6)}


for j in (1, 3, 5):
    n = {s: x for s, x in net(j).items() if x}
    print("   label %d/2: waves by sort" % j, n)
    ok &= n == {(j+1)//2: (j+1)//2}
print("3. three waves of the sort 3 with three others and the step: the one way to join changes its sign with 3 + 3 - 1 = %d: %s" % (5, "odd, so the table is the same in d and e" if 5 % 2 else "even"))
sys.exit(0 if ok else 1)
