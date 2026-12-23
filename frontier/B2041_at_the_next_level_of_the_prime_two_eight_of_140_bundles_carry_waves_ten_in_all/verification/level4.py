"""B2041: zero modes of the figure-eight's Dirac operator in every irreducible flat bundle through (its image in SL(2, O/4)) x 2T. The list is fixed by the group, before any run."""
import glob, itertools, json, os, sys, numpy as np
from collections import defaultdict
from multiprocessing import Pool
sys.dont_write_bytecode = True; HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..', '..')
for b in ('B2035', 'B2038'): sys.path.insert(0, glob.glob(os.path.join(R, b+'_*', 'verification'))[0])
def group4():
    m = lambda x, y: ((x[0]*y[0]-x[1]*y[1]) % 4, (x[0]*y[1]+x[1]*y[0]-x[1]*y[1]) % 4); ad = lambda x, y: ((x[0]+y[0]) % 4, (x[1]+y[1]) % 4); ng = lambda x: (-x[0] % 4, -x[1] % 4)
    mm = lambda g, h: tuple(ad(m(g[i], h[j]), m(g[i+1], h[j+2])) for i in (0, 2) for j in (0, 1)); o, e, w = (0, 0), (1, 0), (0, 1); a, b, I = (e, e, o, e), (e, o, ng(w), e), (e, o, o, e)
    S = {I: 0}; L = [I]; i = 0
    while i < len(L):
        for h in (a, b):
            k = mm(L[i], h)
            if k not in S: S[k] = len(L); L.append(k)
        i += 1
    n = len(L); left = lambda h: np.array([S[mm(h, g)] for g in L]); right = lambda h: np.array([S[mm(g, h)] for g in L]); minus = tuple(ng(c) for c in I); return L, S, mm, left(a), left(b), right, minus
def irreps():
    L, S, mm, la, lb, right, minus = group4(); n = len(L); rng = np.random.default_rng(4); H = np.zeros((n, n), complex)
    for h in L[:]:                                                        # a random hermitian element of the right action: it commutes with the left one
        c = rng.normal()+1j*rng.normal(); P = np.zeros((n, n), complex); P[right(h), np.arange(n)] = c; H += P
    H = H+H.conj().T; w, V = np.linalg.eigh(H); A = np.zeros((n, n)); A[la, np.arange(n)] = 1; B = np.zeros((n, n)); B[lb, np.arange(n)] = 1; out = {}; i = 0
    lm = np.array([S[mm(minus, g)] for g in L]) if minus in S else None
    while i < n:
        j = i
        while j < n and abs(w[j]-w[i]) < 1e-8: j += 1
        Q = V[:, i:j]; a, b = Q.conj().T@A@Q, Q.conj().T@B@Q; key = tuple(np.round([len(a), np.trace(a), np.trace(a@b), np.trace(a@b@b), np.trace(a@a), np.trace(a@a@b), np.trace(a@b@a@a@b), np.trace(a@np.linalg.inv(b)), np.trace(a@a@b@b)], 5)+0.)
        if key not in out: P = np.zeros((n, n)); P[lm, np.arange(n)] = 1; out[key] = ({"a": a, "b": b}, int(round((np.trace(Q.conj().T@P@Q)/len(a)).real)))
        i = j
    return n, sorted(out.values(), key=lambda t: (len(t[0]["a"]), -t[1], tuple(np.round([np.trace(t[0]["a"]).real, np.trace(t[0]["a"]@t[0]["b"]).real], 4))))
def job(x):
    from dirac import smallest
    f, i, F, E = x; Rr = {k: np.kron(F[k], E[k]) for k in ("a", "b")}; d = len(Rr["a"]); cut = {1: 16., 2: 15., 3: 14., 4: 13., 5: 13., 6: 12.}.get(d, 11.); s = smallest(Rr, 0., cut, .74, 11, 36, 5); return f, i, d, cut, [float(v) for v in s]
if __name__ == "__main__":
    import table as T
    n, irr = irreps(); print("image of the group in SL(2, O/4): order", n, "| irreducible representations (dimension, sign of -1, trace of the meridian):", [(len(e["a"]), s, complex(np.round(np.trace(e["a"]), 3))) for e, s in irr], "| squares sum to", sum(len(e["a"])**2 for e, s in irr), flush=True)
    J = [(f, i, T.FAM[f], e) for i, (e, s) in enumerate(irr) for f in T.FAM]; J.sort(key=lambda x: len(x[2]["a"])*len(x[3]["a"])); out = []
    with Pool(4) as p:
        for f, i, d, cut, s in p.imap(job, J, chunksize=1):
            z = sum(v < 2e-3 for v in s); out.append({"family": f, "irrep": i, "dimension": len(irr[i][0]["a"]), "sign of -1": irr[i][1], "rank": d, "cut": cut, "s": s, "zero modes": z})
            print("family %-3s x level-4 no. %2d (dim %d, -1 -> %+d) rank %2d | %s%s" % (f, i, len(irr[i][0]["a"]), irr[i][1], d, " ".join("%.1e" % v for v in s), "   <-- %d" % z if z else ""), flush=True)
    json.dump(out, open(os.path.join(HERE, "level4.json"), "w"), indent=1); print("done; bundles", len(out), "with waves", [(o["family"], o["irrep"], o["zero modes"]) for o in out if o["zero modes"]])
