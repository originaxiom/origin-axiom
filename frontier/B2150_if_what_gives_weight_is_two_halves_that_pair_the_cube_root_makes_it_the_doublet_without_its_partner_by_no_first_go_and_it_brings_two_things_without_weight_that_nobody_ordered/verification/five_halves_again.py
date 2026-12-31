"""B2150, section 7: main's own count of the light things of an own spin of five halves, by the way of B2149's two_or_four.py, which shares no step with the SM seat's program:
the room is the run done twice and closed, its group from SnapPy; a light thing is a class in H^1(room; the nine symmetric tables without trace of the four directions, with a phase).
ALL phases of the room are asked. Net three belong to the light hand (B2076), so a count of 3 is three and none, and 5 is four and one.   python3 five_halves_again.py [run,run ...]"""
import itertools, pathlib, sys, warnings
warnings.filterwarnings('ignore')
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(next(p for a in HERE.parents for p in a.glob('B2149_*/verification')) if len(sys.argv) < 3 else sys.argv[2]))
import two_or_four as W
eta = np.diag([1., -1, -1, -1]).reshape(16); B = []
for i in range(4):
    for j in range(i, 4): m = np.zeros((4, 4)); m[i, j] = m[j, i] = 1; B.append(m.reshape(16))
B = np.array(B); null = np.linalg.svd((B@eta)[None])[2][1:]; Q = np.linalg.qr((null@B).T)[0]                     # nine columns: symmetric, and without trace
def nine(A): return Q.T@np.kron(A, A)@Q
def ask(d):
    ms, t = tuple(d['run']), d['trace']
    for M, gens, rel, R in W.room(ms, d['closed']):
        if any(len(g) > 1 for g in gens) or max(np.abs(m).max() for m in R.values()) > 60: continue
        T = {g: nine(m) for g, m in R.items()}; far = 0
        for w in rel:
            P = np.eye(9)
            for c in w: P = P@T[c]
            far = max(far, np.abs(P - np.eye(9)).max())
        if far < 1e-7: break
    else: return None
    k = len(gens); one = {g: i for i, g in enumerate(gens)}; cols = W.last_two(np.array([[sum((c == g) - (c == g.swapcase()) for c in w) for g in gens] for w in rel]), t); out, worst, least, where = {}, 0., 1., []
    for m in itertools.product(*[range(g) for _, g in cols]):
        v = np.zeros(k, int)
        for a, (c, _) in zip(m, cols): v += a*np.array(c)
        ph = {g: np.exp(2j*np.pi*(v[i] % t)/t) for g, i in one.items()}; S = np.zeros((9*len(rel), 9*k), complex)
        for q, w in enumerate(rel):
            P = np.eye(9, dtype=complex)
            for c in w:
                i = one[c.lower() if c.lower() in one else c.upper()]; f = ph[gens[i]]*T[gens[i]]
                if c in one: S[9*q:9*q + 9, 9*i:9*i + 9] += P; P = P@f
                else: P = P@np.linalg.inv(f); S[9*q:9*q + 9, 9*i:9*i + 9] -= P
        s = np.linalg.svd(S, compute_uv=False); s = np.concatenate([s, np.zeros(max(0, 9*k - len(s)))])/s[0]; dim = 9*k - int((s > 1e-9).sum()) - 9; out[dim] = out.get(dim, 0) + 1
        a = np.sort(s); worst = max(worst, a[dim + 8]); least = min(least, a[dim + 9])
        if dim > 3: where.append(tuple(int(x) for x in v % t))
    return dict(sorted(out.items())), where, worst, least
if __name__ == '__main__':
    runs = [tuple(map(int, r.split('.'))) for r in (sys.argv[1] if len(sys.argv) > 1 else '1.1.1.1.1,2.2.2,1.1.1.1.2,2.2.3').split(',')]
    for d in W.D:
        if tuple(d['run']) in runs:
            r = ask(d); assert r, 'no shape with small numbers'
            print(','.join(map(str, d['run'])), 't=%d' % d['trace'], 'all %d phases of the room, by the number of light things: %s; more than three at %s | greatest nought %.0e, least other %.0e' % (d['trace']**2, r[0], r[1], r[2], r[3]), flush=True)
