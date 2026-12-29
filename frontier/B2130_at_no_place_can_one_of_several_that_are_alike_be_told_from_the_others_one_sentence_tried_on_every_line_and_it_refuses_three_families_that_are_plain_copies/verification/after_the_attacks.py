"""B2130 and B2128 after sm3's M102 and M103 and agy-002's audit: main's own look at what they say.  Whole numbers and ranks over a prime.   python3 after_the_attacks.py"""
import itertools, random
from fractions import Fraction as Q
EVEN = {0: 1, 2: 10, 4: 5}
def phase(c): return sum(m * (k + c) for k, m in EVEN.items()), sum(m * (k + c)**3 for k, m in EVEN.items()), sum(m * (k + c) * i for (k, m), i in zip(((0, 1), (2, 1), (4, 1)), (0, 3, 1)))
def rank(M, p=10007):
    M = [r[:] for r in M]; r = 0
    for c in range(len(M[0])):
        k = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if k is None: continue
        M[r], M[k] = M[k], M[r]; inv = pow(M[r][c], -1, p); M[r] = [x * inv % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]: M[i] = [(x - M[i][c] * y) % p for x, y in zip(M[i], M[r])]
        r += 1
    return r
def left(plus, minus, seed=1):
    """as many light waves of either hand, plus of them kept by the mirror and minus turned over; the other hand has the signs the other way; a term may join only what the mirror lets it"""
    rnd = random.Random(seed); s = [1] * plus + [-1] * minus; M = [[rnd.randrange(1, 10007) if a != b else 0 for b in s] for a in s]; return len(s) - rank(M)
def big(n, twice):
    """states of n of Green's letters of order `twice`: the module of the turnings of 2 n + 1 with all weights twice/2 (Weyl's formula)"""
    rho = [Q(2 * (n - i) - 1, 2) for i in range(n)]; lam = [Q(twice, 2) + r for r in rho]; out = Q(1)
    for i in range(n):
        out *= lam[i] / rho[i]
        for j in range(i + 1, n): out *= (lam[i]**2 - lam[j]**2) / (rho[i]**2 - rho[j]**2)
    return int(out)
if __name__ == "__main__":
    print("1. the common phase of five letters, the state without letters with the charge c: first power, third, once beside the force:", {str(c): tuple(map(str, phase(c))) for c in (Q(0), Q(-1), Q(-5, 2), Q(-4))}, "; all three nothing for c =", [str(c) for c in (Q(k, 6) for k in range(-60, 61)) if phase(c) == (0, 0, 0)])
    print("2. all turnings of three things alike in every state of one family of sixteen: the third power is 16 times that of one three, for copies as for a label that the turn leaves alike at the points:", 16 * (1 + 1 - 8), "for 1, 1, -2; at each of two like points half of it")
    print("3. an even history that is its own mirror: pairs of both hands that no term can make heavy, for waves (kept, turned over):", {(a, b): left(a, b) for a, b in ((3, 0), (4, 1), (5, 2), (8, 5), (2, 2))})
    print("4. letters of Green's kind, five of them: order one %d states, order two %d, order three %d" % (big(5, 1), big(5, 2), big(5, 3)))
