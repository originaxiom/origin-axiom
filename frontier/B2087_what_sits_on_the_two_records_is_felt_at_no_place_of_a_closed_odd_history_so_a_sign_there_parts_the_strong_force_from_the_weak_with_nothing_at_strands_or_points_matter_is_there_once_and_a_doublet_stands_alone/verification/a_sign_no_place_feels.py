"""A sign on the two records of a closed odd history with no axis (T T = 1).  For every run of adds L and swaps P with an odd number of P, up to a length: the loop l round both records goes to its opposite under T, so the
two special points are those of T and of T l; a sign c that the run keeps is 1 on l; the first cohomology of the closed space, with the sign and without; and what T does to the one class.   python3 ... [length]"""
import itertools, sys
from fractions import Fraction
A, B = (1,), (2,)
inv = lambda w: tuple(-x for x in reversed(w))
def red(w):
    out = []
    for x in w: out.pop() if out and out[-1] == -x else out.append(x)
    return tuple(out)
def sub(w, im): return red([y for x in w for y in (im[x - 1] if x > 0 else inv(im[-x - 1]))])
MOVE = {'L': (A, red(B + A)), 'P': (B, A)}                                       # both keep l = a b a^-1 b^-1, P turned round
def run(word):
    im = (A, B)
    for c in word: im = tuple(sub(w, MOVE[c]) for w in im)                       # the images of a and b under the whole run
    return im
ELL = (1, 2, -1, -2)
def fox(w, c):
    """derivatives of a word by a and by b, valued with the sign c"""
    d, s = [0, 0], 1
    for x in w:
        i = abs(x) - 1
        if x > 0: d[i] += s; s *= c[i]
        else: s *= c[i]; d[i] -= s
    return d
def rank(M):
    M = [[Fraction(x) for x in r] for r in M]; r = 0
    for j in range(len(M[0]) if M else 0):
        p = next((i for i in range(r, len(M)) if M[i][j]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; M[r] = [x/M[r][j] for x in M[r]]
        M = [row if i == r else [a - row[j]*b for a, b in zip(row, M[r])] for i, row in enumerate(M)]; r += 1
    return r
def signs(im): 
    val = lambda w, c: (-1)**sum(abs(x) - 1 in [i for i in (0, 1) if c[i] < 0] for x in w)
    return [c for c in itertools.product((1, -1), repeat=2) if all(val(im[i], c) == c[i] for i in (0, 1))], val
def look(word):
    im = run(word); im2 = tuple(sub(w, im) for w in im); trace = sum((1 if x > 0 else -1) for x in im[0] if abs(x) == 1) + sum((1 if x > 0 else -1) for x in im[1] if abs(x) == 2)
    assert sub(ELL, im) == inv(ELL); cs, val = signs(im); out = {}
    for c in cs:
        assert val(ELL, c) == 1; rel = [fox(red(im2[0] + (-1,)), c), fox(red(im2[1] + (-2,)), c)]; z = 2 - rank(rel); b = 0 if c == (1, 1) else 1; t = None
        if z - b == 1:                                                              # the one class: its value on l decides it, since a coboundary is nothing there; T takes l to its opposite
            M = rel; v = next(v for v in ((1, 0), (0, 1), (-rel[0][1], rel[0][0]), (-rel[1][1], rel[1][0])) if any(v) and all(r[0]*v[0] + r[1]*v[1] == 0 for r in M) and sum(x*y for x, y in zip(fox(ELL, c), v))) 
            z_ = lambda w: sum(x*y for x, y in zip(fox(w, c), v)); t = Fraction(z_(sub(ELL, im)), z_(ELL))
        out[c] = (z - b, t)
    return trace, out
if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 9; n = room = 0; bad = []; kinds = {}
    for k in range(1, N + 1):
        for w in itertools.product('LP', repeat=k):
            w = ''.join(w)
            if w.count('P') % 2 == 0 or 'PP' in w + w[0] or w != min(w[i:] + w[:i] for i in range(k)): continue
            t, o = look(w)
            if t == 0: continue
            n += 1; kinds[t % 2, len(o)] = kinds.get((t % 2, len(o)), 0) + 1
            for c, (h, s) in o.items():
                if (c == (1, 1)) != (h == 0) or (c != (1, 1) and (h, s) != (1, -1)): bad.append((w, t, c, h, s))
    print('closed odd histories up to %d letters: %d; trace odd or even, and how many signs they keep (the empty one with them): %s' % (N, n, kinds))
    print('on each of them the loop round both records goes to its opposite, and every sign is 1 on it; first cohomology: none without a sign, just one with one, and T turns it round. Exceptions:', bad or 'none')
    print('three ticks:', look('LPLPLP')); sys.exit(1 if bad else 0)
