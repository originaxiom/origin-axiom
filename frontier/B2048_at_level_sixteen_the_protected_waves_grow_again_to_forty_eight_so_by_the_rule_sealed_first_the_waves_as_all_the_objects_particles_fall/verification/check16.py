# B2048, step 1: the ten bundles of rank 10 that decide, tested by main's own checks on the builder's matrices (M142): each
# level-16 representation unitary, satisfying the knot's relation (found on the exact holonomy), irreducible, and new at
# level 16 (a^8, which is 1 mod 8, acts as non-identity); 2T's factor from main's own table (B2038). Writes bundles16.npz.
import os, sys, glob, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, glob.glob(os.path.normpath(os.path.join(HERE, '..', '..', 'B2038_*', 'verification')))[0]); sys.dont_write_bytecode = True
import table as T
Z = np.load(os.path.join(HERE, 'builder_m142', 'the_24_representations.npz'))
RANK10 = [("1", 300), ("1", 301), ("1'", 151), ("1'", 179), ("1'", 320), ("1'", 321), ("1''", 150), ("1''", 178), ("1''", 320), ("1''", 321)]
inv = np.linalg.inv
def word(s, a, b):
    m = {'a': a, 'b': b, 'A': inv(a), 'B': inv(b)}; out = np.eye(len(a), dtype=complex)
    for c in s: out = out @ m[c]
    return out
w = np.exp(2j * np.pi / 3); A0, B0 = np.array([[1, 1], [0, 1]], complex), np.array([[1, 0], [-w, 1]], complex)
assert np.abs(word('AbaBa', A0, B0) - word('bAbaB', A0, B0)).max() < 1e-12
a8 = np.linalg.matrix_power(A0, 8); assert np.allclose(a8, [[1, 8], [0, 1]])       # 1 mod 8, not 1 mod 16
out, rows = {}, []
for f, n in RANK10:
    ta, tb = (np.asarray(Z['%d_%s' % (n, g)], complex) for g in 'ab'); d = len(ta)
    unit = max(np.abs(x @ x.conj().T - np.eye(d)).max() for x in (ta, tb))
    rel = np.abs(word('AbaBa', ta, tb) - word('bAbaB', ta, tb)).max()
    I = np.eye(d); M = np.vstack([np.kron(I, x) - np.kron(x.T, I) for x in (ta, tb)]); sv = np.linalg.svd(M, compute_uv=False)
    comm = int((sv < 1e-8 * sv[0]).sum())
    new16 = np.abs(np.linalg.matrix_power(ta, 8) - I).max()
    a16 = np.abs(np.linalg.matrix_power(ta, 16) - I).max()
    F = T.FAM[f]; R = {g: np.kron(np.asarray(F[g], complex), x) for g, x in (('a', ta), ('b', tb))}
    relR = np.abs(word('AbaBa', R['a'], R['b']) - word('bAbaB', R['a'], R['b'])).max()
    out['%s|%d' % (f, n)] = np.stack([R['a'], R['b']])
    rows.append(dict(f=f, n=n, rank=len(R['a']), unitary=float(unit), relation=float(rel), relation_bundle=float(relR), commutant=comm, a8_minus_1=float(new16), a16_minus_1=float(a16)))
    print('%-4s x %3d rank %2d  unitary %.0e  relation %.0e (bundle %.0e)  commutant dim %d  |t(a)^8 - 1| %.2f  |t(a)^16 - 1| %.0e' % (
        f, n, len(R['a']), unit, rel, relR, comm, new16, a16))
np.savez(os.path.join(HERE, 'bundles16.npz'), **out)
json.dump(rows, open(os.path.join(HERE, 'check16.json'), 'w'), indent=1)
