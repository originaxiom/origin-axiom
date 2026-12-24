"""Does every member lift the way the index theorem needs? For psi = L^m1 P L^m2 P ... (an odd number of swaps) the space's geometry is
a triple of traces (x, y, z), x^2 + y^2 + z^2 = xyz, with the triple of rho o psi equal to the complex conjugate one: here with the sign +1
throughout, solved in double precision, the solution being the geometric one when all its ideal tetrahedra (one to each L or R)
are positive. Then T(z) = conj z + p at the cusp, and P conj(P) has trace +2. Volumes against SnapPy where it is there. No data."""
import itertools, sys
import numpy as np
def compositions(n, k):
    for c in itertools.combinations(range(1, n), k - 1): yield tuple(int(v) for v in np.diff((0,) + c + (n,)))
def step(g, t):
    x, y, z = t
    return {"L": (x, z, x * z - y), "R": (z, y, z * y - x), "P": (y, x, z)}[g]
def run(word, t):                                       # traces of rho o psi, psi = g1 g2 ... : rho o g1 first, and the flips' shapes
    w, side = [], 1
    for g in word:
        x, y, z = t
        if g == "L": q = -(x / z) ** 2; w.append(q if side > 0 else np.conj(q))   # the flip of y in the triangle (x, y, z), sides x and z
        if g == "P": side = -side                       # a swap turns the orientation: the shape after it is read in the mirror
        t = step(g, t)
    return np.array(t), np.array(w)
def D(w):                                               # Bloch-Wigner
    from mpmath import polylog
    return float(complex(polylog(2, complex(w))).imag) + float(np.angle(1 - w) * np.log(abs(w)))
def solve(word, seed=0, starts=400):
    """batch Gauss-Newton from many starts; the solution whose tetrahedra are all positive (there is one, up to the mirror)"""
    rng = np.random.default_rng(seed)
    def f(v):
        t = v[:, :3] + 1j * v[:, 3:]; x = tuple(t.T)
        for g in word: x = step(g, x)
        r = np.concatenate([np.stack(x, 1) - t.conj(), ((t ** 2).sum(1) - t.prod(1))[:, None]], 1); return np.concatenate([r.real, r.imag], 1)
    for _ in range(6):
        v = np.concatenate([rng.uniform(0.3, 3.5, (starts, 3)), rng.uniform(-2.5, 2.5, (starts, 3))], 1)
        with np.errstate(all="ignore"):
            for it in range(45):
                r = f(v); J = np.stack([(f(v + 1e-7 * e) - f(v - 1e-7 * e)) / 2e-7 for e in np.eye(6)], 2)
                ok = np.isfinite(r).all(1) & np.isfinite(J).all((1, 2)) & (abs(v).max(1) < 1e3); v, r, J = v[ok], r[ok], J[ok]
                if not len(v): break
                d = -(np.linalg.pinv(J) @ r[..., None])[..., 0]; n = np.linalg.norm(d, axis=1, keepdims=True); v = v + d * np.minimum(1, 1.0 / np.maximum(n, 1e-12))
            good = v[(abs(f(v)).max(1) < 1e-10) & (abs(v[:, :3] + 1j * v[:, 3:]).min(1) > 1e-3)] if len(v) else v
        for u in good:
            t = u[:3] + 1j * u[3:]; _, w = run(word, tuple(t)); sg = np.sign(w.imag)
            if (sg == sg[0]).all() and min(abs(w.imag)) > 1e-6: return t, w
    return None, None
def matrices(t):                                        # Jorgensen's normal form: [A, B] = [[-1, -2], [0, -1]]
    x, y, z = t
    return np.array([[x * z - y, x / z], [x * z, y]]) / z, np.array([[y * z - x, -y / z], [-y * z, x]]) / z
def word_images(word, A, B):
    a, b = A, B
    for g in word: a, b = {"L": (a, b @ a), "R": (a @ b, b), "P": (b, a)}[g]
    return a, b
def one(m):
    word = "".join("L" * x + "P" for x in m); t, w = solve(word)
    if t is None: t, w = solve(word, 1, 2500)                      # a second try with more starts
    if t is None: return m, False, "no solution found"
    A, B = matrices(t); a, b = word_images(word, A, B); K = A @ B @ np.linalg.inv(A) @ np.linalg.inv(B); I = np.eye(2)
    M = np.vstack([np.kron(A.conj().T, I) - np.kron(I, a), np.kron(B.conj().T, I) - np.kron(I, b)]); _, s, vh = np.linalg.svd(M)
    Q = vh[-1].conj().reshape(2, 2, order="F"); Q = Q / np.sqrt(np.linalg.det(Q)); TT = Q @ Q.conj(); vol = abs(sum(D(x) for x in w)); off = float("nan"); nm = ""
    try:
        import snappy
        W = "".join(("L" if i % 2 == 0 else "R") * x for i, x in enumerate(m * 2)); N = snappy.Manifold("b++" + W); off = abs(float(N.volume()) / 2 - vol); nm = str((N.identify()[:1] or [W])[0]).split("(")[0]
    except ImportError: pass
    ok = s[-1] < 1e-6 and abs(np.trace(TT) - 2) < 1e-6 and np.abs(K - np.array([[-1, -2], [0, -1]])).max() < 1e-6 and not off > 1e-6
    return m, ok, "volume %.6f; lift off by %.0e; trace of T T %+.4f; double cover %s, half its volume off by %.0e" % (vol, s[-1], np.trace(TT).real, nm, off)
if __name__ == "__main__":
    import multiprocessing as mp
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    ms = [m for n in range(1, top + 1) for m in sorted({min(c[i:] + c[:i] for i in range(k)) for k in range(1, n + 1, 2) for c in compositions(n, k)})]
    with mp.get_context("spawn").Pool(5) as pool: rows = pool.map(one, ms, chunksize=1)
    for m, ok, text in rows: print("%-26s %s  %s" % (m, "ok  " if ok else "FAIL", text))
    print("all %d members up to size %d: %d ok" % (len(rows), top, sum(r[1] for r in rows)))
