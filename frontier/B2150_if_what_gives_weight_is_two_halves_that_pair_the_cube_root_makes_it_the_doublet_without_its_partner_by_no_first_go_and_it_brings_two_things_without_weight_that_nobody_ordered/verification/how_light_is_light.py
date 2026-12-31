"""B2150, section 6, attacked by main: *if the pair is light against the room, only one kind pairs.*  How light has it to be?
The SM seat's rule: what binds is alike everywhere, at one place, and the law is stopped at L (in units of the curving). Its waves are not used here; the first terms at short times are made from the
curving alone, with matrices: for a field of spin a half with a label of spin j that is carried by the room, D D = - (steps)^2 + 6/4 x (curving) + what the label's carrying does to the spin.
No measured number.  python3 how_light_is_light.py     with `plant` the label is not carried, and the two borders are one"""
import itertools, sys
import numpy as np
PLANT = "plant" in sys.argv


def spin(j):
    d = int(2 * j + 1); m = [j - i for i in range(d)]; p = np.zeros((d, d), complex)
    for i in range(d - 1): p[i, i + 1] = np.sqrt(j * (j + 1) - m[i + 1] * (m[i + 1] + 1))
    return [(p + p.conj().T) / 2, (p - p.conj().T) / 2j, np.diag(m).astype(complex)]


def eps(i, j, k): return (i - j) * (j - k) * (k - i) / 2


def terms(j):
    """the numbers c0, c1, c2 of the sum over waves at short time t, for each number that matter carries: c0 + c1 t + c2 t t (evenly curved, - 1)"""
    n = int(2 * j + 1); S = [np.kron(s, np.eye(n)) for s in spin(.5)]; J = [np.kron(np.eye(2), s) * (0 if PLANT else 1) for s in spin(j)]; one = np.eye(2 * n)
    way = {(a, b): sum(1j * eps(a, b, c) * (S[c] + J[c]) for c in range(3)) for a, b in itertools.product(range(3), repeat=2)}          # what a small round does, in space of curving - 1
    lab = {(a, b): sum(1j * eps(a, b, c) * J[c] for c in range(3)) for a, b in itertools.product(range(3), repeat=2)}; sig = [2 * s for s in S]
    E = 1.5 * one + sum(.5 * (sig[a] @ sig[b]) @ lab[a, b] for a, b in itertools.product(range(3), repeat=2)) * -1        # - R/4 with R = - 6, and the label's part
    tr = lambda M: np.trace(M).real / n; R, Ric2, Riem2 = -6., 12., 12.
    return tr(one), tr(E + R / 6 * one), tr(.5 * E @ E + R / 6 * E + (R * R / 72 - Ric2 / 180 + Riem2 / 180) * one + sum(w @ w for w in way.values()) / 12)


def main():
    a, b = terms(.5), terms(1.5); print("the one family:  %.4f + %.4f t + %.4f t t\nthe two:         %.4f + %.4f t + %.4f t t" % (a + b)); d = b[2] - a[2]
    # the pull at strength one is the integral over s from 1/(L L) of s^(-7/2) (c0 + c1 s + c2 s s); a weight m takes off m m times the integral of s^(-5/2) c0
    lead, step = 2 * 2 / 5, 2 * 2 / 3; ahead = 2 * d / lead; edge = np.sqrt(2 * d / step) if d > 1e-12 else 0.
    print("the two are pulled more by %.3f / L^4; they stand alone up to a weight of %.4f / L" % (ahead, edge))
    for L in (3, 8, 32, 128): print("   L = %3d: alone up to %.3f of the curving; from there to 1 the pair is light against the room, and both kinds pair" % (L, edge / L))
    return abs(ahead - 5) < 1e-9 and abs(edge - 3 ** .5) < 1e-9


if __name__ == "__main__": ok = main(); print("exit", 0 if ok else 1); sys.exit(0 if ok else 1)
