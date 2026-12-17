"""Local law versus freely signed moves on the full ordered pair."""
import sys


def require(ok, msg):
    if not ok:
        sys.exit('FAIL: ' + msg)


e = frozenset()
u = frozenset([e])


def mixed(x, y, z):
    nested = set()
    todo = list(y)
    while todo:
        child = todo.pop()
        if child not in nested:
            nested.add(child)
            todo.extend(child)
    change = x ^ z
    return (not y and not change) or (y in change and change - {y} <= nested)


def pause(n):
    word = [e]*n
    for _ in range(6):
        word = [word[1] ^ {word[0]}] + word + [word[-2] ^ {word[-1]}]
    require(all(mixed(*word[i:i+3]) for i in range(len(word)-2)), 'overlap')
    require([i for i, v in enumerate(word) if v == e] == list(range(6, n+6)), 'pause')


def swap(pair):
    return pair[::-1]


def direct(pair):
    x, y = pair
    return y, x ^ {y}


def expanded(pair):
    x, y = pair
    return y, x ^ ({y} | y)


def inverse_direct(pair):
    x, y = pair
    return y ^ {x}, x


def inverse_expanded(pair):
    x, y = pair
    return y ^ ({x} | x), x


def main():
    require(sys.argv[1:] in ([], ['--no-cycle']), 'arguments')
    require(mixed(e, e, e), 'static triple')
    for n in range(2, 41):
        pause(n)
    path = [(e, u)]
    for op in [direct, inverse_expanded]*2:
        path.append(op(path[-1]))
    require(path[0] == path[-1] and len(set(path)) == 4, 'cycle')
    for state in path[:-1]:
        for f, g in [(direct, inverse_direct), (expanded, inverse_expanded)]:
            require(f(g(state)) == g(f(state)) == state, 'undo')
            require(g(state) == swap(f(swap(state))), 'exchange')
    if sys.argv[1:]:
        require(path[0] != path[-1], 'signed four-cycle without immediate retracing')
    print('DECISIVE: 39 finite pauses with growing ends, static triple, '
          'four distinct signed states returning to start, undo and exchange')


if __name__ == '__main__':
    main()
