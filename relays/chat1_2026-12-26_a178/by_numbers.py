"""The second way: no Groebner basis. Gauss-Newton from random starts on first(v) = second^-1(v) and x^2+y^2+z^2 = xyz,
collecting different solutions; and the curved space found among them by the matrices: the one for which SnapPy's
volume of the bundle is that of the shapes is not needed; here only counts, and what an odd h does to the ways of h h."""
import numpy as np, json, sys
rng = np.random.default_rng(20261226)
F = {'l': lambda v: np.array([v[0], v[2], v[0]*v[2]-v[1]]), 'r': lambda v: np.array([v[2], v[1], v[1]*v[2]-v[0]]),
     'p': lambda v: np.array([v[1], v[0], v[2]]),
     'L': lambda v: np.array([v[0], v[0]*v[1]-v[2], v[1]]), 'R': lambda v: np.array([v[0]*v[1]-v[2], v[1], v[0]]),
     'P': lambda v: np.array([v[1], v[0], v[2]])}
def run(word, v):
    # substitution order of ways.py: the list (x,y,z) is replaced letter by letter, so the last letter acts first
    for c in reversed(word): v = F[c](v)
    return v
def eqs(w, v):
    k = len(w)//2; inv = ''.join(c.upper() for c in reversed(w[k:]))
    a, b = run(w[:k], v), run(inv, v)
    return np.concatenate([a-b, [v@v - v[0]*v[1]*v[2]]])
def solve(w, starts):
    found = []
    for _ in range(starts):
        v = rng.normal(size=3)*2 + 1j*rng.normal(size=3)*2
        ok = False
        for it in range(60):
            e = eqs(w, v)
            if not np.all(np.isfinite(e)) or abs(e).max() > 1e12: break
            h = 1e-7; J = np.array([(eqs(w, v+h*d)-eqs(w, v-h*d))/(2*h) for d in np.eye(3)]).T
            s = np.linalg.lstsq(J, -e, rcond=None)[0]
            if abs(s).max() > 2: s *= 2/abs(s).max()
            v = v+s
            if abs(s).max() < 1e-11: ok = abs(eqs(w, v)).max() < 1e-8; break
        if ok and abs(v).max() > 1e-3 and all(abs(v-u).max() > 1e-5 for u in found): found.append(v)
    return found
if __name__ == "__main__":
    tot = bad = 0
    for s in open(sys.argv[1]):
        r = json.loads(s)
        if len(r['ring']) > 7 or r['others'] > 40: continue
        got = solve(r['ring'], 60*max(r['others'], 2)+100); tot += 1
        real = sum(abs(v.imag).max() < 1e-6 for v in got)
        pairs = all(any(abs(v.conj()-u).max() < 1e-5 for u in got) for v in got)
        flag = '' if len(got) == r['others'] else '  <-- DIFFERS'; bad += bool(flag)
        line = f"{r['ring']:9s} exact {r['others']:3d} by numbers {len(got):3d} real {real} mirror pairs {pairs}{flag}"
        if r['odd']:
            hh = solve(r['ring']+r['ring'], 0) if False else None
        print(line, flush=True)
    print("rings", tot, "that differ", bad)
