"""K14 (a). The rule of B2102 by its own definition, for one to four letters; the kinds, where the middle is; what a choice does to them; and for two letters, whether the kinds are the signs that the letters
can carry, move by move. Exact. No data.    python3 kinds.py [planted]"""
import itertools, sys
PLANT = len(sys.argv) > 1
def mend(w):
    """the shortest row that begins with w and reads the same both ways: written out, no short cut"""
    for i in range(len(w) + 1):
        if w[i:] == w[i:][::-1]: return w + w[:i][::-1]
def write(c):
    w = ''
    for x in c: w = mend(w + x)
    return w
def kind(w): return w[len(w)//2] if len(w) % 2 else '-'
ok = True
for n, deep in ((1, 12), (2, 10), (3, 6), (4, 5)):
    A = 'abcd'[:n]; rows = [c for k in range(deep + 1) for c in itertools.product(A, repeat=k)]; W = {c: write(c) for c in rows}; assert all(w == w[::-1] for w in W.values())
    seen = {kind(w) for w in W.values()}; classes = {tuple(w.count(x) % 2 for x in A) for w in W.values()}; act = {}
    for c in rows:
        if len(c) < deep:
            for x in A: act.setdefault((x, kind(W[(x,) + c])), set()).add(kind(W[c]))                     # a choice put before all others; read from what comes out to what went in
    one = all(len(v) == 1 for v in act.values()); perm = {x: {k: next(iter(act[x, k])) for k in sorted(seen) if (x, k) in act} for x in A} if one else None
    good = one and all(perm[x][k] == ({x: '-', '-': x}.get(k, k)) for x in A for k in seen); ok &= good and len(seen) == n + 1 == len(classes)
    print('%d letters, %5d rows of choices: kinds %d, classes of odd and even that are written %d of %d; a choice of x exchanges "on x" and "between" and leaves the others: %s' % (n, len(rows), len(seen), len(classes), 2**n, good))
# two letters: the ring of what is written with ab beside it; the sign on the letters that this ring does not hear
S = [(1, 0), (0, 1), (1, 1)]; hears = lambda s, w: (s[0]*w.count('a') + s[1]*w.count('b')) % 2; name = {}; same = True
for k in range(11):
    for c in itertools.product('ab', repeat=k):
        w = write(c); q = [s for s in S if not hears(s, w + ('ab' if not PLANT else 'a'))]
        if len(q) != 1: same = False; continue
        name.setdefault(kind(w), set()).add(q[0])
same &= all(len(v) == 1 for v in name.values()) and len(set().union(*name.values())) == 3
def move(x, s): return (s[0], (s[0] + s[1]) % 2) if x == 'a' else ((s[0] + s[1]) % 2, s[1])                   # the sign s after x is written before every other letter: s o x( ), x( ) taking the other letter y to x y
if same:
    N = {k: next(iter(v)) for k, v in name.items()}; swap = lambda x, k: {x: '-', '-': x}.get(k, k); go = all(move(x, N[swap(x, k)]) == N[k] and move(x, N[k]) == N[swap(x, k)] for x in 'ab' for k in N); same &= go
    print('two letters: the kind names the one sign that the ring does not hear, (on a, on b) = %s, and the moves do the same to both: %s' % (N, go))
print('kinds and signs, by the number of letters: %s; the same number for two letters alone' % ', '.join('%d and %d' % (n + 1, 2**n - 1) for n in (1, 2, 3, 4)))
print('DECISIVE: the rule has n + 1 kinds on n letters, and for two letters they are the three signs: %s' % ('yes' if ok and same else 'NO')); sys.exit(0 if ok and same else 1)
