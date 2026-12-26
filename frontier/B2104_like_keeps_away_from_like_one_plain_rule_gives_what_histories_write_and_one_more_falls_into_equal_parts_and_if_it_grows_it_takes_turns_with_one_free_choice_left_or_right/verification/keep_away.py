"""Like keeps away from like.  A ring of n places, q of them taken; every taken place keeps away from every other by a rule that fades evenly (convex), counted round and round.
1. Where do they stand?  By going through every arrangement, for three rules; beside it the ring that a history writes.   2. One more is put in: what is there then?   python3 keep_away.py"""
import itertools, math
from math import gcd
RULES = {'1/d': lambda d: 1/d, '1/d^6': lambda d: d**-6.0, 'e^-d': lambda d: math.exp(-d)}
def even(n, q):
    """the ring of n places that a history writes with q of them taken (b): the letters spread as evenly as can be; gone round more than once if n and q have a factor in common"""
    return ''.join('b' if (i*q) % n < q else 'a' for i in range(n))
def ring(w): return min(w[i:] + w[:i] for i in range(len(w)))
def written(n, q):
    """the same ring made by the two moves alone: from the two letters down to one another by adds"""
    g = gcd(n, q); x, y = (n - q)//g, q//g; u, v = 'a', 'b'; todo = []
    while x and y and (x, y) != (1, 1): todo.append('a' if x > y else 'b'); x, y = (x - y, y) if x > y else (x, y - x)
    w = 'ab' if x and y else ('a' if x else 'b')
    for c in reversed(todo): w = ''.join(l if l == c else c + l for l in w)
    return w*g
def cost(P, n, f, rounds=8):
    P = sorted(P); q = len(P); return sum(f((P[(i + k) % q] - P[i]) + n*((i + k)//q)) for i in range(q) for k in range(1, q*rounds))
def best(n, q, f):
    low, out = None, set()
    for c in itertools.combinations(range(1, n), q - 1):
        P = (0,) + c; e = cost(P, n, f)
        if low is None or e < low - 1e-11*abs(low): low, out = e, set()
        if e < low + 1e-11*abs(low): out.add(ring(''.join('b' if i in P else 'a' for i in range(n))))
    return out
def gaps(w):
    i = w.index('b'); return [len(x) + 1 for x in (w[i:] + w[:i]).split('b')[1:]]
def neighbour(p, s):
    """the fraction p'/s' above p/s with p' s - p s' = 1 and s' at most s"""
    return next((x, y) for y in range(1, s + 1) for x in [(1 + p*y)//s] if x*s - p*y == 1)
def main():
    for name, f in RULES.items():
        seen = [(n, q) for n in range(2, 13) for q in range(1, n)]; print('keeping away as %-6s: %d rings of up to 12 places, every arrangement gone through; not as a history writes them: %d' % (name, len(seen), sum(best(n, q, f) != {ring(written(n, q))} for n, q in seen)))
    bad = seen = 0
    for s in range(2, 9):
        for p in range(1, s):
            if gcd(p, s) != 1: continue
            x, y = neighbour(p, s)
            for N in range(y + 2, y + 9):
                k = N - y; pieces = even(k + s, s); row = ''.join(even(s, p) if c == 'a' else even(y, x) for c in pieces); seen += 1; bad += ring(row) != ring(written(s*N, p*N + 1)) or pieces.count('b') != s
    print('one more on a row that has p taken in every s places, all p and s up to 8, rows of several lengths:', seen, '; made of just s pieces of the next kind, spread as evenly as can be among the old ones: exceptions', bad)
    for n, q in ((30, 10), (30, 11), (35, 14), (35, 15)): print('%d places, %d taken: %s, steps %s' % (n, q, even(n, q), ' '.join(map(str, gaps(even(n, q))))))
if __name__ == '__main__': main()
