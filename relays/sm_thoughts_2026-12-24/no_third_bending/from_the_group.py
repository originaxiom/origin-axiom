"""NO_THIRD_BENDING.md: the same number from the group itself: matrices for the two records, the turn as a motion of space, ways round with space-time for coefficients. Of the layers it uses only a first guess for three traces, made exact by Newton's steps.
python3 from_the_group.py [longest run]"""
import sys, itertools
import numpy as np
import layers as L, signs
from names import runs, primitive, kept
S0 = [np.eye(2, dtype=complex), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
def lor(M, bar=False): return np.array([[np.trace(S0[i] @ M @ (S0[j].conj() if bar else S0[j]) @ M.conj().T).real / 2 for j in range(4)] for i in range(4)])
def words(run):
    a, b = "a", "b"
    for m in run: a, b = (a, a + b) if m == "L" else (a + b, a)
    return a, b
def step_traces(run, t):
    x, y, z = t
    for m in run: x, y, z = (x, z, x * z - y) if m == "L" else (z, x, x * z - y)
    return np.array([x, y, z])
def traces(run):
    """first from the angles of the blocks, then Newton on: the turn gives the three traces back (or their conjugates, if the run is odd), up to signs"""
    w, X, Y, _ = L.blocks(run); n = len(run); e = lambda i: np.exp(-1j * w[i]); ang = {"a": X[-1], "b": Y[-1]} if run[-1] == "L" else {"a": Y[-1], "b": X[-1]}
    ma = 1.; mc = -ma * np.sin(Y[0]) / np.sin(X[0]) * e(0); mb = -ma * np.sin(ang["b"]) / np.sin(ang["a"]) * e(-1); s = ma + mb + mc; ma, mb, mc = ma / s, mb / s, mc / s
    t = np.sqrt(1 / np.array([mb * mc, ma * mc, ma * mb])); t = min((t * np.array(g) for g in itertools.product((1, -1), repeat=3)), key=lambda q: abs((q * q).sum() - q.prod())); odd = run.count("F") % 2; f = (lambda q: q.conj()) if odd else (lambda q: q)
    im = step_traces(run, t); g = min(itertools.product((1, -1), repeat=3), key=lambda g: np.abs(im - np.array(g) * f(t)).max()); g = np.array(g); r0 = np.abs(im - g * f(t)).max()
    def F(v): q = v[:3] + 1j * v[3:]; r = np.concatenate([step_traces(run, q) - g * f(q), [(q * q).sum() - q.prod()]]); return np.concatenate([r.real, r.imag])
    v = np.concatenate([t.real, t.imag])
    for _ in range(12): J = np.array([(F(v + h) - F(v - h)) / 2e-6 for h in np.eye(6) * 1e-6]).T; v = v - np.linalg.lstsq(J, F(v), rcond=None)[0]
    return v[:3] + 1j * v[3:], r0, np.abs(F(v)).max(), odd
def group(run):
    t, r0, r1, odd = traces(run); x, y, z = t; A = np.array([[x, -1], [1, 0]]); u = np.roots([1, -z, 1])[0]; Bm = np.array([[0, u], [-1 / u, y]]); assert abs(np.trace(A @ Bm) - z) < 1e-9 * abs(z)
    ev = lambda wd: np.linalg.multi_dot([{"a": A, "b": Bm}[c] for c in wd]) if len(wd) > 1 else {"a": A, "b": Bm}[wd]; wa, wb = words(run); f = (lambda M: M.conj()) if odd else (lambda M: M); best = None
    for sa in (1, -1):
        for sb in (1, -1):
            K = np.vstack([np.kron(ev(wd), np.eye(2)) - s * np.kron(np.eye(2), f(G).T) for wd, G, s in ((wa, A, sa), (wb, Bm, sb))]); q, vh = np.linalg.svd(K)[1:]
            if best is None or q[-1] < best[0]: best = (q[-1] / q[0], vh[-1].conj().reshape(2, 2))
    M = best[1]; M = M / np.sqrt(np.linalg.det(M)); return lor(A), lor(Bm), lor(M, bool(odd)), wa, wb, (r0, r1, best[0]), odd
def half_turn(A, B, g):
    """the half turn: it turns both records into their opposites; a motion of space H with H A = A^-1 H and H B = B^-1 H, and what it makes of the ways"""
    K = np.vstack([np.kron(np.eye(4), A.T) - np.kron(np.linalg.inv(A), np.eye(4)), np.kron(np.eye(4), B.T) - np.kron(np.linalg.inv(B), np.eye(4))]); H = np.linalg.svd(K)[2][-1].reshape(4, 4); H = H / np.abs(np.linalg.det(H)) ** .25; H = H * np.sign(H[0, 0]); Hi = np.linalg.inv(H); Z = np.zeros((4, 4)); return np.block([[-Hi @ np.linalg.inv(g["a"]), Z], [Z, -Hi @ np.linalg.inv(g["b"])]])
def turn_on_inner(run, sign=(0, 0)):
    """the turn on the two inner ways: 2 by 2, as the quotient of the ways that the loop does not hear by those that are no ways"""
    A, Bm, M, wa, wb, err, odd = group(run); g = {"a": (-1) ** sign[0] * A, "b": (-1) ** sign[1] * Bm}; Z = {"a": np.eye(4, 8), "b": np.eye(4, 8, 4)}
    def way(wd):
        out = np.zeros((4, 8)); P = np.eye(4)
        for c in wd: out = out + P @ Z[c]; P = P @ g[c]
        return out, P
    (za, _), (zb, _) = way(wa), way(wb); Mi = np.linalg.inv(M); T = np.vstack([Mi @ za, Mi @ zb]); (z1, P1), (z2, P2) = way("ab"), way("ba"); com = z1 - (P1 @ np.linalg.inv(P2)) @ z2; P = P1 @ np.linalg.inv(P2)
    u, s, vh = np.linalg.svd(np.eye(4) - P); left = u[:, 2:].T @ com; par = np.linalg.svd(left)[2][2:].T; cob = np.vstack([np.eye(4) - g["a"], np.eye(4) - g["b"]]); q = np.linalg.qr(cob)[0]; inn = par - q @ (q.T @ par); uu, ss, _ = np.linalg.svd(inn, full_matrices=False); N = uu[:, :2]; H = half_turn(A, Bm, g); return N.T @ T @ N, dict(err=err, half=np.abs(N.T @ H @ N + np.eye(2)).max(), loop=s[2] / s[1], keeps=np.abs(left @ T @ N).max() / np.abs(T @ N).max(), two=ss[2] / ss[1]), odd
if __name__ == "__main__":
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 6; off = [0, 0, 0]; rows = []; least = {}
    for n in range(1, top + 1):
        for r in runs(n):
            if not primitive(r): continue
            w, x, y, _ = L.blocks(r); tf = np.trace(L.tau(r, w)); D, e, odd = turn_on_inner(r); td = np.trace(D); off = [max(off[0], abs(abs(td) - tf) / tf), max(off[1], abs(abs(np.linalg.det(D)) - 1)), max(off[2], e["err"][1])]; sg = {}
            for c in kept(r): Ds, es, _ = turn_on_inner(r, c); sg["%d%d" % c] = (np.trace(Ds), np.linalg.det(Ds), es["two"], abs(abs(np.trace(Ds)) - abs(np.trace(signs.round_with(r, w, x, y, c, 1)))) / max(1, abs(np.trace(Ds))))
            rows.append((n, r, odd, tf, td, np.linalg.det(D), e, sg))
            if len(rows) <= 14: print("%-7s %s | tau from the blocks %.6f | from the group %.6f, det %.6f (first guess of the traces off by %.0e, then %.0e; the loop's own %.0e; third way %.0e) | with a sign: %s" % (r, "odd " if odd else "even", tf, td, np.linalg.det(D), *e["err"][:2], e["loop"], e["two"], " ".join("%s: %.5f det %.4f" % (k, *v[:2]) for k, v in sg.items())))
    print("the half turn is -1 on the two inner ways, to %.0e; with a sign the trace from the blocks (signs.py) and from the group apart by at most %.0e" % (max(q[6]["half"] for q in rows), max(v[3] for q in rows for v in q[7].values()))); print("%d runs up to %d moves: the two values of tau apart by at most %.0e of it; the determinant 1 or -1 to %.0e; least tau %.4f for an odd run, least trace %.4f for an even one" % (len(rows), top, off[0], off[1], min(q[3] for q in rows if q[2]), min(q[3] for q in rows if not q[2])))
    for odd in (1, 0): z = [(abs(v[0]) if odd else abs(abs(v[0]) - 2), q[1], k, v[0], v[1]) for q in rows if q[2] == odd for k, v in q[7].items()]; z.sort(); print("with a sign, %s runs: %d cases; nearest to an inner way: %s" % ("odd" if odd else "even", len(z), "; ".join("%s %s trace %.4f det %.0f" % (a[1], a[2], a[3], a[4]) for a in z[:6])))
