"""What stands if nothing is chosen?  Two records a, b, a run of adds (L: b to b a), their undoing (l) and swaps (P), and a turn T with T x T^-1 = f(x) that done twice is nothing.  No space, no direction, no letters.
A label is a phase on each record that the run leaves as it is.  For each label: what is constant, and what is a step, told by its values on a and b, up to a trivial one; and what T does to it.  Whole numbers modulo a prime.   python3 labels.py"""
import itertools
from collections import Counter
MOVES = {'L': {1: (1,), 2: (2, 1)}, 'l': {1: (1,), 2: (2, -1)}, 'P': {1: (2,), 2: (1,)}}
def red(w):
    o = []
    for c in w: o.pop() if o and o[-1] == -c else o.append(c)
    return tuple(o)
def into(f, w): return red(tuple(d for c in w for d in (f[c] if c > 0 else tuple(-x for x in reversed(f[-c])))))
def run(s):
    f = {1: (1,), 2: (2,)}
    for m in s: f = {i: into(f, MOVES[m][i]) for i in (1, 2)}
    return f
def matrix(f): return [[f[j].count(i) - f[j].count(-i) for j in (1, 2)] for i in (1, 2)]
def prime(t):
    """a prime p with t dividing p - 1, and a t-th root of one that is no smaller root"""
    p = 100*t + 1
    while any(p % q == 0 for q in range(2, int(p**.5) + 1)): p += t
    for g in range(2, p):
        z = pow(g, (p - 1)//t, p)
        if all(pow(z, d, p) != 1 for d in range(1, t)): return p, z
def fox(w, c, p):
    """differences of a word by a and by b, with the records put to c"""
    s, o = 1, [0, 0]
    for q in w:
        i = abs(q) - 1
        if q > 0: o[i] += s; s = s*c[i] % p
        else: s = s*pow(c[i], -1, p) % p; o[i] -= s
    return [x % p for x in o], s
def labels(s):
    """for a run of trace t, not nothing: [(label is empty, constants, steps, what T does to the step)]"""
    f = run(s); H = matrix(f); t = abs(H[0][0] + H[1][1]); p, z = prime(t); out = []
    for i, j in itertools.product(range(t), repeat=2):
        c = (pow(z, i, p), pow(z, j, p)); ims = [fox(f[k], c, p) for k in (1, 2)]
        if any(ims[k][1] != c[k] for k in (0, 1)): continue
        T = [r[0] for r in ims]; T2 = [[sum(T[r][k]*T[k][s] for k in (0, 1)) % p for s in (0, 1)] for r in (0, 1)]; K = [[(T2[r][s] - (r == s)) % p for s in (0, 1)] for r in (0, 1)]
        rank = 0 if not any(map(any, K)) else 1 if (K[0][0]*K[1][1] - K[0][1]*K[1][0]) % p == 0 else 2; empty = c == (1, 1); steps = 2 - rank - (not empty)
        tr = (T[0][0] + T[1][1]) % p; does = None if not steps else ((tr - (not empty)) % p); out.append((empty, int(empty), steps, does if does is None or does < p//2 else does - p))          # a trivial step is left by T: take its one from the trace
    return t, out
def histories(most, letters='LlP'):
    for k in range(1, most + 1):
        for s in map(''.join, itertools.product(letters, repeat=k)):
            c = s + s[0]
            if s.count('P') % 2 and not any(x in c for x in ('PP', 'Ll', 'lL')) and s == min(s[i:] + s[:i] for i in range(k)): yield s
if __name__ == '__main__':
    n = off = zero = 0; three = None
    for s in histories(8):
        H = matrix(run(s))
        if H[0][0] + H[1][1] == 0: zero += 1; continue
        t, r = labels(s); n += 1; off += len(r) != t or Counter(r) != Counter({(True, 1, 0, None): 1, (False, 0, 1, -1): t - 1})
    print('odd histories of up to eight moves, undoing allowed: %d of a trace that is not nothing, %d against: as many labels as the trace; one constant for the empty one, and for every other one step, which T takes to its opposite; %d of trace nothing left out' % (n, off, zero))
    f = run('LPLPLP'); t, r = labels('LPLPLP'); print('three ticks: %d labels, one constant and %d steps; the single tick takes the three signs in a ring: %s' % (t, sum(x[2] for x in r), [tuple((-1)**(sum(e[abs(c) - 1] for c in run('LP')[k]) % 2) for k in (1, 2)) for e in ((1, 0), (0, 1), (1, 1))]))
    print('how many stand:', {s: labels(s)[0] for s in ('LP', 'LLP', 'LLLP', 'LPLPLP', 'LLLLP', 'LLLLLP', 'LPLPLLP')})
