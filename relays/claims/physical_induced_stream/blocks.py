"""Compress repeated observations, never the letter or the incoming state."""
from functools import lru_cache
import sys
from check import decode, evaluate, fibonacci, mechanical, rank_two, require, LIMIT


def grammar(name):
    # A node is either a letter or a pair of earlier nodes.
    children = {}
    size = {0: 1, 1: 1}

    def join(i, j):
        k = len(size)
        children[k] = (i, j)
        size[k] = size[i]+size[j]
        return k

    def pieces():
        a, b = 0, 1
        if name == 'Fibonacci':
            yield a
            for _ in range(85):
                yield b
                a, b = join(a, b), a
        else:
            for n in range(85):
                yield a
                # Images under the accumulated morphism of the new L,R.
                if name == 'sqrt2' or n % 2:
                    a, b = join(a, b), join(a, join(a, b))
                else:
                    a, b = b, join(a, b)

    return children, size, pieces()


def literal_check(name):
    tree, size, parts = grammar(name)
    text = {0: 'L', 1: 'R'}
    def expand(k):
        if k not in text:
            a, b = tree[k]
            text[k] = expand(a)+expand(b)
        return text[k]
    total = []
    n = 0
    for k in parts:
        total.append(expand(k))
        n += size[k]
        if n >= LIMIT:
            break
    expected = fibonacci() if name == 'Fibonacci' else ''.join(mechanical(int(name[-1])))
    require(''.join(total)[:LIMIT] == expected, 'different word prefix')


def visit(name, fold, erase):
    tree, size, parts = grammar(name)
    expected = 13 if fold else 25
    tables = {}
    filled = 0

    @lru_cache(maxsize=None)
    def scan(node, state):
        nonlocal filled
        if node in tree:
            a, b = tree[node]
            mid = scan(a, state)
            if erase:
                mid = (0, 1, 0, '')
            return scan(b, mid)
        start, x, y, pending = state
        if node == 0:
            x = (x+y) % 125
            pending += 'L'
        else:
            y = (x+y) % 125
            pending += 'R'
        if y % 5 or (x % 5 != 1 and not (fold and x % 5 == 4)):
            return start, x, y, pending
        end = (y*pow(x, -1, 125) % 125)//5
        table = tables.setdefault(pending, {})
        require(len(tables) <= expected, 'extra spelling')
        if start not in table:
            filled += 1
        require(table.setdefault(start, end) == end, 'inconsistent repeated observation')
        return end, 1, 5*end, ''

    state = (0, 1, 0, '')
    n = 0
    for k in parts:
        state = scan(k, state)
        n += size[k]
        if filled == expected*25:
            break
    if erase:
        require(filled == expected*25, 'reset at grammar joins loses samples')
    require(filled == expected*25, f'incomplete {name} {fold} {n} {len(tables)} {filled}')
    q = {word: decode(table) for word, table in tables.items()}
    require(rank_two(q.values()), 'no independent pair')
    require(all(digits == evaluate(word, fold) for word, digits in q.items()), 'wrong digits')
    scan.cache_clear()
    return n


if __name__ == '__main__':
    require(sys.argv[1:] in ([], ['--reset']), 'arguments')
    if sys.argv[1:]:
        visit('Fibonacci', True, True)
    else:
        for name in ['Fibonacci', 'sqrt2', 'sqrt3']:
            literal_check(name)
            counts = [visit(name, fold, False) for fold in (True, False)]
            print(f'DECISIVE: {name} full 13x25 and 25x25 coverage by prefix lengths {counts}')
        print('DECISIVE: all six have rank two, all decoded digits and literal prefixes agree')
