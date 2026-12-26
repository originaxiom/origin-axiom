"""B2080, section 6, point 5, said that the turns of the forces' own waves are "not expected to matter, and it was not computed". The builder has computed them (LEADS_TRIED, section 1); this is main's own computation, by the closed ways alone.
Three ticks closed along T, edges X, Y, Z: the motions are shifts by the edges; half-turns about lines, going on by half an edge; mirrors, going on by half an edge; and points through which all is turned (these do not know the lengths alone, and give no force on them: a number over a length to the seventh, the same at every place, taken at the points' own; left out as B2066 leaves it).
Energy for each place of four flat dimensions: minus (bosons) or plus (fermions) the sum over motions of (trace on the states) x (integral over the box of 1/way^7).   python3 with_the_turns.py"""
from math import pi, gamma, exp
import numpy as np
half = sum(abs(m + 0.5)**-5 for m in range(-4000, 4000))                                           # over lines half an edge apart the integral across a half-turn is 2 pi/5 of this over (edge)^5
def shifts(X, Y, Z, N=14):
    n = np.arange(-N, N + 1, dtype=float); A, B, C = np.meshgrid(n*X, n*Y, n*Z, indexing='ij'); r = A*A + B*B + C*C; r[N, N, N] = np.inf; return X*Y*Z*float((r**-3.5).sum())
def half_turns(X, Y, Z):
    """about each edge: the ways are (m + 1/2) edge along it; across it the lines are half an edge apart both ways, so that the sum over lines makes the integral go over the whole plane once"""
    return sum(e*(2*pi/5)*half*e**-5 for e in (X, Y, Z))
def mirrors(X, Y, Z, N=60):
    """across each edge: in the mirror's plane half an edge along one of the two others (the tick takes the three into one another), any whole number along the other"""
    c = pi**0.5*gamma(3)/gamma(3.5); m = np.arange(-N, N) + 0.5; k = np.arange(-N, N + 1, dtype=float); out = 0
    for a, b in ((Y, Z), (Z, X), (X, Y)): P, Q = np.meshgrid(m*a, k*b, indexing='ij'); out += a*b*c*float(((P*P + Q*Q)**-3.0).sum())
    return out
def energy(X, Y, Z, families=3, parted=False, twice=False, lengths=False):
    S, H, M = shifts(X, Y, Z), half_turns(X, Y, Z), mirrors(X, Y, Z); F = families*8*16*2*(2 if twice else 1)*S
    # matter with a direction: 24 numbers for three copies, 16 products, two states of a hand; it is its own opposite, so half of all products: 8 x 16 x 2 for each copy. Turns have the trace 0 on it
    if not parted: b = 24*(5*S + 1*H + 3*M)
    else:
        # a sign on the records: twelve of the 24 change it. It sits on two of the three half-turns and on two of the three mirrors: 12 + 12 (sum of signs)
        t = lambda f: sum(f(*e) for e in ((1,),)) ; hs = [e*(2*pi/5)*half*e**-5 for e in (X, Y, Z)]; ms = one_mirror(X, Y, Z); sg = (1, -1, -1)
        b = 12*(5*S + H + 3*M) + 12*(5*shifts(X, Y, Z) + sum(s*h for s, h in zip(sg, hs)) + 3*sum(s*m for s, m in zip(sg, ms)))
    if lengths: b += 14*S + 2*H + 6*M*0 + 0
    return F - b
def one_mirror(X, Y, Z, N=60):
    c = pi**0.5*gamma(3)/gamma(3.5); m = np.arange(-N, N) + 0.5; k = np.arange(-N, N + 1, dtype=float); out = []
    for a, b in ((Y, Z), (Z, X), (X, Y)): P, Q = np.meshgrid(m*a, k*b, indexing='ij'); out.append(a*b*c*float(((P*P + Q*Q)**-3.0).sum()))
    return out
if __name__ == '__main__':
    S, H, M = shifts(1, 1, 1), half_turns(1, 1, 1), mirrors(1, 1, 1); print('equal edges: shifts %.2f, half-turns %.1f, mirrors %.1f' % (S, H, M))
    print('three copies: shifts alone %+.0f ; the force whole %+.0f ; parted by a sign %+.0f ; with matter counted twice, as B2080 had it: %+.0f and %+.0f' % (3*256*S - 24*5*S - 14*S, energy(1, 1, 1), energy(1, 1, 1, parted=True), energy(1, 1, 1, twice=True), energy(1, 1, 1, parted=True, twice=True)))
    need = lambda p: next(n for n in range(200) if energy(1, 1, 1, families=n, parted=p) > 0); print('copies needed before it is pushed open: whole', need(False), ', parted', need(True))
    rng = np.random.default_rng(1); P = rng.uniform(-1, 1, size=(400, 2)); e0 = energy(1, 1, 1); q0 = energy(1, 1, 1, parted=True)
    print('of 400 other shapes of the same volume, lower than equal edges: whole', sum(energy(exp(u), exp(v), exp(-u - v)) < e0 for u, v in P), ', parted', sum(energy(exp(u), exp(v), exp(-u - v), parted=True) < q0 for u, v in P))
