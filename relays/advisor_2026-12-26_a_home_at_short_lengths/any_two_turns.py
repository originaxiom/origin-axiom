"""Three whole families from two special points, whatever the turn does at each, in E8 (the advisor seat, 2026-12-26).

    python3 any_two_turns.py

What leaves SU(5) alone in E8 is another SU(5), and the tens carry its five, the fivebars its ten. So the turn is a at the one point and b at the other, two unitary five by five
matrices of determinant one, that need NOT commute; and a a = b b, since the turn done twice does one thing to a field and not two. The net number of tens and of fivebars at a point
hangs on the eigenvalues there alone. So it is enough to go through all pairs of spectra whose squares are the same: phases as whole numbers mod N. Whole families: as many tens as fivebars."""
import collections, itertools
def points(N):
    """squares of the spectrum -> the set of (net tens, net fivebars) that a point with such squares can leave"""
    hand = lambda p: {N//4: 1, 3*N//4: -1}.get(p % N, 0); out = collections.defaultdict(set)
    for h in itertools.combinations_with_replacement(range(N), 4):
        h = tuple(sorted(h + ((-sum(h)) % N,))); out[tuple(sorted(2*x % N for x in h))].add((sum(map(hand, h)), sum(hand(x + y) for x, y in itertools.combinations(h, 2))))
    return out
for N in (4, 8, 12, 16, 24, 40):
    P = points(N); both = {(s + t, u + v) for S in P.values() for s, u in S for t, v in S}                    # twice the net number
    whole = sorted({t for t, f in both if t == f}); three = sorted({(t/2, f/2) for t, f in both if abs(t) == 6})
    print("phases of order %2d: %5d squares; whole families from two points, net: %s; with three tens: (tens, fivebars) = %s" % (N, len(P), [x/2 for x in whole], three))
