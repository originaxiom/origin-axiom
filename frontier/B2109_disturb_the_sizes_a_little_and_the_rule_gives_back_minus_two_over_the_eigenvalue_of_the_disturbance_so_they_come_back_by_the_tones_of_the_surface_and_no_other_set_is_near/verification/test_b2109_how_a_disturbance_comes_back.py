"""B2109: the chance to be met is harmonic; the two proofs as numbers; what turns with the direction is gone; the tones, and whose they are."""
import cmath, pathlib, subprocess, sys
from math import atan, pi, sinh, tanh
import pytest
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8'); OUT = (HERE/'come_back_out.txt').read_text(encoding='utf-8').splitlines()
np = pytest.importorskip('numpy'); pytest.importorskip('scipy'); pytest.importorskip('mpmath')
import along_the_rings as a, by_turns as t, come_back as c, pull, turned
def chance(z, n=720):
    """ways through z in n directions, evenly: the share of those with an end on either side of the line (the real diameter of the disc)"""
    e = lambda s: ((cmath.exp(1j*s) + z)/(1 + z.conjugate()*cmath.exp(1j*s))).imag > 0; return sum(e(pi*(k + .5)/n) != e(pi*(k + .5)/n + pi) for k in range(n))/n
def test_the_chance_to_be_met_is_harmonic():
    for r in (.4, 1.1): assert abs(chance(1j*tanh(r/2)) - 2/pi*atan(1/sinh(r))) < 4e-3
    z = 1j*tanh(.6); ring = [(tanh(.2)*cmath.exp(2j*pi*k/24) + z)/(1 + z.conjugate()*tanh(.2)*cmath.exp(2j*pi*k/24)) for k in range(24)]; assert abs(sum(chance(w) for w in ring)/24 - chance(z)) < 3e-3      # a point is the mean of the points round it
    z = 1j*tanh(.05); ring = [(tanh(.2)*cmath.exp(2j*pi*k/24) + z)/(1 + z.conjugate()*tanh(.2)*cmath.exp(2j*pi*k/24)) for k in range(24)]; assert chance(z) - sum(chance(w) for w in ring)/24 > .05                # and not where the line runs through
def test_two_proofs_and_one_number():
    assert all(abs(pull.by_the_formula(L) - 2/L) < 1e-6 for L in (2., 6.)) and abs(pull.by_hand(6.) - 2/6) < 2e-3
    for k in (2, 4, 6): s, folded, long, ends, m = t.of_a_form(k); assert abs(s - folded) < 1e-6 and abs(long - ends) < 1e-9 and abs(m - 2/(k*(k - 1))) < 1e-9
    s, folded, long, ends, m = t.of_a_wave('6'); assert abs(s - folded) < 1e-6 and abs(long - ends) < 1e-6 and abs(m + 1/3) < 1e-6
def test_what_turns_with_the_direction_is_gone():
    v = turned.back(6); d, e = v['l dearer, r cheaper'], v['l l r l r r dearer, its reverse cheaper']; assert [round(x) for x, y in d] == [1, 2, 1, 1, 0, 0] and max(abs(y) for x, y in d) < 1e-6 and e[4][0] == 6 and e[4][1] > .05 and abs(e[4][1] + e[5][1]) < 1e-6
def test_the_tones():
    r = subprocess.run([sys.executable, '-B', str(HERE/'come_back.py'), '7', '6'], capture_output=True, text=True, timeout=300); assert r.stdout.strip() == next(l for l in OUT if l.startswith('runs of up to  7, what tells'))
    w = {m: c.tones(m, 6) for m in (7, 9)}; first = {m: max(w[m]) for m in w}; assert 1/15 < first[9] < first[7] < .08 and not [x for x in w[9] if 1/39 < x < 1/26]             # 1/36, which main had in its forecast, is not there
    last = next(l for l in OUT if l.startswith('runs of up to 17')); v = sorted((float(x) for x in last.split('same sign')[1].split(';')[0].split()), reverse=True); assert all(abs(x*n - 1) < .08 for x, n in zip(v, (15, 28, 45, 66, 66)))
def test_whose_tones_they_are():
    I = {r: a.along(6, r) for r in a.RINGS}; assert abs(I['llrlrr'] - I['lrlrrl']) < 1e-9 if 'lrlrrl' in I else abs(a.along(6, 'lrlrrl') - I['llrlrr']) < 1e-9*abs(I['llrlrr']) + 1e-12
    assert abs(I['lllrlrr'].imag + I['lllrrlr'].imag) < 1e-9*abs(I['llrlrr']) + 1e-12 and abs(I['lllrrlrr'].imag) < 1e-9*abs(I['llrlrr']) + 1e-12                                       # a ring and its reverse; a ring that is its own
    w, V = a.by_the_rule(9); j = int(np.argmax(w)); x, y = np.array([I[r].imag for r in a.RINGS]), V[j]; assert np.corrcoef(x, y)[0, 1]**2 > .995 and '1.7956' in PAGE
def test_the_sealed_page():
    import hashlib; assert hashlib.sha256((HERE/'sealed'/'HOW_THE_SIZES_COME_BACK.md').read_bytes()).hexdigest() == '0f2cc08fab94f694e2c0622f1b75626ccc8f7de6f0757a03d7a2073dabcb9296' and '1/36 (eighteen)' in (HERE/'sealed'/'HOW_THE_SIZES_COME_BACK.md').read_text(encoding='utf-8') and '1/36' in PAGE
def test_the_plate():
    import plate_tones as q
    T = q.tones(); m = max(T); assert len(T) >= 6 and all(abs(x*d - 1) < .08 for x, d in zip(T[m], (15, 28, 45, 66, 66)))        # the five at the longest runs, within eight in a hundred of the fractions
    names, F = q.rings(); assert len(names) == 9 and all(len(a) == len(b) == 9 and max(abs(x - y) for x, y in zip(a, b)) < .01 for a, b in F.values())
    assert q.svg().strip() == (HERE.parent/'figures'/'the-sizes-ring.svg').read_text(encoding='utf-8').strip()
def test_on_a_closed_surface_by_counting():
    """Review 102, section 3a: the octagon's surface, closed ways up to the length 9; the kept runs go to 12.5"""
    pytest.importorskip('scipy'); import closed_surface as c; r = c.trial(9., 30, 6., 1, 1.); L = (HERE/'closed_surface_out.txt').read_text(encoding='utf-8').splitlines()
    assert "%d, asked those beyond 6: %d ; crossings over the known number %.4f" % (r[0], r[1], r[2]) in L[0] and abs(r[2] - 1) < .003 and r[5] > .9 and abs(r[3] - 1) < 1.5*r[4]
    for l in L[1:]: v, e = l.split('6 places: ')[1].split(',')[0].split(' +- '); assert abs(float(v) - 1) < float(e) < .05 and '1.015 +- 0.036' in PAGE
def test_the_third_way():
    """along a way of the even surface u1' = - (2 w - Laplace(w)) - 2 u1, and its mean is half of Laplace(w) less w: by numbers, for a w and a Laplace(w) that come round after one turn"""
    import numpy as np; t = np.linspace(0, 2*np.pi, 4001)[:-1]; w = 1.3 + np.cos(t); lap = .4 + 2*np.sin(2*t) - np.cos(3*t); s = 2*w - lap; k = np.fft.fftfreq(len(t), 1/len(t)); u1 = np.fft.ifft(-np.fft.fft(s)/(1j*k + 2)).real; assert abs((u1 + w - lap/2).mean()) < 1e-12
