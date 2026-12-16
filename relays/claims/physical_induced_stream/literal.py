"""Separate forward pass. Original vector, no cut normalization or block cache."""
from math import isqrt


def fib():
    a, b = b'L', b'LR'
    while len(b) < 63245986:
        a, b = b, b+a
    return b


def slope(n, d):
    return bytes(82 if isqrt((k+1)**2*d)-isqrt(k*k*d) == 2 else 76 for k in range(n))


def run(name, data, bound):
    x, y = 1, 0
    inverse = {k: pow(k, -1, 125) for k in range(125) if k % 5}
    prev = [0, 0]
    start = [0, 0]
    first = [None, None]
    seen = [set(), set()]
    for n, b in enumerate(data, 1):
        if b == 76:
            x = (x+y) % 125
        else:
            y = (x+y) % 125
        if y % 5:
            continue
        residue = x % 5
        if residue not in (1, 4):
            continue
        s = (y*inverse[x] % 125)//5
        for i in ((0, 1) if residue == 1 else (0,)):
            seen[i].add((data[prev[i]:n], start[i]))
            start[i], prev[i] = s, n
            if len(seen[i]) == (325, 625)[i] and first[i] is None:
                first[i] = n
        if n == len(data):
            break
    for i, count in enumerate([13, 25]):
        if len({w for w, _ in seen[i]}) != count or first[i] is None or first[i] > bound[i]:
            raise ValueError((name, i, len(seen[i]), first))
    print(name, 'first complete signed-class and exact-vector prefixes', *first)


if __name__ == '__main__':
    run('Fibonacci', fib(), [5702887, 63245986])
    run('sqrt2', slope(803760, 2), [803760]*2)
    run('sqrt3', slope(771420, 3), [771420]*2)
