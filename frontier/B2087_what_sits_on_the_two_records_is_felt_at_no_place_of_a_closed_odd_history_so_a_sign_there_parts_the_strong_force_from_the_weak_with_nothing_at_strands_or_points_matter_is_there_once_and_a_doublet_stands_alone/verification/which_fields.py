"""B2087, section 1: the commuting fields that part the five into three and two and sit on the records alone, for every closed odd history (agy-exp's statement, M123, made again).  The run keeps the characters of coker(H - 1), H the run's
matrix, a group of |t| elements, t the trace.  Such a field is (p, p, p, q, q) with p^3 q^2 = 1, p not q; with r = 1/(p q) it is p = r^2, q = r^-3, and p = q just if r^5 = 1.  So there is one just if the group's exponent does not divide
five.  Without a sign or a phase on it the doublet (q) or the triplet (p) of a function in the five is the same everywhere; with one it has no wave; a step has one just where a function has none.   python3 which_fields.py [length]"""
import itertools, math, sys
from a_sign_no_place_feels import run
def group(im):
    H = [[sum((x > 0) - (x < 0) for x in w if abs(x) == g) for w in im] for g in (1, 2)]; a, b, c, d = H[0][0] - 1, H[0][1], H[1][0], H[1][1] - 1; det = abs(a*d - b*c); g = math.gcd(a, b, c, d); return H[0][0] + H[1][1], g, det//g if g else 0            # invariant factors g | det/g
def histories(N):
    for k in range(1, N + 1):
        for w in itertools.product('LP', repeat=k):
            w = ''.join(w)
            if w.count('P') % 2 and 'PP' not in w + w[0] and w == min(w[i:] + w[:i] for i in range(k)): yield w
if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 13; n = yes = 0; no, first3 = [], []
    for w in histories(N):
        t, g, e = group(run(w))
        if t == 0: continue
        assert g*e == abs(t); n += 1; R = [(x, y) for x in range(g) for y in range(e)]; split = [r for r in R if (5*r[0]) % g or (5*r[1]) % e]; yes += bool(split); assert bool(split) == (5 % e != 0)
        for x, y in split:
            p, q = ((2*x) % g, (2*y) % e), ((-3*x) % g, (-3*y) % e); assert p != q and ((3*p[0] + 2*q[0]) % g, (3*p[1] + 2*q[1]) % e) == (0, 0)
        if not split: no.append((w, t, (g, e)))
        o = {name: any(all((k*a) % m == 0 for a, m in ((x, g), (y, e))) for x, y in split) for name, k in (('a sign', 2), ('order three', 3))}; assert o['a sign'] == (t % 2 == 0) and o['order three'] == (t % 3 == 0)
        if t % 3 == 0: first3.append((w, t))
    print('closed odd histories up to %d letters: %d; a split of the five that sits on the records alone: %d; none on:' % (N, n, yes), no)
    print('a sign does it just if the trace is even; a phase of order three just if three divides it, first', first3[:4]); print('the sign: triplet hears nothing, doublet -1; order three: triplet w^2, doublet nothing')
