"""The seven bundles of levels 2 to 8 that B2046's reps.npz does not hold: the level-2 and level-4 ones and 3 x 163, built
the way B2046's make_reps.py built the others (the builder's group code, its projection at a relaxed rank test), then
tested by main's own checks (unitary, the knot's relation, irreducible). No data.

    python3 build_rest.py CHECKOUT_WITH_M141   (writes rest.npz)
"""
import sys, numpy as np
sys.path.insert(0, sys.argv[1] + '/scripts/waves'); sys.dont_write_bytecode = True
import bundles as BU
inv = np.linalg.inv
def word(s, a, b):
    m = {'a': a, 'b': b, 'A': inv(a), 'B': inv(b)}; out = np.eye(len(a), dtype=complex)
    for c in s: out = out @ m[c]
    return out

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
REST = [("2", 0), ("2'", 3), ("2''", 2), ("2", 25), ("2'", 69), ("2''", 62), ("3", 163)]
out = {}
for f, i in REST:
    t = irrep_relaxed(q, i); r = BU.tensor(fam[f], t); a, b = (np.asarray(r[g], complex) for g in 'ab'); d = len(a)
    unit = max(np.abs(m @ m.conj().T - np.eye(d)).max() for m in (a, b))
    relm = np.abs(word('AbaBa', a, b) - word('bAbaB', a, b)).max()
    I = np.eye(d); M = np.vstack([np.kron(I, m) - np.kron(m.T, I) for m in (a, b)])
    sv = np.linalg.svd(M, compute_uv=False); comm = int((sv < 1e-8 * sv[0]).sum())
    print("%-3s x %3d rank %2d  unitary %.0e  relation %.0e  commutant dim %d" % (f, i, d, unit, relm, comm), flush=True)
    assert unit < 1e-8 and relm < 1e-6 and comm == 1
    out["%s|%d" % (f, i)] = np.stack([a, b])
np.savez("rest.npz", **out); print("saved", sorted(out))
