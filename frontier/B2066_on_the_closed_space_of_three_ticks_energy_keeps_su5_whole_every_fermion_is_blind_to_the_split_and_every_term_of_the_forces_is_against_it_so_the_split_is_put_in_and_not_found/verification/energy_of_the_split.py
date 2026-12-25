"""Does the energy put a sign on the fibre of the closed space of three ticks? The space is flat (crystal_of_three_ticks.py), so the energy of massless fields at one loop is a sum over the group: for a boson minus the sum over g other than 1 of
(trace of g on its polarisations) x (sign of g on its SU(5) component) x the integral of 1 / |x - g x|^7 over the space; seven = four dimensions beside the three. All terms finite but the one of minus one, which carries no sign and is the same for every field on the fibre. No data.
A half-turn with shift d along its axis: 2 pi / (5 d^5) for each cross-section. A mirror with a shift of length r in its plane: (16/15) / r^6 for each unit of the plane. Common factor left out."""
import itertools, math
import numpy as np
def J(X, Y, Z, N=200):
    s = lambda L: 2*math.pi/5*L**-4*62*1.03692775514337; m, n = np.arange(-N, N) + .5, np.arange(-N, N + 1)                        # sum over the half-odd m of |m|^-5 = 2 (2^5 - 1) zeta(5)
    g = lambda P, Q: P*Q*16/15*float(np.sum(((m[:, None]*P)**2 + (n*Q)**2)**-3))
    return {'x': s(X), 'y': s(Y), 'z': s(Z)}, {'x': g(Y, Z), 'y': g(Z, X), 'z': g(X, Y)}
def cost(X, Y, Z, turn=1, mirror=3):                                                               # what a boson with the parity k has more than one without a sign; five polarisations: 2 + trace on the three directions
    s, m = J(X, Y, Z); w = {k: turn*s[k] + mirror*m[k] for k in 'xyz'}; return {k: 2/8*sum(w[j] for j in 'xyz' if j != k) for k in 'xyz'}      # the parity k is +1 on the turn about k and -1 on the other two
types = [t for t in itertools.product(range(6), repeat=4) if sum(t) == 5 and t[1] % 2 == t[2] % 2 == t[3] % 2]      # how many of the five carry no sign, the parity x, y, z; determinant one
kind = lambda t: (t[0],) + tuple(sorted(t[1:], reverse=True)); pairs = lambda t: (2*(t[0]*t[1] + t[2]*t[3]), 2*(t[0]*t[2] + t[1]*t[3]), 2*(t[0]*t[3] + t[1]*t[2]))
energy = lambda t, d: sum(p*d[k] for p, k in zip(pairs(t), 'xyz'))
def table(L): d = cost(*L); rows = {}; [rows.__setitem__(kind(t), min(rows.get(kind(t), 9e99), energy(t, d))) for t in types]; return d, rows
NAME = {(5, 0, 0, 0): 'SU(5) whole', (1, 4, 0, 0): '4 + 1', (3, 2, 0, 0): '3 + 2', (0, 3, 1, 1): '3 + 1 + 1', (1, 2, 2, 0): '2 + 2 + 1', (2, 1, 1, 1): '2 + 1 + 1 + 1'}
if __name__ == '__main__':
    print('fields on the fibre with nothing along the run: %d, of %d kinds' % (len(types), len({kind(t) for t in types})))
    print('bosons with a sign, for the parities x, y, z:', {NAME[kind(t)]: pairs(t) for t in types if t[1] >= t[2] >= t[3]})
    for L in ((1, 1, 1), (1, 1, 2), (1, 2, 3), (1, 1, .5), (1, 3, .4)):
        d, rows = table(L); print('lengths %-11s a boson with a parity costs %s; above SU(5) whole: %s' % (L, ' '.join('%s %.1f' % i for i in d.items()), '; '.join('%s %.1f' % (NAME[k], e) for k, e in sorted(rows.items(), key=lambda x: x[1]))))
    d = cost(1, 1, 1, 1, -1); print('a field without spin that T turns round, equal lengths: a parity costs %.1f; so that many full sets of SU(5) would outweigh its forces: %d' % (d['x'], math.ceil(cost(1, 1, 1)['x']/-d['x'])))
    best = {}
    for t in types: best.setdefault(pairs(t)[0], set()).add(NAME[kind(t)])
    print('if just one parity were favoured: bosons that carry it alone, by kind:', {NAME[kind(t)]: pairs(t)[0] for t in types if t[2] == t[3] == 0})
