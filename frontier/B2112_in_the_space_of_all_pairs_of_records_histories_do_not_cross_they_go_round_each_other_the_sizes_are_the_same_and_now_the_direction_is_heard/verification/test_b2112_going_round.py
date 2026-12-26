"""B2112: how often two rings go round each other, and what crossing has to do with it; the same sizes; what comes back, and the notes that crossing does not hear."""
import hashlib, pathlib, subprocess, sys
import pytest
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8'); OUT = (HERE/'go_round_out.txt').read_text(encoding='utf-8').splitlines()
np = pytest.importorskip('numpy'); pytest.importorskip('scipy'); pytest.importorskip('mpmath')
import both_kinds as b, go_round as g
R = ['lr', 'llr', 'lllr', 'llrr', 'llrlr', 'llrlrr', 'llrrlr', 'lllrr']
def test_going_round_and_crossing():
    for u in R:
        for v in R:
            if u == v: continue
            assert g.go_round(u, v) == g.go_round(v, u) >= 1 and g.cross(u, v) == 2*(g.go_round(u, v) + g.go_round(u, g.reversed_(v)))
        assert g.go_round(u, 'l'*8 + 'r') == u.count('l') and g.go_round(u, 'r'*8 + 'l') == u.count('r')
def test_the_same_sizes():
    m = 7; f, st = g.fixed(m); B = g.z.back(m); mu = g.z.balance(f, m, 1e-13)[1]; size = lambda v, w: v[g.z.places(w, m)].sum(); a, c = g.round_(mu, m), g.z.met((mu + mu[B])/2, m); q = [size(c, w)/size(a, w) for w in R]
    assert max(q) - min(q) < .012 and abs(size(f, 'llr') - size(f, 'rrl')) < 1e-9 and all(size(f, w)/g.z.curved(w) > .9 for w in R)
    k, _ = g.fixed(m, start=np.where(np.arange(2 << m) >> m == 0, 3., 1.)); assert abs(size(k, 'llrlrr') - size(f, 'llrlrr')) < 1e-6                                    # and from another start the same
def test_what_comes_back():
    for r in ('1', '9.5337'): L, t, u, x, y, m = b.wave(r); assert abs(t - u) < 1e-6 and abs(x - y) < 1e-12 and abs(m + 2/L) < 1e-6
    for k in (3, 9, 11): assert abs(b.form(k)[2] - 2/(k*(k - 1))) < 1e-6
def test_the_notes_that_crossing_does_not_hear():
    r = subprocess.run([sys.executable, '-B', str(HERE/'go_round.py'), '7', '16'], capture_output=True, text=True, timeout=300); new, old = r.stdout.split(), OUT[0].split(); assert len(new) == len(old) and all(x == y or abs(float(x) - float(y)) < 2e-4 for x, y in zip(new, old))
    v = [float(x) for x in next(l for l in OUT if l.startswith('runs of up to 11, what tells')).split('same sign')[1].split(';')[0].split()]; assert all(abs(x*n - 1) < .05 for x, n in zip(v, (15, 28, 36, 45, 55, 66)))
    tilt = [float(l.split('with the other')[1].split()[0]) for l in OUT[:3]]; assert tilt[0] > tilt[1] > tilt[2] and tilt[2] < -1.7 and '1.71' in PAGE
def test_the_sealed_page():
    t = (HERE/'sealed'/'THEY_GO_ROUND_EACH_OTHER.md').read_bytes(); assert hashlib.sha256(t).hexdigest() == 'd3ea8b65600d737de81b67e5a4cd0f6ff8bf3824b526782f26e4bb54496ba08d' and b'1/36 (weight eighteen) and 1/55' in t
def test_the_tilt_itself():
    """Review 102: l dearer by one and r cheaper by one, what comes back on the ring l l r; and it is another thing than the greatest tone"""
    import tilt; L = (HERE/'tilt_out.txt').read_text(encoding='utf-8').splitlines(); assert tilt.line(7) == L[1] and [l.split(': ')[1].split()[0] for l in L] == ['-1.487', '-1.726', '-1.935', '-2.091', '-2.252', '-2.400'] and '- 1.73, - 2.09 and - 2.40' in PAGE
