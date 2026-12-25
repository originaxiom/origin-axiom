"""No free fermion on the closed space of three ticks can feel a sign on the fibre: exact, in whole quaternions. No data.
The spin of the space is a -> i, b -> j, T -> a number (T is minus one, which commutes with every turn). A sign chi on a and b is undone by a unit quaternion q: q a q^-1 = chi(a) a, q b q^-1 = chi(b) b, and q commutes with T. So a free spinor with the sign and one without have the same waves: for matter q acts on the state; for the space's own spinor it goes with the crystal's half-turn (M128)."""
import itertools
def mul(p, q): a, b, c, d = p; e, f, g, h = q; return (a*e - b*f - c*g - d*h, a*f + b*e + c*h - d*g, a*g - b*h + c*e + d*f, a*h + b*g - c*f + d*e)
inv = lambda q: (q[0], -q[1], -q[2], -q[3]); neg = lambda q: tuple(-x for x in q); one, i, j, k = (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)
a, b = i, j
for _ in range(3): a, b = mul(b, a), a                                                          # the tick, (a, b) -> (b a, a)
print('three ticks leave the spin as it is, so T is a number on it:', (a, b) == (i, j))
names = {one: '1', i: 'i', j: 'j', k: 'k'}
for ca, cb in itertools.product((1, -1), repeat=2):
    q = [names[u] for u in (one, i, j, k) if mul(mul(u, i), inv(u)) == (i if ca > 0 else neg(i)) and mul(mul(u, j), inv(u)) == (j if cb > 0 else neg(j))]; print('sign of a %+d, of b %+d: undone by' % (ca, cb), q)
tr = lambda q: 2*q[0]
print('trace of the turns on a spinor (a, b, a b):', [tr(x) for x in (i, j, mul(i, j))], '; so only pure shifts count in a spinor\'s energy, and on a shift every sign is +1: the shifts are words with an even number of a and of b')
