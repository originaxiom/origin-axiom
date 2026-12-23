# B2050, main's own check of the step that carries the sign (the builder's step 7): z(s) = sum over whole j of
# (-1)^j sign(j + alpha) |j + alpha|^-s, continued by Hurwitz's zeta, is 1 at s = 0 for every alpha in (0, 1); and the
# continuation agrees with the direct sum where the sum converges (s = 2).
import mpmath as mp
mp.mp.dps = 40
def z_hurwitz(s, a):
    Z = mp.zeta
    return 2 ** (-s) * (Z(s, a / 2) - Z(s, (a + 1) / 2) + Z(s, (1 - a) / 2) - Z(s, (2 - a) / 2))
def z_direct(s, a, n=4000):
    return mp.nsum(lambda j: (-1) ** int(j) * mp.sign(j + a) * abs(j + a) ** (-s), [-mp.inf, mp.inf])
worst0, worst2 = 0, 0
for a in (mp.mpf('0.1'), mp.mpf('0.3'), mp.mpf('0.5'), mp.mpf('0.77'), mp.mpf('0.95')):
    z0 = z_hurwitz(0, a); d = abs(z_hurwitz(2, a) - z_direct(2, a))
    worst0 = max(worst0, abs(z0 - 1)); worst2 = max(worst2, d)
    print('alpha %s: z(0) = %s   |Hurwitz - direct| at s = 2: %s' % (mp.nstr(a, 3), mp.nstr(z0, 20), mp.nstr(d, 3)))
print('largest |z(0) - 1| = %s; largest disagreement at s = 2 = %s' % (mp.nstr(worst0, 3), mp.nstr(worst2, 3)))
