"""Machine check of the theorem on classical groups: adjoint matter in SU(N), SO(N) or Sp(N), any flat background of the
Gieseking group. Unknown net hands, one for each inequivalent component (odd under duality); the anomalies are linear in
them. For each choice of multiplicities: the kernel of (cubic tensor on the full Cartan torus, gauge-gravity) is computed,
and every element of it is tested for being vector-like (the weights of its left-handed content symmetric). No data."""
import itertools
import numpy as np

def wt_U(n, off, D):  return [np.eye(D)[off + k] for k in range(n)]
def wt_form(m, off, D):                     # weights of the vector of SO(m) or Sp(m): +-e_k, and 0 for odd m
    w = [s * np.eye(D)[off + k] for k in range(m // 2) for s in (1, -1)]
    return w + ([np.zeros(D)] if m % 2 else [])
def sym(ws):  return [ws[i] + ws[j] for i in range(len(ws)) for j in range(i, len(ws))]
def alt(ws):  return [ws[i] + ws[j] for i in range(len(ws)) for j in range(i + 1, len(ws))]
def tens(a, b, s=1): return [x + s * y for x in a for y in b]

def components(kind, ns, ms):
    """[(name, weights of H on the multiplicity space)] with an independent net hand each"""
    D = sum(ns) + sum(m // 2 for m in ms); D = max(D, 1); off, U, F = 0, [], []
    for n in ns: U.append(wt_U(n, off, D)); off += n
    for m in ms: F.append(wt_form(m, off, D)); off += m // 2
    C = [('V%d x V%d*' % (i, j), tens(U[i], U[j], -1)) for i in range(len(U)) for j in range(i + 1, len(U))]
    if kind != 'SU':
        C += [('V%d x V%d' % (i, j), tens(U[i], U[j])) for i in range(len(U)) for j in range(i + 1, len(U))]
        for i in range(len(U)):
            a, b = (sym, alt) if kind == 'SO' else (alt, sym)
            C += [('Alt2 V%d' % i, a(U[i])), ('Sym2 V%d' % i, b(U[i]))]
            C += [('V%d x W%d' % (i, a_), tens(U[i], F[a_])) for a_ in range(len(F))]
    return D, [(n, w) for n, w in C if w]

def anomaly(ws, D, trace):
    if not ws: return np.zeros(D ** 3 + D)
    W = np.array(ws)
    if trace is not None: W = W - np.outer(W @ trace, trace) / (trace @ trace)      # SU(N): the torus with no overall phase
    return np.concatenate([np.einsum('ni,nj,nk->ijk', W, W, W).ravel(), W.sum(0)])

def vectorlike(coef, C):
    """the left-handed content's weights, with multiplicity, symmetric under -1"""
    mult = {}
    for c, (_, ws) in zip(coef, C):
        for w in ws:
            k = tuple(np.round(w, 6) + 0.0); mk = tuple(np.round(-w, 6) + 0.0)
            mult[k] = mult.get(k, 0) + c; mult[mk] = mult.get(mk, 0) - c              # mu with net hand c = -mu with -c
    return max((abs(v) for v in mult.values()), default=0) < 1e-7

def run():
    n_cases = bad = nontrivial = 0
    for kind in ('SU', 'SO', 'Sp'):
        for k in (1, 2, 3):
            for ns in itertools.combinations_with_replacement((1, 2, 3, 4), k):
                fs = [()] if kind == 'SU' else [m for q in (0, 1, 2) for m in itertools.combinations_with_replacement((1, 2, 3, 4, 5) if kind == 'SO' else (2, 4), q)]
                for ms in fs:
                    D, C = components(kind, ns, ms)
                    if not C: continue
                    tr = None
                    if kind == 'SU':
                        dims = [2, 3, 4][:k]; tr = np.concatenate([d * np.ones(n) for d, n in zip(dims, ns)])
                    A = np.array([anomaly(w, D, tr) for _, w in C]).T
                    _, sv, vh = np.linalg.svd(A); r = int((sv > 1e-8 * max(1, sv[0])).sum()); ker = vh[r:]
                    n_cases += 1; nontrivial += len(ker) > 0
                    if any(not vectorlike(v, C) for v in ker): bad += 1; print('  COUNTEREXAMPLE', kind, ns, ms)
    print("classical groups: %d choices of multiplicities; %d with an anomaly-free combination of net hands, vector-like in "
          "every one; counterexamples %d" % (n_cases, nontrivial, bad))
    return bad
if __name__ == '__main__':
    raise SystemExit(run())
