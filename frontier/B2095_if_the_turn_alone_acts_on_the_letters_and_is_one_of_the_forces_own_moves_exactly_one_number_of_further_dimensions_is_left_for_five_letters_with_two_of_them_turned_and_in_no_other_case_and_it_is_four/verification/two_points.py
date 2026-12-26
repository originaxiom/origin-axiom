"""If something else runs along a closed odd history, the turn does different things at its two special points: at the first it takes the letters of A over, at the second those of B.
What stands, three times: an even number of letters, even in A and in B, of the one hand; an odd number, odd in A and in B, of the other.  What is even at one and odd at the other has no net hand.
In how many numbers of further dimensions has nothing an anomaly?  The turn is one of the force's own moves at both points (A and B even in number); up to the names of the letters and the order of the points.   python3 two_points.py"""
import itertools, random
from one_number import charges, claim
def matter(N, A, B):
    out = []
    for k in range(N + 1):
        for s in itertools.combinations(range(N), k):
            a, b = sum(i in A for i in s) % 2, sum(i in B for i in s) % 2
            if a == b == k % 2: out.append((s, -1 if a else 1))
    return out
def dimensions(m, xs, most):
    out = []
    for D in range(2, most + 1, 2):
        if all(sum(h*sum(x[i] for i in s)**d for s, h in m) == 0 for x in xs for d in range(D//2 + 1, -1, -2)): out.append(D)
    return out
def cases(N, xs):
    for both in range(N + 1):
        for a in range(N - both + 1):
            for b in range(a, N - both - a + 1):
                A, B = set(range(both + a)), set(range(both)) | set(range(both + a, both + a + b))
                if len(A) % 2 == 0 == len(B) % 2: yield (both, a, b), matter(N, A, B)
if __name__ == '__main__':
    rng = random.Random(3); print('letters; turned at both points, at the first alone, at the second alone; the numbers of further dimensions; kinds that stand, each three times')
    for N in range(3, 9):
        xs = [charges(N, rng) for _ in range(2)]; most = 2*N + 2; same = 0
        for (both, a, b), m in cases(N, xs):
            if not any(0 < len(s) < N for s, _ in m): continue
            r = dimensions(m, xs, most)
            if not a + b: assert claim(N, both) is None or len(r) == claim(N, both), (N, both, r); same += 1
            if len(r) == 1: print('  %d; %d, %d, %d; %d; %d%s' % (N, both, a, b, r[0], len(m), '   nothing else runs along' if not a + b else ''))
            if N == 5 and a + b: assert 4 not in r                    # with five letters in four dimensions nothing else can run along
