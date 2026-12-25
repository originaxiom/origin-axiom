"""With an axis of order n: the hand of the kinds (l, l+1) by the fixed points, against the count of the weights j = l, l-2, ..., -l that n divides (with the sign (-1)^(j/n) for even n); and of the forms with a direction,
(0, 1) and (1, 2) with the signs turned round. Near a special point the odd powers of T are x -> -R(f) x, f = pi (n - k)/n, k odd. Numbers, held against whole ones. And on the flat space of three ticks: which constant tensors stand. No data."""
import itertools, math
def chi(l, f): return sum(math.cos(m*f) for m in range(-l, l + 1))
def hand(kind, n):
    s = 0
    for k in range(1, 2*n, 2):
        f = math.pi*(n - k)/n; det = 2*(2 + 2*math.cos(f)); s += sum(2*chi(l, f) for l in kind)/det
    return 2*s/(2*n)                                                       # two points, each the average over the 2n powers; the even powers give nothing
def rule(l, n): return sum((1 if n % 2 else (-1)**(j//n)) for j in range(-l, l + 1, 2) if j % n == 0)
ok = True
for l in range(6):
    row = [hand((l, l + 1), n) for n in range(1, 9)]; ok &= all(abs(h - rule(l, n)) < 1e-9 for n, h in zip(range(1, 9), row)); print('pieces (%d, %d), axis 1 to 8: %s' % (l, l + 1, [round(h) for h in row]))
print('whole numbers, and the rule of the weights:', ok); print('the forms with a direction, axis 1 to 8:', [round(-(hand((0, 1), n) + hand((1, 2), n))) for n in range(1, 9)])
# three ticks, flat: a, b act on the three directions by the half-turns, T' by minus one; which dx_I (x) dx_j stay as they are?
turns = [(1, -1, -1), (-1, 1, -1), (-1, -1, -1)]; stand = []
for r in range(4):
    for I in itertools.combinations(range(3), r):
        for j in range(3):
            if all(math.prod(g[i] for i in I)*g[j] == 1 for g in turns): stand.append((I, j))
print('on three ticks, of the 24 constant forms with a direction these stand: ' + ', '.join('d%s with %d' % (''.join(str(i + 1) for i in I), j + 1) for I, j in stand), '; all of odd degree:', all(len(I) % 2 for I, _ in stand))
