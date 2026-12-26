"""What does the turn do to the letters?  T takes the space of a closed odd history over at two points; done twice it is nothing.  Let any flat field of the letters run along: at a point m of the N letters are turned over and N - m are not.
(1) The measure of space and letters stands on the history itself just if the letters' own integral changes its sign as the volume does: m odd.  In which numbers D of further dimensions is there no anomaly at the point, for the even half of the letters as matter, and for the odd changes of places that stand?
(2) If everything is turned, what is left at the point, and is it odd or even?   (3) What stands on the history, things and changes together.   (4) Two letters turned: one generation of the Standard Model.   python3 one_turn.py"""
import itertools, random
from fractions import Fraction as F
NAME = {0: '1', 1: '5', 2: '10', 3: '10bar', 4: '5bar', 5: '1'}
def charges(N, m, top, rng, changes):
    """parts of degree 0 .. top of a sum of exp(charge); the charges add up to nothing, and s is -1 to the number of turned letters in a set.
    The even half: over even sets, times s.  The odd changes of places that stand: even sets with s = 1 (degree one, one hand) less odd sets with s = -1 (degree two, the other hand)."""
    x = [F(0)]
    while 0 in x or len(set(x)) < N: x = [F(rng.randrange(-15, 16)) for _ in range(N - 1)]; x.append(-sum(x))                    # no charge nothing, no two alike: else a product vanishes by accident
    out = [F(0)]*(top + 1); f = [F(1)]
    for k in range(1, top + 1): f.append(f[-1]*k)
    for r in range(0, N + 1):
        for s in itertools.combinations(range(N), r):
            c = sum((x[i] for i in s), F(0)); e = -1 if sum(i < m for i in s) % 2 else 1; w = (e if r % 2 == 0 else 0) if not changes else (1 if r % 2 == 0 and e == 1 else -1 if r % 2 and e == -1 else 0)
            for k in range(top + 1): out[k] += w*c**k/f[k]
    return out
def one_hand(N, m, D, rng):
    """is there a net hand somewhere?  In D = 4, 8, ... a field of one hand is its opposite's opposite: the sum is not even in the charges; in D = 2, 6, ... it is not odd"""
    return any(charges(N, m, 9, rng, True)[k] != 0 for k in ((1, 3, 5, 7, 9) if D % 4 == 0 else (0, 2, 4, 6, 8)))
def sound(N, m, D, rng, changes=False): return all(all(p[k] == 0 for k in range(D//2 + 1, -1, -2)) for p in (charges(N, m, D//2 + 1, rng, changes) for _ in range(3))) and (not changes or one_hand(N, m, D, rng))
def table(N, most=12, seed=11, changes=False): rng = random.Random(seed); return {m: [D for D in range(2, most + 1, 2) if sound(N, m, D, rng, changes)] for m in range(N + 1)}
def two_turned():
    """letters 0, 1, 2 of charge -1/3 left, 3 and 4 of charge 1/2 turned over: what stands, as (colours, weak, six times the charge, hand); the other hand is written as its opposite"""
    out = []
    for r in range(6):
        for c in range(4):
            w = r - c
            if 0 <= w <= 2:
                keep = (r % 2 == 0 and w % 2 == 0) or (r % 2 == 1 and w % 2 == 1)
                if keep: q = -2*c + 3*w; n = {0: 1, 1: 3, 2: 3, 3: 1}[c]; out.append((n, 2 if w == 1 else 1, q if r % 2 == 0 else -q))
    return sorted(out)
def at_the_point(d, N):
    """everything turned, d directions and N letters: of the changes with constant numbers, told by what is moved and by one product of k things that anticommute, those that T leaves: (moved, odd or even) -> how many"""
    out = {}
    for k in range(d + N + 1):
        n = len(list(itertools.combinations(range(d + N), k)))
        for moved, own, many in (('a place', 0, d), ('a letter', 1, N)):
            if (-1)**k*(-1) == 1: out[moved, 'odd' if (k + own) % 2 else 'even'] = out.get((moved, 'odd' if (k + own) % 2 else 'even'), 0) + n*many
    return out
def stand(turned, N=5):
    """on the history: forms of degree 0 (left by T) and 3 (turned) for a thing and for what a letter goes to; of degree 1 (left) and 2 (turned), three of each, for what a place goes to"""
    s = lambda k: (-1)**k if turned else 1; out = {'odd': [], 'even': []}
    for k in range(N + 1):
        for what, own, many, degs in (('a thing', 0, 1, ((0, 1), (3, -1))), ('a place', 0, 3, ((1, 1), (2, -1))), ('a letter', 1, 1, ((0, 1), (3, -1)))):
            for deg, t in degs:
                if (what != 'a letter' or k < N) and t*s(k)*(s(1) if own else 1) == 1: out['odd' if (deg + k + own) % 2 else 'even'].append((what, k, deg, many))
    return out
if __name__ == '__main__':
    print('(1) letters turned at a point (* the measure stands): the numbers of further dimensions, up to 12, without an anomaly')
    for name, ch, Ns in (('the even half of the letters as matter', False, range(3, 10)), ('the odd changes of places that stand as matter, with a net hand', True, range(3, 8))):
        print('   ' + name)
        for N in Ns: t = table(N, changes=ch); print('     %d letters  ' % N + '  '.join('%d%s %s' % (m, '*' if m % 2 else '', ','.join(map(str, t[m])) or 'none') for m in t))
    print('(2) everything turned, three directions and five letters, at the point:', at_the_point(3, 5))
    for turned in (False, True):
        r = stand(turned); print('(3) the turn %s the letters' % ('turns' if turned else 'leaves'))
        for p in ('odd', 'even'): print('    %-4s ' % p + '; '.join('%s%s to %s%s, degree %d' % ('three times ' if n == 3 else '', w, 'letters ' if w == 'a letter' else '', k if w == 'a letter' else NAME[k], d) for w, k, d, n in r[p]))
    print('(4) two letters turned, three left: (colours, weak, six times the charge) of what stands, three times each:', two_turned())
