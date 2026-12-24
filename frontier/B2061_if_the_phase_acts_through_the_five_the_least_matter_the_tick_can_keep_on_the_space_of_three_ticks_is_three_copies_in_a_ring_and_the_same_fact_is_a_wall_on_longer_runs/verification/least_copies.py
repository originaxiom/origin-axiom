"""How many copies of the matter can the tick keep, if all that is asked is consistency (as many tens as five-bars, net) wherever the cube starts? Exact, all phases (125) with all signs of T's lift (8).
A copy is (k, e): psi(d) = k . d in fifths, e a sign character of the lattice K / commutators. On an odd class d it gives, net, e(d) times (tens, five-bars) of the angle k . d.
The tick is the rotation (x, y, z) -> (z, x, y). The mirror copy (-k, e) gives the opposite of (k, e); (k, e times the sign of the orientation) too."""
import itertools, collections
B = [(1, 1, 1), (1, -1, -1), (-1, 1, -1)]
def coord(d): a, b, c = (d[0] + d[1]) // 2, (d[0] - d[2]) // 2, (d[1] - d[2]) // 2; return a, b, c
def back(p):                                                      # psi given on the basis -> k with psi(d) = k . d modulo 5 (2 is invertible)
    x, y, z = p; return ((3 * (x + y)) % 5, (3 * (x + z)) % 5, (3 * (-y - z)) % 5)
TEN = {0: 0, 1: 1, 2: 1, 3: -1, 4: -1}; FIVE = {0: 0, 1: 1, 2: -1, 3: 1, 4: -1}            # net tens and five-bars at the angle j/5 (T-GENERATION-IN-A-RANGE, b = 0)
sgn = lambda e, d: 1 - 2 * (sum(a * b for a, b in zip(e, coord(d))) % 2)
ph = lambda k, d: sum(a * b for a, b in zip(k, d)) % 5
starts = [(1, 1, 1), (-1, 1, 1), (1, -1, 1), (1, 1, -1)]; D = starts[0]
assert all(ph(back(p), b) == p[i] for p in itertools.product(range(5), repeat=3) for i, b in enumerate(B))
tick = lambda d: (d[2], d[0], d[1])
def turn(c):                                                      # the copy carried along by the tick: its values at tick(d) are the old ones at d
    k, e = c; k2 = tick(k); vals = [sgn(e, (b[1], b[2], b[0])) for b in B]; return k2, tuple(0 if v == 1 else 1 for v in vals)
copies = [(k, e) for k in itertools.product(range(5), repeat=3) for e in itertools.product((0, 1), repeat=3)]
orbits = []; seen = set()
for c in copies:
    if c in seen: continue
    o = [c]
    while turn(o[-1]) != c: o.append(turn(o[-1]))
    seen.update(o); orbits.append(o)
print('orbits of the tick on the 1000 copies:', collections.Counter(map(len, orbits)))
def net(o, d): return (sum(sgn(e, d) * TEN[ph(k, d)] for k, e in o), sum(sgn(e, d) * FIVE[ph(k, d)] for k, e in o))
good = lambda coll: all(net(coll, d)[0] == net(coll, d)[1] for d in starts)
fixed = [o for o in orbits if len(o) == 1]; rings = [o for o in orbits if len(o) == 3]
print('one copy kept by the tick, consistent on all four starts, with something on the tick\'s own run:', sum(good(o) and net(o, D)[0] != 0 for o in fixed))
print('two:', sum(good(a + b) and net(a + b, D)[0] != 0 for a, b in itertools.combinations_with_replacement(fixed, 2)))
three = [o for o in rings if good(o) and net(o, D)[0] != 0] + [a + b + c for a, b, c in itertools.combinations_with_replacement(fixed, 3) if good(a + b + c) and net(a + b + c, D)[0] != 0]
print('three:', len(three), '; net number on the tick\'s own run:', collections.Counter(abs(net(o, D)[0]) for o in three), '; all of them rings:', all(len(set(o)) == 3 and turn(o[0]) in o for o in three))
kinds = collections.Counter(); 
for o in three:
    k = o[0][0]; v = sorted(tuple(sorted(min(x, 5 - x) for x in (ph(k, d) for d in starts[1:]))) for _ in (0,))[0]; kinds[(v, tuple(abs(net(o, d)[0]) for d in starts))] += 1
for x, n in sorted(kinds.items()): print('   phases on the other three starts, up to sign', x[0], ' net number on the four starts', x[1], ':', n, 'rings')
four = [a + b for a in fixed for b in rings if good(a + b) and net(a + b, D)[0] != 0]; print('four:', len(four), '; net number on the tick\'s own run:', dict(collections.Counter(abs(net(o, D)[0]) for o in four)))
