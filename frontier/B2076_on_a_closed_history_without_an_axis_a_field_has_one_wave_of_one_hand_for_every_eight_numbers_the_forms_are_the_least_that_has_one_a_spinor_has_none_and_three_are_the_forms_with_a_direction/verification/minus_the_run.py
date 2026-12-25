"""sm3's fact (M37), again by main's own lines: for a run with an odd number of swaps -H is, up to a change of frame, the run read backwards and undone. By hand: 1/H = -adj H = -(1/J) H^T J, J = (0, 1; -1, 0), and H^T = P (H read backwards) P.
And why a spinor finds no home on the space read up to the half-turn even with a phase (agy-exp, M111): going once along a strand whose period is odd, the run turns space over and keeps the strand's direction, so it mirrors the plane across it;
a half-turn on spin, exp(i pi s3/2), becomes its own negative, and a phase does not. Exact. No data."""
import itertools
mul = lambda A, B: tuple(tuple(sum(A[i][k]*B[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1)); L, P, J, one = ((1, 1), (0, 1)), ((0, 1), (1, 0)), ((0, 1), (-1, 0)), ((1, 0), (0, 1)); neg = lambda A: tuple(tuple(-x for x in r) for r in A); Ji = neg(J)
def inv(A): (a, b), (c, d) = A; e = a*d - b*c; assert abs(e) == 1; return ((d*e, -b*e), (-c*e, a*e))
def run(w):
    M = one
    for c in w: M = mul(M, L if c == 'L' else P)
    return M
n = ok = 0
for k in range(2, 13):
    for w in itertools.product('LP', repeat=k):
        if w.count('P') % 2 == 1 and 'L' in w: H, B = run(w), run(w[::-1]); n += 1; F = mul(Ji, P); ok += mul(mul(F, inv(B)), inv(F)) == neg(H)
print('-H is 1/(H read backwards) in the frame (1/J) P: on', ok, 'of', n, 'words of up to twelve letters with an odd number of swaps')
s3, s1 = ((1, 0), (0, -1)), ((0, 1), (1, 0)); half = tuple(tuple(1j*x for x in r) for r in s3); mirrored = mul(mul(s1, half), s1); print('the half-turn on spin, mirrored in the plane across the strand, is its own negative:', mirrored == tuple(tuple(-x for x in r) for r in half), '; done twice it is', mul(half, half)[0][0].real)
def orbits(w):
    """how the run moves the three strands (the parities that are not nothing)"""
    M = run(w); V = [(1, 0), (0, 1), (1, 1)]; go = {v: tuple((M[i][0]*v[0] + M[i][1]*v[1]) % 2 for i in (0, 1)) for v in V}; seen, out = set(), []
    for v in V:
        k = 0
        while v not in seen: seen.add(v); v = go[v]; k += 1
        if k: out.append(k)
    return tuple(sorted(out))
kinds = {}
for k in range(2, 11):
    for w in itertools.product('LP', repeat=k):
        if w.count('P') % 2 == 1 and 'L' in w: o = orbits(w); kinds[o] = kinds.get(o, 0) + 1
print('periods of the three strands under odd runs:', kinds, '; one of them is always odd, since three is:', all(any(x % 2 for x in o) for o in kinds))
