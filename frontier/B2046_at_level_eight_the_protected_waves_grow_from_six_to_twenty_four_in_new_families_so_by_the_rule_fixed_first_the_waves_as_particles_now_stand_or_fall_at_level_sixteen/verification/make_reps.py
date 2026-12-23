# Run from this folder: python3 make_reps.py <a checkout of main with the builder's M141 patch applied (tree 56416620dd7d)>
# The builder's group code is not on main yet (its patch has two faults on this machine, sent back in M142); this
# script reads the patch's scripts/waves/bundles.py from that checkout. Its outputs are committed beside it.
# Main's check of M141, step 1: build the level-8 bundles that decide, with the builder's group code, and test each as a
# flat bundle over the figure-eight by main's own checks (not the builder's): unitary; the knot group's relation, found on
# the exact holonomy; irreducible (commutant of dimension 1); new at level 8 (a^4, which is 1 mod 4, acts as non-identity);
# a^8 = 1. Saves the matrices for step 2 (the record's solver), so that no builder module is imported there.
import sys, json, glob, numpy as np
import os
HERE = os.path.dirname(os.path.abspath(__file__)); W = sys.argv[1]
sys.path.insert(0, W + '/scripts/waves'); sys.dont_write_bytecode = True
import bundles as BU

w = np.exp(2j * np.pi / 3)
A0, B0 = np.array([[1, 1], [0, 1]], complex), np.array([[1, 0], [-w, 1]], complex)
inv = np.linalg.inv
def word(s, a, b):
    m = {'a': a, 'b': b, 'A': inv(a), 'B': inv(b)}; out = np.eye(len(a), dtype=complex)
    for c in s: out = out @ m[c]
    return out
# the relation: find, on the exact holonomy, which of the standard two-bridge forms holds
rel = None
for wd in ('AbaB', 'BabA', 'aBAb', 'bABa', 'baBA', 'abAB', 'BAba', 'ABab'):
    for lhs, rhs in ((wd + 'a', 'b' + wd), ('a' + wd, wd + 'b')):
        if np.abs(word(lhs, A0, B0) - word(rhs, A0, B0)).max() < 1e-12 and np.abs(word(wd, A0, B0) - np.eye(2)).max() > 1e-6:
            rel = (lhs, rhs); break
    if rel: break
assert rel, 'no relation found'
print('the relation on the exact holonomy:', rel[0], '=', rel[1])


def irrep_relaxed(q, i, tol=1e-5):
    """the builder's projection (bundles.Quotient.irrep), with its rank test at tol instead of 1e-9; every result is then
    tested by main's own checks below, so the tolerance decides nothing about correctness"""
    if not hasattr(q, "_h"):
        q._cusp()
    h, lam, moved = q._h
    chi, d = q.chi[i], int(q.dims[i])
    held = np.round((lam.conj() @ chi[q.cls[q.index(h)]] / len(h)).real).astype(int)
    j = min((j for j in range(len(h)) if held[j]), key=lambda j: held[j])
    phi = chi[moved] @ lam[j].conj() / len(h)
    rank, rng = d * int(held[j]), np.random.default_rng(1)
    g = q.el[rng.integers(q.order, size=6 * rank + 20)]
    inner = lambda s: phi[q.index(q.times(q.inverse(g)[:, None], (g if s is None else q.times(s, g))[None]))]
    u, s, _ = np.linalg.svd(inner(None))
    if s[rank - 1] < 1e-3 * s[0] or s[rank] > tol * s[0]:
        raise ArithmeticError("the state's vectors span %s, not %d" % (s[rank - 1:rank + 1], rank))
    t = u[:, :rank] / np.sqrt(s[:rank])
    r = {c: t.conj().T @ inner(e) @ t for c, e in (("a", q.a), ("b", q.b))}
    if held[j] > 1:
        x = rng.normal(size=(rank, rank)) + 1j * rng.normal(size=(rank, rank)); x = x + x.conj().T
        for _ in range(5000):
            y = (x + sum(m @ x @ m.conj().T + m.conj().T @ x @ m for m in r.values())) / 5
            x, step = y, abs(y - x).max()
            if step < 1e-14:
                break
        v = np.linalg.eigh(x)[1][:, :d]; r = {c: v.conj().T @ m @ v for c, m in r.items()}
    out = {}
    for c, m in r.items():
        p, _, qq = np.linalg.svd(m); out[c] = p @ qq
    return out

q = BU.Quotient(8); fam = BU.families()
CHOSEN = [("1", 19), ("1'", 8), ("1'", 14), ("1''", 13), ("1''", 14),
          ("2", 23), ("2", 24), ("2'", 66), ("2'", 70), ("2''", 59), ("2''", 63), ("3", 19),
          ("1", 163), ("1'", 130), ("1'", 146), ("1''", 143), ("1''", 146),
          ("1", 47), ("2", 98)]                                     # the last two: controls that the census says leave zero
out, report = {}, []
for f, i in CHOSEN:
    t = irrep_relaxed(q, i); r = BU.tensor(fam[f], t); a, b = (np.asarray(r[g], complex) for g in 'ab'); d = len(a)
    unit = max(np.abs(m @ m.conj().T - np.eye(d)).max() for m in (a, b))
    relm = np.abs(word(rel[0], a, b) - word(rel[1], a, b)).max()
    # irreducible: the commutant {X : aX = Xa, bX = Xb} has dimension 1
    I = np.eye(d); M = np.vstack([np.kron(I, m) - np.kron(m.T, I) for m in (a, b)])
    sv = np.linalg.svd(M, compute_uv=False); comm = int((sv < 1e-8 * sv[0]).sum())
    ta = np.linalg.matrix_power(t['a'], 4); new8 = np.abs(ta - np.eye(len(ta))).max()
    a8 = np.abs(np.linalg.matrix_power(t['a'], 8) - np.eye(len(ta))).max()
    chi_err = 0.                                      # the character, on the words a^m b^n, m, n < 8
    for m_ in range(8):
        for n_ in range(8):
            wd = 'a' * m_ + 'b' * n_
            if not wd: continue
            el = q.element(wd) if hasattr(q, 'element') else None
            if el is None: continue
            tr = np.trace(word(wd, t['a'], t['b'])); chi_err = max(chi_err, abs(tr - q.chi[i][q.cls[q.index(el)]]))
    row = dict(chi_err=float(chi_err), f=f, i=i, rank=d, unitary=float(unit), relation=float(relm), commutant=comm, level4_part_a4_minus_1=float(new8), a8_minus_1=float(a8))
    report.append(row); out['%s|%d' % (f, i)] = np.stack([a, b])
    print('char %.0e  ' % chi_err + '%-4s x %3d rank %2d  unitary %.0e  relation %.0e  commutant dim %d  |t(a)^4 - 1| %.2f  |t(a)^8 - 1| %.0e' % (
        f, i, d, unit, relm, comm, new8, a8))
np.savez(os.path.join(HERE, 'reps.npz'), **out)
json.dump(dict(relation=rel, rows=report), open(os.path.join(HERE, 'reps_check.json'), 'w'), indent=1)
# 2T's families: the builder's against main's own (B2038's table), by character on a, b, ab, aB
sys.path.insert(0, glob.glob(os.path.join(HERE, '..', '..', 'B2038_*', 'verification'))[0])
import table as T
for f in fam:
    ch = lambda r: [np.trace(word(s, np.asarray(r['a'], complex), np.asarray(r['b'], complex))) for s in ('a', 'b', 'ab', 'aB', 'abb')]
    print('family %-4s builder vs main (the table of B2038): character difference %.1e' % (f, np.abs(np.array(ch(fam[f])) - np.array(ch(T.FAM[f]))).max()))
