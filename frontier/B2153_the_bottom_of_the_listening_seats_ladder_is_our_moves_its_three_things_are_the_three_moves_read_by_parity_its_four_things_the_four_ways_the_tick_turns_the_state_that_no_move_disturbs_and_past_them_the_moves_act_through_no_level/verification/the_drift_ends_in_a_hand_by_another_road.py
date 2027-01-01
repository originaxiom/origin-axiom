"""The web seat's A223 (relays/CHAT1_TO_CC_2027-01-01_A223_EVERY_LONG_HISTORY_HAS_A_HAND.md @ 2f2235c8c), its first table, made again by main by another
road.  The seat reads a state's closed word off a free product; here a state is told from its mirror image by Gauss's cycles of forms:
a matrix (a b; c d) of determinant one and trace beyond 2 or below -2 has the form c x^2 + (d - a) x y - b y^2; two such matrices with one trace are the same
closed history just when their forms lie in one cycle of reduced forms.  A state is its own mirror image when it is the same closed history as itself with
the two adds exchanged, or as itself read backwards.  The walk: L, R and their undoings, all four alike; every walk of n steps is taken, n to 10.
python3 the_drift_ends_in_a_hand_by_another_road.py [plant]     the plant leaves out the reading backwards, and must fail"""
import sys
from collections import defaultdict
from math import isqrt
PLANT = "plant" in sys.argv
mm = lambda A, B: (A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3], A[2]*B[0]+A[3]*B[2], A[2]*B[1]+A[3]*B[3])
inv = lambda m: (m[3], -m[1], -m[2], m[0]); neg = lambda m: tuple(-x for x in m)
L, R, E = (1, 1, 0, 1), (1, 0, 1, 1), (1, 0, 0, 1); STEPS = (L, R, inv(L), inv(R))
swap = lambda m: (m[3], m[2], m[1], m[0])                     # P m P: the two adds exchanged
def cycle(m):
    """the cycle of reduced forms of a matrix of trace beyond 2, as a frozen set; with the trace it names the closed history"""
    a, b, c, d = m; D = (a + d)**2 - 4; s = isqrt(D); assert D > 0 and s*s != D
    red = lambda A, B, C: 0 < B <= s and (B > s - 2*abs(A) if 2*abs(A) <= s else B >= 2*abs(A) - s)
    def rho(A, B, C):
        k = 2*abs(C)
        if abs(C) > s: r = (-B) % k; r = r - k if r > abs(C) else r
        else: r = s - ((s + B) % k)
        return C, r, (r*r - D)//(4*C)
    f = (c, d - a, -b); steps = 0
    while not red(*f):
        f = rho(*f); steps += 1; assert steps < 10**4, m
    out = [f]; g = rho(*f)
    while g != f:
        out.append(g); g = rho(*g); assert len(out) < 10**4, m
    return frozenset(out)
def kind(m):
    t = m[0] + m[3]
    if abs(t) <= 2: return "no length"
    p = m if t > 0 else neg(m); c = cycle(p)
    fw, bw = c == cycle(swap(p)), c == cycle(inv(p)); ONLY_FORWARDS[0] += fw and not bw
    same = fw if PLANT else (fw or bw)
    return ("symmetric" if same else "not symmetric") + (", no sign" if t > 0 else ", sign")
ONLY_FORWARDS = [0]
NAMES = ("no length", "not symmetric, no sign", "not symmetric, sign", "symmetric, no sign", "symmetric, sign")
WEB = {2: (0.75, 0, 0, 0.25, 0), 6: (0.59473, 0.10840, 0.01758, 0.25293, 0.02637), 8: (0.52191, 0.14185, 0.04712, 0.23492, 0.05420), 10: (0.45781, 0.16771, 0.08087, 0.21660, 0.07700)}
if __name__ == "__main__":
    ok = True; p = {E: 1}; memo = {}
    for n in range(1, 11):
        q = defaultdict(int)
        for m, v in p.items():
            for g in STEPS: q[mm(m, g)] += v
        p = q; k = defaultdict(int)
        for m, v in p.items():
            if m not in memo: memo[m] = kind(m)
            k[memo[m]] += v
        row = tuple(round(k[a]/4**n, 5) for a in NAMES)
        if n in WEB:
            ok &= row == WEB[n]; print("%2d steps: %s; the web seat's row: %s" % (n, "  ".join("%s %.5f" % (a, x) for a, x in zip(NAMES, row)), row == WEB[n]))
        if n == 2: two = sorted(m for m in p if abs(m[0] + m[3]) > 2); one = len({(m[0] + m[3], cycle(m)) for m in two}); ok &= one == 1; print("   after two steps the states with a length are %s: %d closed history, the same as L R: %s" % (two, one, cycle(two[0]) == cycle(mm(L, R))))
        if n % 2 == 1: ok &= k["symmetric, no sign"] + k["symmetric, sign"] == 0
    print("states met, to ten steps, that are their own image with the adds exchanged and not when read backwards: %d (the shortest such word has twelve letters)" % ONLY_FORWARDS[0])
    print("after an odd number of steps no state is its own mirror image: True" if ok else "NOT SO"); sys.exit(0 if ok else 1)
