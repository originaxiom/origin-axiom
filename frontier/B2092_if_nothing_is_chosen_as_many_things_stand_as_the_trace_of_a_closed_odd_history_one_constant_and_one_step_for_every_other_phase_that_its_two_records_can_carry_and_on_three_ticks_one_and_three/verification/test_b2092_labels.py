"""B2092: the program; the loop; the proof's two vectors on single histories; the bounds; the seal."""
import hashlib, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8')
import labels as u
def test_the_program():
    r = subprocess.run([sys.executable, '-B', str(HERE/'labels.py')], capture_output=True, text=True, timeout=600); assert r.returncode == 0 and r.stdout == (HERE/'labels_out.txt').read_text(encoding='utf-8') and ' 0 against' in r.stdout
def test_the_loop():
    l = (1, 2, -1, -2); assert u.into(u.MOVES['L'], l) == l == u.into(u.MOVES['l'], l) and u.into(u.MOVES['P'], l) == tuple(-x for x in reversed(l)) and u.into(u.run('LLPLP' + 'LP'), l) == tuple(-x for x in reversed(l))
def test_the_two_vectors():
    """for a label that is not empty the trivial step is left, and the loop's differences are taken to their opposite"""
    for s in ('LLP', 'LPLPLP', 'LLLLLP', 'lP' + 'LLLP' + 'LP'):
        f = u.run(s); H = u.matrix(f); t = abs(H[0][0] + H[1][1])
        if t < 2: continue
        p, z = u.prime(t); seen = 0
        for i in range(t):
            for j in range(t):
                c = (pow(z, i, p), pow(z, j, p)); im = [u.fox(f[k], c, p) for k in (1, 2)]
                if c == (1, 1) or any(im[k][1] != c[k] for k in (0, 1)): continue
                T = [r[0] for r in im]; b = [(c[0] - 1) % p, (c[1] - 1) % p]; v = u.fox((1, 2, -1, -2), c, p)[0]; seen += 1
                assert [sum(T[r][k]*b[k] for k in (0, 1)) % p for r in (0, 1)] == b and [sum(v[r]*T[r][k] for r in (0, 1)) % p for k in (0, 1)] == [-x % p for x in v] and any(b) and any(v)
        assert seen == t - 1
def test_the_bounds():
    """a run of trace nothing is left out; an add from the left moves the loop"""
    assert sum(u.matrix(u.run('P'))[i][i] for i in (0, 1)) == 0 and u.into({1: (1,), 2: (1, 2)}, (1, 2, -1, -2)) != (1, 2, -1, -2)
def test_the_seal():
    h = 'b4bcf4166fc100b0d4ce9e4390f16a34b05901479f60a176fa279ba990e23187'; assert hashlib.sha256((HERE/'sealed'/'WHAT_STANDS_UNCHOSEN_A_PROOF.md').read_bytes()).hexdigest() == h and h in PAGE
