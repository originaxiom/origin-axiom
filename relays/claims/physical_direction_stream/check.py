"""Direction-only observations. Exact matrix tables, blind decoding."""
import sys
from itertools import product

FIXED = 'ggghhhghgh'


def require(ok, reason):
    if not ok:
        sys.exit('FAIL: ' + reason)


def actions():
    # Derive permutations directly on slopes 5s, without a Taylor formula.
    tables = {}
    count = 0
    for a, b, c in product(range(1, 125, 5), range(125), range(0, 125, 5)):
        d = (1+b*c)*pow(a, -1, 125) % 125
        table = tuple(((c+5*d*s)*pow(a+5*b*s, -1, 125) % 125)//5
                      for s in range(25))
        digits = b % 5, c//5 % 5
        require(tables.setdefault(table, digits) == digits, 'ambiguous table')
        count += 1
    require(count == 78125 and len(tables) == 625, 'coverage')
    for f, (_, y) in tables.items():
        require(len(set(f)) == 25 and all((t-s) % 5 == y for s, t in enumerate(f)),
                'permutation or shallow motion')
    print('DECISIVE: 78125 matrices give 625 permutations and 5 shallow translations')
    return tables


def trace(g, h, word, start=0):
    out = [start]
    for letter in word:
        out.append((g if letter == 'g' else h)[out[-1]])
    return tuple(out)


def choose(prefix):
    s, t, u = prefix
    return 'ghghgh' if (u-s) % 5 else 'ghhhgg'


def recover(word, path):
    # No access to input matrices or true digits.
    moves = {}
    samples = {'g': {}, 'h': {}}
    for k, s, t in zip(word, path, path[1:]):
        y = (t-s) % 5
        require(moves.setdefault(k, y) == y, 'translation')
        value = (t-s-y)//5 % 5
        require(samples[k].setdefault(s % 5, value) == value, 'residual')
    total = 0
    for k, weight in [('g', moves['h']), ('h', -moves['g'])]:
        if not weight:
            continue
        values = samples[k]
        require(len(values) >= 3, 'not enough observations')
        a, b, c = list(values)[:3]
        leading = ((values[c]-values[b])*pow(c-b, -1, 5)
                   - (values[b]-values[a])*pow(b-a, -1, 5))*pow(c-a, -1, 5)
        total -= weight*leading
    return total % 5


def enough(word, y, v, start):
    visited = {'g': set(), 'h': set()}
    for k in word:
        visited[k].add(start)
        start = (start + (y if k == 'g' else v)) % 5
    return (not v or len(visited['g']) >= 3) and (not y or len(visited['h']) >= 3)


def schedules():
    for y, v, start in product(range(5), repeat=3):
        require(enough(FIXED, y, v, start), 'fixed visits')
        adaptive = choose([start, (start+y) % 5, (start+y+v) % 5])
        require(enough(adaptive, y, v, start), 'adaptive visits')
    for n in range(10):
        for word in product('gh', repeat=n):
            require(any(not enough(word, y, v, 0) for y, v in product(range(5), repeat=2)),
                    'short universal word')
            if n < 6:
                require(not enough(word, 1, 1, 0), 'short branch')
    print('DECISIVE: 1023 shorter fixed schedules ruled out by visits, all starts covered')


def check(short):
    tables = actions()
    if short:
        # A collision on the entire observable path, with different target values.
        g = next(f for f, q in tables.items() if q == (0, 1))
        seen = {}
        for h, (x, y) in tables.items():
            if y == 0:
                path = trace(g, h, FIXED[:-1])
                require(seen.setdefault(path, -x % 5) == -x % 5,
                        'nine returns hide the determinant')
        return
    schedules()
    bins = [0]*5
    for g, (x, y) in tables.items():
        for h, (u, v) in tables.items():
            truth = (x*v-y*u) % 5
            path = trace(g, h, FIXED)
            require(recover(FIXED, path) == truth, 'fixed decoder')
            word = choose(trace(g, h, 'gh'))
            require(recover(word, trace(g, h, word)) == truth, 'adaptive decoder')
            bins[truth] += 1
    require(bins == [90625, 75000, 75000, 75000, 75000], 'determinant distribution')
    print('DECISIVE: fixed 10 and adaptive 6 recover every determinant on 390625 table pairs')
    print('DECISIVE: counts for 0,1,2,3,4 =', *bins)


if __name__ == '__main__':
    require(sys.argv[1:] in ([], ['--short']), 'arguments')
    check(len(sys.argv) > 1)
