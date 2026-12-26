"""How many laws are there beside d, up to a change of names, and with how many numbers?  A law is d + X with X an odd change and (d + X) twice nothing, and it keeps the measure.
On a closed odd history X can be named away but for what it does to the letters once and the same everywhere: a letter goes to a number, to two letters, to four.  Then X twice is nothing.  To two letters alone that is the rule of Jacobi.
First-order counts at one law of each kind, by ranks modulo a prime: changes that go with X, less those that are only new names.   python3 laws_beside_d.py"""
import itertools, random
P = 2**31 - 1; N = 5; random.seed(1)
def mul(a, b):
    if a & b: return 0, 0
    s = 0
    for i in range(N):
        if b >> i & 1: s += bin(a >> (i + 1)).count('1')
    return a | b, -1 if s & 1 else 1
def act(D, f):
    """D = {(monomial, letter): number} on f = {monomial: number}"""
    out = {}
    for (m, a), x in D.items():
        for n, y in f.items():
            if n >> a & 1:
                s = -1 if bin(n & ((1 << a) - 1)).count('1') & 1 else 1; r, t = mul(m, n ^ (1 << a))
                if t: out[r] = (out.get(r, 0) + s*t*x*y) % P
    return {k: v for k, v in out.items() if v}
par = lambda D: (bin(next(iter(D))[0]).count('1') + 1) % 2                                                  # 1 for an odd change
def br(D, E):
    if not D or not E: return {}
    s = -1 if par(D) and par(E) else 1; out = {}
    for A, B, c in ((D, E, 1), (E, D, -s)):
        for a in range(N):
            f = {m: x for (m, b), x in B.items() if b == a}
            for m, x in act(A, f).items(): out[(m, a)] = (out.get((m, a), 0) + c*x) % P
    return {k: v for k, v in out.items() if v}
def div(D):
    out = {}
    for (m, a), x in D.items():
        if m >> a & 1:
            s = -1 if bin(m & ((1 << a) - 1)).count('1') & 1 else 1; r = m ^ (1 << a); out[r] = (out.get(r, 0) + s*x) % P
    return {k: v for k, v in out.items() if v}
def rref(rows):
    piv = {}
    for r in rows:
        r = dict(r)
        while r:
            k = max(r)
            if k not in piv: i = pow(r[k], P - 2, P); piv[k] = {a: b*i % P for a, b in r.items()}; break
            c = r[k]
            for a, b in piv[k].items():
                v = (r.get(a, 0) - c*b) % P
                if v: r[a] = v
                else: r.pop(a, None)
    return piv
rank = lambda rows: len(rref(rows))
def kernel(vecs, f):
    """combinations of vecs that f takes to nothing"""
    piv, ker = {}, []
    for i, v in enumerate(vecs):
        r, t = dict(f(v)), dict(v)
        while r:
            k = max(r)
            if k not in piv: piv[k] = (r, t); break
            r0, t0 = piv[k]; c = r[k]*pow(r0[k], P - 2, P) % P
            for a, b in r0.items():
                x = (r.get(a, 0) - c*b) % P
                if x: r[a] = x
                else: r.pop(a, None)
            for a, b in t0.items():
                x = (t.get(a, 0) - c*b) % P
                if x: t[a] = x
                else: t.pop(a, None)
        else: ker.append(t)
    return ker
mon = [(m, a) for m in range(32) for a in range(N)]
keep = lambda odd: kernel([{k: 1} for k in mon if (bin(k[0]).count('1') + 1) % 2 == odd], div)
O, Ev = keep(1), keep(0)
def law(bracket):
    """bracket {(b, c): {a: number}} on letters: letter a goes to the sum over b < c of number * b c"""
    D = {}
    for (b, c), im in bracket.items():
        for a, x in im.items():
            s = 1 if b < c else -1; D[((1 << b) | (1 << c), a)] = (D.get(((1 << b) | (1 << c), a), 0) + s*x) % P
    return D
q = lambda: random.randrange(2, 10**6)
def diag(*w): return law({(4, i): {i: w[i] % P} for i in range(4)})
two = kernel([{k: 1} for k in mon if bin(k[0]).count('1') == 2], div); L1 = kernel([{k: 1} for k in mon if bin(k[0]).count('1') == 1], div); four = kernel([{k: 1} for k in mon if bin(k[0]).count('1') == 4], div)
def count(name, X, say=True):
    assert not (br(X, X) if X else {}) and not div(X)
    with_degree = len(kernel(two, lambda v: br(X, v))) - rank([br(X, v) for v in L1]); without = len(kernel(O, lambda v: br(X, v))) - rank([br(X, v) for v in Ev])
    if say: print('%-62s keeping the degree %2d, without that %2d' % (name, with_degree, without))
    return with_degree, without
if __name__ == '__main__':
    print('changes of the letters that keep the measure: odd %d, even %d; two letters with four: always nothing: %s' % (len(O), len(Ev), not any(br(a, b) for a in two for b in four)))
    print('first-order numbers at')
    a, b, c = q(), q(), q(); count('one letter that turns four, by numbers that add up to nothing', diag(a, b, c, -(a + b + c)))
    a, b = q(), q(); X = diag(a, b, a + b, -2*(a + b)); X.update(law({(0, 1): {2: 1}})); count('three of Heisenberg\'s and one, turned by a fifth', X)
    count('two letters that turn three', law({(3, 0): {0: 1}, (3, 2): {2: P - 1}, (4, 1): {1: 1}, (4, 2): {2: P - 1}}))
    count('sl(2) and its two', law({(0, 1): {1: 2}, (0, 2): {2: P - 2}, (1, 2): {0: 1}, (0, 3): {3: 1}, (0, 4): {4: P - 1}, (1, 4): {3: 1}, (2, 3): {4: 1}}))
    count('sl(2), and two that stay', law({(0, 1): {1: 2}, (0, 2): {2: P - 2}, (1, 2): {0: 1}}))
    count('one letter that turns four by 1, 1, 1, -3', diag(1, 1, 1, -3)); count('d itself: every way out, and no number', {})
