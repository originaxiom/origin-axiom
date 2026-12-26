"""The laws beside d if the turn takes two of the five letters over (B2095).  A law has to be left as it is by the turn.
On the constant: what moves an even number of the two.  On the volume, which the turn takes over: what moves an odd number of them, and is ordinary in the letters.  B2089's program, kept to those.   python3 laws_two.py"""
import itertools, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(p) for p in [HERE] + sorted(HERE.parent.parent.glob('B2089_*/verification'))]
import laws_beside_d as L
P = L.P; bits = lambda m: bin(m).count('1'); sign = lambda k, pair: (bits(k[0] & pair) + bool((1 << k[1]) & pair)) % 2
def part(n, pair, s): return L.kernel([{k: 1} for k in L.mon if bits(k[0]) == n and sign(k, pair) == s], L.div)
def left(X, pair): return all(sign(k, pair) == 0 for k in X)
def beside(X, pair):
    """numbers of a law X on the constant: (keeping the degree, without that), and how many ways on the volume go with it that are no new names"""
    two, one = part(2, pair, 0), part(1, pair, 0); O = [v for n in (0, 2, 4) for v in part(n, pair, 0)]; E = [v for n in (1, 3) for v in part(n, pair, 0)]; Vo = [v for n in (1, 3) for v in part(n, pair, 1)]; Ve = [v for n in (0, 2, 4) for v in part(n, pair, 1)]
    h = lambda A, B: len(L.kernel(A, lambda v: L.br(X, v))) - L.rank([L.br(X, v) for v in B]); return h(two, one), h(O, E), h(Vo, Ve)
def mix(V):
    out = {}
    for v in V:
        c = L.q()
        for k, x in v.items(): out[k] = (out.get(k, 0) + c*x) % P
    return {k: x for k, x in out.items() if x}
if __name__ == '__main__':
    q, law, diag = L.q, L.law, L.diag; a, b, c = q(), q(), q(); heis = diag(b, c, b + c, -2*(b + c)); heis.update(law({(0, 1): {2: 1}})); LAWS = [
        ('one letter that turns four, by numbers that add up to nothing', diag(a, b, c, -(a + b + c))), ('three of Heisenberg\'s and one, turned by a fifth', heis), ('two letters that turn three', law({(3, 0): {0: 1}, (3, 2): {2: P - 1}, (4, 1): {1: 1}, (4, 2): {2: P - 1}})),
        ('sl(2) and its two', law({(0, 1): {1: 2}, (0, 2): {2: P - 2}, (1, 2): {0: 1}, (0, 3): {3: 1}, (0, 4): {4: P - 1}, (1, 4): {3: 1}, (2, 3): {4: 1}}))]
    print('laws on the constant: numbers keeping the degree, without that, and on the volume beside them')
    for name, X in LAWS:
        seen = {}
        for w in itertools.combinations(range(5), 2):
            pair = sum(1 << i for i in w)
            if left(X, pair): seen.setdefault(beside(X, pair), []).append('%d%d' % w)
        print('   %-62s %s' % (name, '; '.join('%d, %d, %d (turned: %s)' % (*r, ' '.join(ws)) for r, ws in seen.items()) or 'not left as it is'))
    pair = 0b11000; Z3, X4, one, zero = part(3, pair, 1), part(4, pair, 0), part(1, pair, 0), part(0, pair, 1); z, x = mix(Z3), mix(X4)
    quiet = not any(L.br(u, v) for u in X4 for v in X4) and not any(L.br(u, v) for u in X4 for v in Z3)
    o1 = L.rank([L.br(A, z) for A in one]); tag = lambda f, t: {(t,) + k: y for k, y in f.items()}; o2 = L.rank([{**tag(L.br(A, x), 0), **tag(L.br(A, z), 1)} for A in one] + [tag(L.br(W, x), 1) for W in zero])
    print('laws that ride on the volume: a letter to three letters, %d of them; with a letter to four on the constant, %d more; any of them with any other is a law: %s' % (len(Z3), len(X4), quiet)); print('   new names move %d and %d of these; numbers left: %d, and %d together' % (o1, o2, len(Z3) - o1, len(Z3) + len(X4) - o2))
