"""K4, second computation: every hand used in this package, a second way: counted at the two special points of the
closed space instead of at the open end.  No data.

The first way is B2053's rule at the open end: a state of phase theta has the net hand -S(theta)/2,
S = sgn sin 2 pi (theta + b) + sgn sin 2 pi (theta - b); B2064's theorem 2 says the closing along T T keeps it.

The second way.  B2064, section 3, in words: near a special point T acts on spin and state by a constant matrix M,
and the point counts (1/n) times the sum over odd m below 2n of  tr(M^m) / |det(1 - T^m)|,  both points alike.
The matrices are worked out here (the record's own script for this was not opened):
  - On the end, T is the glide (x, y) -> (x + 1/2, -y), x along T T and y along l.  The disc that is put in has the
    edge x in R / n Z, so T turns the disc by pi / n and turns the axis over:  T = -C_n on the three directions, C_n the
    rotation by pi + pi / n about the axis.  For odd m:  |det(1 - T^m)| = 8 cos^2(m (pi + pi / n) / 2).
  - On the spin, T is  eps i (the lift of C_n),  eps = +1 or -1:  tr = (eps i)^m 2 cos(m (pi + pi / n) / 2).
  - On the state of weight phase phi:  X = e(phi) i U,  U with the angles +-b:  tr = i^m e(m phi) 2 cos(2 pi m b).
  So the two points together give
        H(phi) = (eps / n) sum over odd m < 2n of  (-1)^((m-1)/2) e(m phi) cos(2 pi m b) / sin(pi m / 2n).
The sign eps of the spin's lift at the point is not derived here.  It is set once, by one state: the neutral one on an
unturned run with no axis (n = 1, b = 0, phi = 0), which gives eps = -1.  Every other value is then a test.

Floats: the sums are computed with mpmath at 40 digits; kept is only whether each differs from the rule's whole number
by less than 1e-30.
"""
import pathlib
import sys
from fractions import Fraction as Q

import mpmath as mp

HERE = pathlib.Path(__file__).resolve().parent
mp.mp.dps = 40
half = Q(1, 2)
LEAST = [('none', Q(0), 1), ('a quarter', Q(1, 8), 2), ('a third', Q(1, 6), 3)]


def sg(x):
    x = x % 1
    return 0 if x in (0, half) else (1 if x < half else -1)


def rule(phi, b):
    theta = Q(1, 4) + phi
    return Q(-(sg(theta + b) + sg(theta - b)), 2)


def at_the_points(k, n, b, eps=-1):
    s = mp.mpc(0)
    for m in range(1, 2 * n, 2):
        s += (-1) ** ((m - 1) // 2) * mp.expjpi(mp.mpf(m * k) / n) * mp.cos(2 * mp.pi * m * mp.mpf(b.numerator) / b.denominator) \
            / mp.sin(mp.pi * m / (2 * n))
    return eps * s / n


def main():
    out = []
    say = out.append
    say('K4 second computation: the hands at phase 1/4 + k/2n, by the rule at the open end and by the two special points.')
    one = at_the_points(0, 1, Q(0), eps=1)
    say('the sign: the neutral state, no turn, no axis, with eps = +1 gives %+d; the rule gives %+d; so eps = -1'
        % (int(mp.nint(one.real)), int(rule(Q(0), Q(0)))))
    assert abs(one - 1) < mp.mpf(10) ** -30 and rule(Q(0), Q(0)) == -1
    say('turn | m | n | phases k/2n tested | agree | hands -1, 0, +1 among them | the largest difference')
    total = agree_total = 0
    for name, b, n0 in LEAST:
        for m in range(1, 14, 2):
            n = n0 * m
            agree = 0
            worst = mp.mpf(0)
            tally = {-1: 0, 0: 0, 1: 0}
            for k in range(2 * n):
                h = at_the_points(k, n, b)
                r = rule(Q(k, 2 * n), b)
                assert r.denominator == 1
                d = abs(h - int(r))
                worst = max(worst, d)
                agree += d < mp.mpf(10) ** -30
                tally[int(r)] += 1
            total += 2 * n
            agree_total += agree
            say('%-9s | %2d | %2d | %3d | %3d | %2d, %2d, %2d | %s'
                % (name, m, n, 2 * n, agree, tally[-1], tally[0], tally[1], 'below 1e-30' if worst < mp.mpf(10) ** -30 else 'NOT below 1e-30'))
            assert agree == 2 * n
            assert tally[-1] == m and tally[1] == m
    say('together: %d of %d values agree.  On the axis m times the least one, m phases have the still field\'s hand, m the'
        ' other, and the rest none.' % (agree_total, total))
    say('On the least axis (m = 1) the sum is  -(1/n) sum over odd m of e(m k / 2n):  -1 at k = 0, +1 at k = n, 0 elsewhere.')
    text = '\n'.join(out) + '\n'
    (HERE / 'hands_two_ways_out.txt').write_text(text)
    sys.stdout.write(text)


if __name__ == '__main__':
    main()
