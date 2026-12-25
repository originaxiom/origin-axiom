"""The one case that passes (P-905), by hand, in exact fractions. E8 with the common point in the SU(2) whose triplet is SU(3)'s: 248 = (78, spin 0) + (27, spin 1) + (27bar, spin 1) + (1, spins 1 and 2). E6 left at Spin(10) x U(1): 27 = 16 at x, 10 at -2x, 1 at 4x; 78 = 45 and 1 at 0, 16 at -3x and its conjugate. The run turns the cube by a third. No data.
Waves of a field with spin k/2 on the fibre at phase th: 1/2 sum over the k + 1 states of sgn sin 2 pi (th + 2 b m + b) + sgn sin 2 pi (th + 2 b m - b), b = 1/6."""
from fractions import Fraction as Q
h = Q(1, 2); sg = lambda t: 0 if t % 1 in (0, h) else 1 if t % 1 < h else -1; b = Q(1, 6)
def waves(j, th): return Q(sum(sg(th + b + 2*b*m) + sg(th - b + 2*b*m) for m in range(-j, j + 1)), 2)
def wall(j, th): return any((th + s*b + 2*b*m) % 1 in (0, h) for m in range(-j, j + 1) for s in (1, -1))
FIELDS = [('16 of the 27', 16, 1, 1), ('10 of the 27', 10, 1, -2), ('1 of the 27', 1, 1, 4), ('16 of the 78', 16, 0, -3)]
def content(x): return {n: waves(j, q*x) for n, d, j, q in FIELDS}
INDEX = {16: 2, 10: 1, 1: 0}                                                                       # Spin(10)'s index of the 16, the 10 and the 1
def anomalies(x): c = content(x); return tuple(int(sum(f(d, q)*c[n] for n, d, j, q in FIELDS)) for f in (lambda d, q: d*q, lambda d, q: d*q**3, lambda d, q: INDEX[d]*q))      # with gravity, the cube, with Spin(10)
if __name__ == '__main__':
    N = 720; good = []; last = None; runs = []
    for k in range(1, N):                                                                          # 3x = k/(2 N) + a hair: open cells of width 1/N
        y = Q(2*k + 1, 2*N); x = y/3; c = content(x); ok = len(set(c[n] for n, *_ in FIELDS[:3])) == 1 and c['16 of the 27'] != 0 and c['16 of the 78'] == 0
        if ok and (not runs or runs[-1][1] != k): runs.append([k, k + 1, c['16 of the 27']])
        elif ok: runs[-1][1] = k + 1
    print('one whole 27 of one hand and nothing from the 78 for 3x in:', [(str(Q(a, N)), str(Q(e, N)), 'hand %+d' % s) for a, e, s in runs])
    print('hand of a triplet = minus the sign of sin 2 pi (3 th), at 700 angles:', all(waves(1, Q(2*k + 1, 1400)) == -sg(3*Q(2*k + 1, 1400)) for k in range(700) if not wall(1, Q(2*k + 1, 1400))))
    for y in (Q(7, 20), Q(1, 3) - Q(1, 500), Q(3, 8) + Q(1, 500), Q(3, 40)): print('at 3x = %s: %s; anomalies with gravity, of the cube, with Spin(10): %s' % (y, {n: str(v) for n, v in content(y/3).items()}, anomalies(y/3)))
    print('closing along T T: every phase must be an odd multiple of 1/4n for the doublet to go over; the forces that are left have phase 0:', [n for n in range(1, 200) if (4*n*b) % 2 == 1 and (4*n*(-b)) % 2 == 1], 'are the orders up to 199 at which phase 0 goes over on a third of a turn')
