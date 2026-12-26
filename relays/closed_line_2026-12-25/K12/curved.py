"""K12: the number E of a curved closed history with a sign on its records. Heavy waves of matter that hear the sign, less those that do not, summed over the closed paths of the two-sided space:
  S(t) = sum over closed paths g, both ways round and with all powers, of (sign(g) - 1) l0 w(angle, t) exp(-l^2/4t) / ( sqrt(4 pi t) 2 (cosh l - cos angle) ),
  w = exp(-t) + cos  for matter as forms;  exp(-4t) + 2 cos exp(-3t) + cos 2angle  for the second part of matter with a direction (spin 3/2 beside).
E = (1/3 pi) integral dt/t S(t).  It is what one generation's heavy waves add to an inverse strength, for each unit of index that hears the sign: (1, 2, 2/5) for strong, weak, charge.
Paths from SnapPy up to a length; the end of the integral from the slowest fall seen. Checks: the same sum without a sign has to come to one constant function. Floating point; no data.
    python3 curved.py RUN LENGTH"""
import warnings; warnings.filterwarnings('ignore')
import itertools, pathlib, sys
import numpy as np
from scipy.special import exp1
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent/'K10/first'))
import snappy
from how_many import twice
def paths(run, cut):
    M = snappy.Manifold('b++' + twice(run)); M.dehn_fill((0, 1))
    for k in range(40):
        try: S = M.length_spectrum(cut, grouped=False, include_words=True); break
        except RuntimeError: M.randomize()
    G = M.fundamental_group(False, False, False); g = G.generators(); R = G.relators()
    ex = lambda w: np.array([sum((c == x) + (c == x.upper()) for c in w) % 2 for x in g]); rel = [ex(r) for r in R]; signs = [s for s in itertools.product((0, 1), repeat=len(g)) if any(s) and all(r @ s % 2 == 0 for r in rel)]
    return float(M.volume()), np.array([complex(x.length) for x in S]), np.array([[(-1)**int(ex(x.word) @ s) for x in S] for s in signs])
def table(L, chi):
    """every closed path with its powers: length, angle, length of the path once, sign"""
    top = L.real.max(); rows = [(n*z.real, n*z.imag, z.real, c**n) for z, c in zip(L, chi) for n in range(1, int(top/z.real + 1e-9) + 1)]; return np.array(rows).T
def total(tab, weight, t):
    l, a, l0, c = tab; return 2*np.sum(c*l0*weight(a, t)/(2*(np.cosh(l) - np.cos(a)))*np.exp(-l*l/4/t))/np.sqrt(4*np.pi*t)
W = {'forms': lambda a, t: np.exp(-t) + np.cos(a), 'spin 3/2': lambda a, t: np.exp(-4*t) + 2*np.cos(a)*np.exp(-3*t) + np.cos(2*a)}
def number(d, w, t1):
    """the integral over ln t to t1, begun where the shortest path is not yet heard, and what is left if the sum goes on falling as between .8 t1 and t1"""
    low = min(.01, (d[0].min()/14)**2); ts = np.exp(np.linspace(np.log(low), np.log(t1), int(40*np.log(t1/low)) + 1)); y = np.array([total(d, w, t) for t in ts]); a, b = total(d, w, .8*t1), y[-1]
    rate = np.log(abs(a/b))/(.2*t1) if a*b > 0 else 0; end = b*np.exp(rate*t1)*exp1(rate*t1) if rate > .4 else np.nan; return np.trapezoid(y, np.log(ts))/(3*np.pi), end/(3*np.pi), rate
if __name__ == '__main__':
    run, cut = sys.argv[1], float(sys.argv[2]); t1 = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0; V, L, signs = paths(run, cut); one = table(L, np.ones(len(L))); f = lambda t: V*np.exp(-t)/(4*np.pi*t)**1.5 + np.exp(-t)*total(one, lambda a, t: 1, t)
    print('%s  volume %.4f, %d closed paths up to %.1f; constant functions: %s' % (run, V, len(L), cut, ' '.join('%.3f' % f(t) for t in (.6, .8, 1.0))))
    H = np.eye(2, dtype=int)
    for m in run.replace('F', 'LP'): H = H @ (np.array([[1, 0], [1, 1]]) if m == 'L' else np.array([[0, 1], [1, 0]]))
    kept = sum(((H.T @ np.array(s) - np.array(s)) % 2 == 0).all() for s in ((1, 0), (0, 1), (1, 1))); print('   signs on the two records that the run keeps: %d of 3' % kept); rows = []
    for chi in signs:
        d = table(L, chi); d[3] -= 1; rows.append({n: number(d, w, t1) for n, w in W.items()})
    def same(r, q): return abs(r['forms'][0] - q['forms'][0]) < 2e-3
    for r in sorted(rows, key=lambda r: r['forms'][0]):
        twins = sum(same(r, q) for q in rows) - 1; a, b = r['forms'], r['spin 3/2']                    # the turn exchanges two signs that the run does not keep, and these have equal numbers
        if kept == 1 and twins: print('   exchanged with another by the run (equal numbers, forms %.4f): not on the records of the history' % (a[0] + a[1])); continue
        assert kept in (1, 3); print('   kept: E of the forms %.4f (of it the end %.4f, falling by %.1f); of the rest %.4f (%.4f, %.1f); with a direction %.4f' % (a[0] + a[1], a[1], a[2], b[0] + b[1], b[1], b[2], a[0] + a[1] + b[0] + b[1]))
