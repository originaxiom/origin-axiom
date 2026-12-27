"""M21, against B2124. (1) The ten tones by the operator of runs_sum.py. (2) The weight that the rule of B2123 gives to two records that are alike, for chance, for the opening and for the ten tones. (3) A coin for each letter: where the ten tones go. (4) How much the constant
wave is beside the peaks, before it is taken off. Floating point. No data.    python3 attack.py [planted]: the sign of the odd ones exchanged in (2), which must be caught"""
import sys
import numpy as np
from runs_sum import J, P, basis, det, em, L, root
PLANT = len(sys.argv) > 1; ref = {1: (13.77975, 17.73856, 19.42348), -1: (9.53370, 12.17301, 14.35851, 16.13807, 16.64426, 18.18092, 19.48471)}; ok = True
one = {(sg, r): root(.5 + 1j*r, sg) for sg in ref for r in ref[sg]}; worst = max(abs(v - .5 - 1j*r) for (sg, r), v in one.items()); ok &= worst < 2e-5; print('(1) ten tones of ten, off by %.0e at the most; at s = 1, with a plus, the determinant is %.0e' % (worst, abs(det(1 + 1e-9, 1))))
print('(2) the weight of two records that are alike, t(0), beside the largest weight, for everything that the sum gives back'); at0 = {}
def back(s, sg):
    w, v = np.linalg.eig(L(s)); m = np.argmin(abs(w - sg*(-1 if PLANT else 1))); f = v[:, m]; return f/max(abs(basis(np.linspace(0, 1, 101)) @ f)), abs(w[m] - sg)
def step(f, s, sg):                                                                          # t(x) - t(x + 1) = sign (x + 1)^(-2 s) t(1/(x + 1)): the rule of B2123 for one letter, without any sum
    F = lambda u: basis(u) @ f; k = np.arange(1, 41); go = lambda y: sg*(np.sum((y + k)**(-2*s)*F(1/(y + k))) + np.array([em(2*s + m, y + 41) for m in range(J)]) @ P @ f)
    return max(abs(go(y) - go(y + 1) - sg*(y + 1)**(-2*s)*F(np.array([1/(y + 1)]))[0]) for y in (.2, .5, .9))
for name, s, sg in [('chance', 1 + 1e-9, 1)] + [('the opening, half a zero of zeta', root(.25 + 1j*h/2, 1), 1) for h in (14.134725, 21.022040, 25.010858)] + [('a tone', one[sg, r], sg) for sg in ref for r in ref[sg]]:
    f, e = back(s, sg); v = abs(basis(np.array([0.])) @ f)[0]; at0.setdefault(name[:6], []).append(v); print('    %-33s %s  s = %.3f + %8.5f i   t(0) %.6f   one step off by %.0e' % (name, 'plus ' if sg > 0 else 'minus', complex(s).real, complex(s).imag, v, step(f, s, sg))); ok &= step(f, s, sg) < 1e-5
ok &= max(at0['a tone']) < 1e-4 and min(at0['chance'] + at0['the op']) > .05; s = one[1, 13.77975]; f, _ = back(s, 1); x = .3; k = np.arange(1, 10**5 + 1); print('    so at a tone the sum is a sum: with a plus, 10^5 terms just added up give t(0.3) back, off by %.0e' % abs(sum(np.sum((x + q)**(-2*s)*(basis(1/(x + q)) @ f)) for q in np.array_split(k, 10)) - (basis(np.array([x])) @ f)[0]))
print('(3) a coin for each letter, with the root of it, and no weight for the size: the tones followed from the one counting to the other'); drift = []
for sg in ref:
    row = []
    for r in ref[sg]:
        s = one[sg, r]
        for z in np.linspace(1, 2**-.5, 15)[1:]: s = root(s, sg, z)
        row.append('%.4f -> %.4f' % (r, s.imag)); drift.append(abs(s.imag - r))
    print('    %s: %s' % ('plus ' if sg > 0 else 'minus', '; '.join(row)))
print('    moved by %.4f to %.4f' % (min(drift), max(drift))); ok &= .001 < max(drift) < .01
print('(4) the part of the constant wave that is taken off, by the end that B2124 uses, beside a peak, which is about a half of the largest size')
for T in (1500, 16000):
    top = 2*np.log(T); u = np.linspace(0, top, 400001); w = np.cos(np.pi*u/2/top)**2*np.cosh(u/2)*(u[1] - u[0]); print('    trace up to %5d: %s; a peak %.1f; all terms by their sizes about %.0f' % (T, ', '.join('%.1f at %.2f' % (abs(2*np.sum(w*np.cos(r*u))), r) for r in (0, 5, 9.53, 13.78)), top/2, 2*np.sum(w)))
print('DECISIVE: every tone, with a plus as with a minus, has no weight where the two records are alike, and chance and the opening have; a coin moves the tones by less than a hundredth, and does move them: %s' % ('yes' if ok else 'NO')); sys.exit(0 if ok else 1)
