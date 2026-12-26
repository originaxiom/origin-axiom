"""sm3's correction of its M59 (relays/sm3_bank/M60/CORRECTION.md), made again by main with its own program.
Matter has the history's own spin beside. Does a sign on the two records say anything then?
1. Three ticks: the own spin is turned by the units i, j, k (eight elements); a sign on the records is a sign on these. With a sign beside, is the own spin another field?
2. The single tick closed flat: a third of a turn takes the three units round (twenty-four elements); there are three plain kinds, by that third. What does the own spin fall into, with the ring of the three signs beside, and with a direction and the ring?
python3 the_sign_is_taken_up.py"""
import cmath
import numpy as np
one = np.eye(2, dtype=complex); i = np.array([[1j, 0], [0, -1j]]); j = np.array([[0, 1], [-1, 0]], dtype=complex); k = i @ j; units = (i, j, k)
w = (-one + i + j + k)/2; inv = np.linalg.inv
same = lambda a, b: np.allclose(a, b, atol=1e-12)
EIGHT = [s*u for s in (1, -1) for u in (one, i, j, k)]; TWENTY_FOUR = [q @ p for q in EIGHT for p in (one, w, w @ w)]
def turned(g):
    """what g does to the three directions: g u g^-1 for the units u"""
    return np.array([[(-0.5*np.trace(b @ g @ c @ inv(g))).real for c in units] for b in units]).round(12)
def sign(q, on):
    """the sign that one of the eight has if two of the three units carry it: + on the unit `on`, - on the other two"""
    return 1 if any(same(q, s*x) for s in (1, -1) for x in (one, units[on])) else -1
def ring(g):
    """the three signs as one thing: one of the eight gives each its sign, the third takes them round; the same matrices as a direction's"""
    p = next(e for e in range(3) if any(same(g @ inv([one, w, w @ w][e]), q) for q in EIGHT)); q = g @ inv([one, w, w @ w][p]); M = np.diag([sign(q, a) for a in range(3)]).astype(float)
    C = turned(w); return M @ np.linalg.matrix_power(C, p)
third = lambda g: next(e for e in range(3) if any(same(g @ inv([one, w, w @ w][e]), q) for q in EIGHT)); z = cmath.exp(2j*cmath.pi/3)
def falls_into(beside):
    """how often each of the three plain kinds of the own spin is in (own spin) x (what is beside)"""
    out = []
    for e in range(3): x = sum(np.trace(g)*beside(g)*np.conj(np.trace(g)*z**(e*third(g))) for g in TWENTY_FOUR)/24; assert abs(x - round(x.real)) < 1e-9; out.append(round(x.real))
    return out
def main():
    print('1. three ticks. The own spin with the sign that a unit does not feel is the own spin turned by that unit:', [all(same(inv(u) @ q @ u, sign(q, a)*q) for q in EIGHT) for a, u in enumerate(units)])
    print('2. the tick closed flat. The own spin falls into the three plain kinds: alone', falls_into(lambda g: 1), '; with the ring of three signs', falls_into(lambda g: np.trace(ring(g))), '; with a direction', falls_into(lambda g: np.trace(turned(g))), '; with a direction and the ring', falls_into(lambda g: np.trace(turned(g))*np.trace(ring(g))))
    print('   the ring is made as a direction is:', all(same(ring(g), turned(g)) for g in TWENTY_FOUR), '; and it is one thing as long as the own spin is not beside:', round(sum(abs(np.trace(ring(g)))**2 for g in TWENTY_FOUR)/24) == 1)
if __name__ == '__main__': main()
