"""Compare two reversible transition laws on the same finite-set universe."""
import sys
from itertools import product


def require(ok, reason):
    if not ok:
        sys.exit('FAIL: ' + reason)


def members(node):
    return {i for i in range(node.bit_length()) if node >> i & 1}


def update(x, y, include):
    changed = {y}
    if include:
        changed |= members(y)
    return (y, sum(1 << i for i in members(x) ^ changed))


def undo(u, v, include):
    return (v ^ (1 << u) ^ (u if include else 0), u)


def rank(u):
    if not u:
        return 0
    return 1 + rank(u.bit_length()-1)


def main(identify):
    require(update(1, 2, False) == (2, 5) and update(1, 2, True) == (2, 7), 'witness')
    if identify:
        require(update(1, 2, False) == update(1, 2, True), 'two laws on one architecture')
    diffs = 0
    for x, y in product(range(16), repeat=2):
        a = update(x, y, False)
        b = update(x, y, True)
        require(a[1] ^ b[1] == y, 'wrong contrast')
        diffs += int(a != b)
        for flag, (u, v) in enumerate((a, b)):
            require(undo(u, v, flag) == (x, y), 'left inverse')
            require(update(*undo(x, y, flag), flag) == (x, y), 'right inverse')
            require(update(y, x, flag)[::-1] == undo(x, y, flag), 'exchange')
            if rank(x) <= rank(y):
                require(rank(v) == rank(y)+1, 'growth')
    require(diffs == 240, 'agreement count')
    print('DECISIVE: both inverses and exchange hold on 256 inputs each, 240 distinct next states')


if __name__ == '__main__':
    require(sys.argv[1:] in ([], ['--identify']), 'arguments')
    main(len(sys.argv) > 1)
