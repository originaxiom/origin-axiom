"""Matter as the forms on a closed odd history, now in any number of versions: a phase for the closing T (T^(2n) = 1, n the order of the axis) and, if the space is
read up to the half-turn h (a -> 1/a, b -> 1/b), a sign for h. A state on which (h, T) act by (s, z) has one wave of the one hand if s = 1 and z = 1, of the other if s = 1
and z = -1, and none otherwise (B2071, theorem 1; h leaves the constant and the volume as they are). Fields on the five: commuting S, T of SU(5), S^2 = 1, T^(2n) = 1.
Which (S, T) can stand, that is: is there a number m(s, z) >= 0 of copies of the even forms on the five in each version, so that no anomaly is left and something charged stands?
Anomaly-free: all fifteen charged states have the same net number N (B2071, two_lines.py). Two ways: by the rule of opposite numbers, and by solving for m outright. Exact. No data."""
import itertools
from fractions import Fraction as Q
from collections import Counter
def states(f):                                                                      # f: five pairs (s in {0,1}, z a phase in turns); the fifteen charged states: ten and five-bar
    return [((f[i][0] + f[j][0]) % 2, (f[i][1] + f[j][1]) % 1) for i, j in itertools.combinations(range(5), 2)] + [(x[0] % 2, (-x[1]) % 1) for x in f]
def by_rule(f): st = set(states(f)); return not any((s, (z + Q(1, 2)) % 1) in st for s, z in st)
def by_solving(f, n):
    """is there m(s, z) >= 0 with m(s, 1/z) - m(s, -1/z) = 1 on every charged state? The unknowns come in pairs (z, -z), so it is enough to look at each pair"""
    need = {}
    for s, z in states(f):
        v = (-z) % 1; pair = (s, min(v, (v + Q(1, 2)) % 1)); sign = 1 if v == pair[1] else -1
        if need.setdefault(pair, sign) != sign: return False
    m = {(s, (v if sign == 1 else (v + Q(1, 2)) % 1)): 1 for (s, v), sign in need.items()}
    net = lambda s, z: m.get((s, (-z) % 1), 0) - m.get((s, (-z + Q(1, 2)) % 1), 0)
    assert all(net(s, z) == 1 for s, z in states(f)); return m
def group(f): c = Counter(f); return '+'.join(str(x) for x in sorted(c.values(), reverse=True))
def all_fields(n, turned):
    one = [(s, Q(k, 2*n)) for s in ((0, 1) if turned else (0,)) for k in range(2*n)]
    for f in itertools.combinations_with_replacement(one, 5):
        if sum(x[0] for x in f) % 2 == 0 and sum(x[1] for x in f) % 1 == 0: yield f
if __name__ == '__main__':
    for turned in (False, True):
        print('THE SPACE READ UP TO THE HALF-TURN' if turned else 'THE SPACE AS IT IS')
        for n in range(1, 7 if not turned else 5):
            F = list(all_fields(n, turned)); ok = [f for f in F if by_rule(f)]; assert all(bool(by_solving(f, n)) == by_rule(f) for f in F)
            one = [f for f in ok if len(by_solving(f, n)) == 1]
            order = lambda f: max(1, *[x[1].denominator for x in f]); odd = [f for f in ok if order(f) % 2 == 1]
            print('  axis %d: %5d fields; %4d can stand, %d of them with matter in one version; T of odd order: %d; by what they leave whole: %s' % (n, len(F), len(ok), len(one), len(odd), dict(Counter(group(f) for f in ok).most_common())))
            if not turned: assert len(one) == 1 and set(one[0]) == {(0, Q(0))}
    w = Q(1, 3); f = ((0, w),)*3 + ((0, Q(0)),)*2; m = by_solving(f, 3); print('on the tick, T = (w, w, w, 1, 1) with w w w = 1: matter once in each of the versions', sorted(str(v[1]) for v in m), 'and every charged state stands once')
    # what the moves themselves do to the five: T: j -> r j with r r = -1, on functions of j; eigenvalues 1, 1, i, -1, -i, times a fifth root of -1 so that the determinant is 1
    for k in range(10):
        c = Q(k, 10)
        if (5*c + Q(1, 2)) % 1: continue
        t = [(c + x) % 1 for x in (Q(0), Q(0), Q(1, 4), Q(1, 2), Q(3, 4))]; h = [0, 0, 1, 0, 1]
        print('  T as the run acts on its own level, times %-5s: can stand %s; and with h = T T as well: %s' % (c, by_rule([(0, x) for x in t]), by_rule(list(zip(h, t)))))
    h = [(0, Q(0))]*3 + [(1, Q(0))]*2; print('h alone as it acts on the level (three even, two odd):', by_rule(h), '; matter in the versions', sorted(by_solving(h, 1)), '; what is left whole:', group(h))
    for name, want in (('even under h', 0), ('odd under h', 1)):
        n5 = {0: ['d', 'd', 'd', 'l', 'l']}[0]; print('   ', name + ':', Counter({('d', 'l'): 'Q', ('d', 'd'): 'u', ('l', 'l'): 'e'}[tuple(sorted((n5[i], n5[j])))] for i, j in itertools.combinations(range(5), 2) if (h[i][0] + h[j][0]) % 2 == want) + Counter({'d': 'd', 'l': 'L'}[n5[i]] for i in range(5) if h[i][0] == want))
