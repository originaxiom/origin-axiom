"""B2067, section 6, point 2: which sets of versions can stand if the versions' own symmetry has to be exact (agy's question and answer, harvest
row 2251; here by other lines). The p versions of matter carry the numbers 0, 1, ..., p - 1 of a symmetry of odd prime order p. It is free of anomalies
beside SU(5) and gravity just if, summed over the left-handed states, (SU(5)) 4 times the sum of the numbers is 0 mod p; and (alone, with gravity)
for p = 3 the number of states with 1 less that with 2 is 0 mod 9, for p > 3 the sum of the numbers and the sum of their cubes are 0 mod p
(cobordism: Z9 for three, Zp + Zp for p > 3; from memory, Hsieh 2018, and agy's own sums over lens spaces give the same). No data."""
from itertools import combinations, product
def stands(V, p, states):
    if 4*sum(V) % p: return False
    if p == 3: return states*(V.count(1) - V.count(2)) % 9 == 0
    return states*sum(V) % p == 0 and states*sum(q**3 for q in V) % p == 0
for p in (3, 5, 7, 11, 13):
    ans = []
    for states in (15, 16):
        good = [V for k in range(1, p + 1) for V in combinations(range(p), k) if stands(V, p, states)]
        odd = [V for V in good if {-q % p for q in V} != set(V)]; ans.append((len(good), len(odd), min(len(V) for V in good if 0 in V and len(V) > 1), odd[:1]))
    assert ans[0] == ans[1]
    print('%2d versions: %4d of %4d sets can stand; the least with the first and another has %d; not the same when 1/z is put for z: %d %s' % (p, ans[0][0], 2**p - 1, ans[0][2], ans[0][1], ans[0][3] or ''))
print('for three:', [V for k in (1, 2, 3) for V in combinations(range(3), k) if stands(V, 3, 16)])
# with the half-turn's two halves (B2074, section 4): even (u, d, e, the neutral one) and odd (Q, L), each in any of the three versions, at most once
half = {0: dict(c3=-2, n=8, i3=2, i2=0, dbl=0), 1: dict(c3=2, n=8, i3=2, i2=4, dbl=4)}
sols = []
for occ in product((0, 1), repeat=6):
    S = [(half[i % 2], i//2) for i in range(6) if occ[i]]
    if S and sum(h['c3'] for h, q in S) == 0 and sum(h['dbl'] for h, q in S) % 2 == 0 and sum(h['i3']*q for h, q in S) % 3 == 0 and sum(h['i2']*q for h, q in S) % 3 == 0 and sum(h['n']*(q == 1) - h['n']*(q == 2) for h, q in S) % 9 == 0:
        sols.append(''.join('eo'[i % 2] + str(i//2) + ' ' for i in range(6) if occ[i]).strip())
print('halves in versions, of 63 ways:', sols)
