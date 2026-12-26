"""Known (Crofton; Bonahon), made again by counting: take every ring of l and r whose act has a trace of at most X, and count how often all of them together cross a given one.
Divided by its size and theirs, 2 log(stretch), is it the same number for all?   python3 counted.py X [X ...]"""
import sys
from collections import Counter
from math import log, pi
G = {'l': ((1, 1), (0, 1)), 'r': ((1, 0), (1, 1))}
mul = lambda A, B: tuple(tuple(sum(A[i][k]*B[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))
def act(w):
    M = ((1, 0), (0, 1))
    for c in w: M = mul(M, G[c])
    return M
def size(w): t = act(w); t = t[0][0] + t[1][1]; return 2*log((t + (t*t - 4)**.5)/2)
back = lambda w: ''.join({'l': 'r', 'r': 'l'}[c] for c in reversed(w))                     # the same ring, read against its direction
def rings(X):
    """all rings with both letters whose act has a trace of at most X, none of them a shorter one done again; each written so that it begins with l and ends with r"""
    out = set(); stack = [('l', G['l'])]
    while stack:
        w, M = stack.pop()
        for c in 'lr':
            N = mul(M, G[c]); v = w + c
            if N[0][0] + N[1][1] + (N[1][0] if c == 'l' else 0) <= X and len(v) <= X: stack.append((v, N))      # any end that is still to come has an r in it
            if c == 'r' and N[0][0] + N[1][1] <= X and v == min(v[i:] + v[:i] for i in range(len(v))) and all(v != v[i:] + v[:i] for i in range(1, len(v))): out.add(v)
    return sorted(out)
def crossed(who, R, longest=60):
    """how often all rings of R together cross each ring of who: wherever the one reads a W b and the other b W a"""
    seen = Counter()
    for y in R:
        for z in (y, back(y)):
            d = z*(longest//len(z) + 2)
            for i in range(len(z)):
                for n in range(2, longest):
                    if d[i] != d[i + n - 1]: seen[d[i:i + n]] += 1
    out = {}
    for x in who: d = x*(longest//len(x) + 2); out[x] = sum(seen[d[i + n - 1] + d[i + 1:i + n - 1] + d[i]] for i in range(len(x)) for n in range(2, longest) if d[i] != d[i + n - 1])
    return out
WHO = ['lr', 'llr', 'lllr', 'llrr', 'llllr', 'lllrr', 'llrlr']
if __name__ == '__main__':
    for X in map(int, sys.argv[1:] or ['45']):
        R = rings(X); c = crossed(WHO, R); all_ = sum(map(size, R)); print('trace at most %d: %d rings' % (X, len(R)), '; crossed:', ' '.join('%s %d' % (w, c[w]) for w in WHO)); print('   for its size and theirs:', ' '.join('%.4f' % (c[w]/size(w)/all_) for w in WHO), ' ; 6/pi^2 = %.4f' % (6/pi**2), flush=True)
