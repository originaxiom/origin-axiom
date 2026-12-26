"""M135: what the letter with a direction gives, with phases in the place of the sign. Three colours carry p, the two others q, 3 p + 2 q = nothing. Waves and tables as in one_alone.py (relays/sm_thoughts_2026-12-24), with a phase where a sign stood; the law's four numbers drawn at random.
u-kinds: Q (p + q) with u* (2 p) and the doublet's q. d: Q with d* (- p) and - q. e: L (- q) with e* (2 q) and - q.      python3 tables_with_phases.py RUN p_a p_b q_a q_b
with one phase more beside the five letters' own, so that the colours of the letter that gives mass have none: Q and L none, u* w, d* and e* - w, the doublet - w.      python3 tables_with_phases.py RUN --more w_a w_b"""
import sys
import numpy as np
import one_alone as O
ETA = O.ETA
def solve(D, chi, N, lam, lmax, per_face=26, seed=6):
    """one_alone.solve with a phase: waves f with f(g y) = phase(g) f(y) + a number or a linear thing"""
    lmin = 1 if lam == 0 else 2; F = O.face_points(D, per_face, seed); rows = []; nf = len(D["elems"]); k = 1 if lam == 0 else 4; nb = (lmax + 1) ** 2 - lmin ** 2
    for i, ((L, e), P) in enumerate(zip(D["elems"], F)): ph = np.exp(2j * np.pi * ((chi[0] * e[0] + chi[1] * e[1]) % N) / N); Q = P @ (ETA @ L.T @ ETA).T; A = O.basis(P, lam, lmin, lmax, lam > 0) - ph * O.basis(Q, lam, lmin, lmax, lam > 0); Z = np.zeros((len(P), k * nf)); Z[:, k * i:k * i + k] = 1 if lam == 0 else P; rows.append(np.hstack([A, Z]))
    M = np.vstack(rows); q, _ = np.linalg.qr(M[:, nb:]); Mb = M[:, :nb] - q @ (q.conj().T @ M[:, :nb]); I = O.basis(O.inner_points(D, 3000, 8)[:1200], lam, lmin, lmax, lam > 0); Q, R = np.linalg.qr(np.vstack([Mb / np.sqrt(len(Mb)), I / np.sqrt(len(I))])); u, d, v = np.linalg.svd(Q[:len(Mb)], full_matrices=False); C = np.linalg.solve(R, v.conj().T); return C[:, ::-1], d[::-1], lmin
def field(D, C, X, lam, lmin, lmax): return O.field(D, C.real, X, lam, lmin, lmax) + 1j * O.field(D, C.imag, X, lam, lmin, lmax)
def study(run, p, q, more=None, lmax=13, n=9000):
    X, sg = O.FOUND[run]; X, off = O.polish(run, np.array(X), sg); D = O.cell(run, X, sg); N = O.trace(run); P = O.inner_points(D, n, 9); E = O.frames(P); rng = np.random.default_rng(3); c = rng.normal(size=4) + 1j * rng.normal(size=4); sig = np.array([x @ O.eps2 for x in O.s2]); one = np.ones((len(P), 1)); p, q = np.array(p), np.array(q); kinds = dict(Q=p + q, u=2 * p, d=-p, L=-q, e=2 * q, up=q); assert not ((3 * p + 2 * q) % N).any()
    if more is not None: w = np.array(more); kinds = dict(Q=0 * w, u=w, d=-w, L=0 * w, e=-w, up=-w)
    assert not any(((x) % N).any() for x in (kinds['Q'] + kinds['u'] + kinds['up'], kinds['Q'] + kinds['d'] - kinds['up'], kinds['L'] + kinds['e'] - kinds['up']));  done = {}
    flat = lambda T: np.einsum("pmiq,mta->ptaiq", T, sig); worst = 0.
    def step(x):
        C, d, _ = solve(D, x, N, 0, lmax); s = O.unit(np.einsum("pmj,pma->paj", field(D, C[:, :1], P, 0, 1, lmax), E)); return s, d
    def letter(x):
        nonlocal worst; x = tuple(int(z) % N for z in x)
        if x in done: return done[x]
        F, e, _ = solve(D, x, N, 3, lmax); b = O.unit(np.einsum("pmnj,pma,pnb->pabj", field(D, F[:, :2], P, 3, 2, lmax), E, E)); assert e[1] < 2.5e-3 < 4e-3 < e[2], (x, e[:3])
        if x == (0, 0): first = np.einsum("ita,pq->ptaiq", sig, one)
        else: s, d = step(x); assert d[0] < 2.5e-3 < 4e-3 < d[1], (x, d[:2]); first = np.einsum("pmq,mts,isu,ua->ptaiq", s, np.array(O.s2), np.array(O.s2), O.eps2)
        done[x] = O.unit(np.concatenate([first, flat(b)], -1)); return done[x]
    up, dn = step(tuple(kinds['up'] % N))[0][..., 0], step(tuple(-kinds['up'] % N))[0][..., 0]; sv = lambda M: np.linalg.svd(M, compute_uv=False); u = O.table(letter(kinds['Q']), letter(kinds['u']), up, c, True); d = O.table(letter(kinds['Q']), letter(kinds['d']), dn, c, False); e = O.table(letter(kinds['e']), letter(kinds['L']), dn, c, False); m = sv(d)[0]; f = lambda M: " ".join("%.3f" % (x / m) for x in sv(M))
    print((("%-9s one phase more, w = %s; Q and L %s of %d | u-kinds" if more is not None else "%-9s colours %s, the others %s of %d | u-kinds") + " %s | d-kinds %s | e-kinds %s") % (run, tuple(int(z) for z in (p if more is None else np.array(more)) % N), tuple(int(z) for z in (q if more is None else 0 * q) % N), N, f(u), f(d), f(e)), flush=True)
    print("          product of the three, d and e, over the cube of the largest d: %.4f, %.4f" % tuple(np.prod(sv(x) / m) for x in (d, e)), flush=True)
if __name__ == "__main__":
    if sys.argv[2] == "--more": study(sys.argv[1], (0, 0), (0, 0), more=(int(sys.argv[3]), int(sys.argv[4])))
    else: study(sys.argv[1], (int(sys.argv[2]), int(sys.argv[3])), (int(sys.argv[4]), int(sys.argv[5])))
