"""Three kinds on a ring, every place taken by one of them.  Each kind keeps away from its like.
1. Which amounts let every kind stand as evenly as if it were alone?  All rings of up to 15 places, built place by place.   2. Which steady beats fit together?   python3 three_kinds.py"""
from collections import defaultdict
from math import gcd, lcm
def rings(n, k):
    """all rings of n places with k kinds, every kind evenly: two pieces of one length never differ by more than one in how often a kind comes"""
    P = [[0]*k]; w = []; found = set(); lo = [[10**9]*k for _ in range(n + 1)]; hi = [[-1]*k for _ in range(n + 1)]
    def put(c):
        w.append(c); q = P[-1][:]; q[c] += 1; P.append(q); m = len(w); undo = []
        for l in range(1, m + 1):
            r = P[m - l]
            for a in range(k):
                v = q[a] - r[a]
                if v < lo[l][a]: undo.append((lo, l, a, lo[l][a])); lo[l][a] = v
                if v > hi[l][a]: undo.append((hi, l, a, hi[l][a])); hi[l][a] = v
                if hi[l][a] - lo[l][a] > 1: return False, undo
        return True, undo
    def even_ring():
        d = w + w
        for a in range(k):
            pre = [0]
            for c in d: pre.append(pre[-1] + (c == a))
            if any(max(s) - min(s) > 1 for s in ([pre[i + l] - pre[i] for i in range(n)] for l in range(1, n))): return False
        return True
    def go(top):
        if len(w) == n:
            if top == k and even_ring(): found.add(min(tuple(w[i:] + w[:i]) for i in range(n)))
            return
        for c in range(min(top + 1, k)):
            good, u = put(c)
            if good: go(max(top, c + 1))
            for T, l, a, v in reversed(u): T[l][a] = v
            w.pop(); P.pop()
    go(0); return found
def amounts(k, top):
    out = defaultdict(set)
    for n in range(k, top + 1):
        for r in rings(n, k): out[tuple(sorted((r.count(c) for c in range(k)), reverse=True))].add(r)
    return out
def same_names(R):
    """the rings with the commonest kind called a, the next b"""
    out = set()
    for r in R: o = sorted(set(r), key=lambda c: -r.count(c)); w = ''.join('abcd'[o.index(c)] for c in r); out.add(min(w[i:] + w[:i] for i in range(len(w))))
    return sorted(out)
def beats(k, most):
    """all sets of k steady beats that take every place just once: the first empty place is filled each time"""
    out = set()
    def go(left, B):
        if left == 0:
            if all(sum((x - s) % b == 0 for s, b in B) == 1 for x in range(lcm(*[b for _, b in B]))): out.add(tuple(sorted(b for _, b in B)))
            return
        x = next((x for x in range(200) if not any((x - s) % b == 0 for s, b in B)), None)
        if x is None: return
        for b in range(1, most + 1):
            if all((x - s) % gcd(b, c) for s, c in B): go(left - 1, B + [(x, b)])
    go(k, []); return sorted(out)
def main(top=15):
    for k in (2, 3, 4): A = amounts(k, top); D = sorted((a for a in A if len(set(a)) == k), key=sum); print(k, 'kinds, rings of up to', top, 'places: sets of amounts', len(A), ', with no two alike', len(D), D if k > 2 else D[:9])
    print('the ring of 4, 2 and 1, the commonest named a:', same_names(amounts(3, 7)[(4, 2, 1)]))
    for k, m in ((2, 40), (3, 40), (4, 26), (5, 17)): B = beats(k, m); print(k, 'kinds at steady beats, every place taken just once:', B, '; the slowest has a partner:', all(b[-1] == b[-2] for b in B))
if __name__ == '__main__': main()
