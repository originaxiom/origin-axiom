"""Listening 34 (main, 2026-12-03; data-free): what R o L does on the SU(3) leaves of F_2's characters, where the
rank-1 achiral point splits into the chiral pair 0+- (H9, H10). The instrument is Listening 33's: the finite-time
Lyapunov exponent of M = R o L, M(A, B) = (A^2 B, A B), over 3000 iterations, threshold 0.02.

Here a point is a pair (A, B) in SU(3)^2. The tangent vector (X, Y) in su(3)^2 is pushed in the left trivialisation:
X' = Ad((AB)^-1) X + Ad(B^-1) X + Y, Y' = Ad(B^-1) X + Y. The pair is pulled back onto SU(3) at every step (one Newton
step of the polar factor, then det 1), and the tangent back onto su(3). The leaf is c = tr[A, B], a point of the
deltoid. Its cusps are 3 (commuting pairs) and 3 w^-+1 (the chiral pair 0+-, each leaf one point).

Parts (each written to listen34_run.json):
  C1  c is conserved along every orbit;
  C2  the same code at rank 1 against Listening 33's trace-coordinate code, on shared starting points;
  P1  the derivative of M at 0+ on the 8-dimensional tangent of the character variety: its eigenvalues;
  H   the landscape: Haar-random pairs, binned by c;
  K   near each cusp: pairs perturbed from the cusp by eps, at six radii.
    python3 -B listen34.py"""
import json, pathlib, sys, time
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
SEED = 20261203
ITER = 3000
THR = 0.02
rng = np.random.default_rng(SEED)
W = np.exp(2j * np.pi / 3)


def dag(M):
    return np.conj(np.swapaxes(M, -1, -2))


def to_group(U):
    """one Newton step of the polar factor, then det 1 (the pair stays within rounding of SU(n))"""
    U = 0.5 * (U + dag(np.linalg.inv(U)))
    n = U.shape[-1]
    d = np.linalg.det(U)
    return U / (d ** (1.0 / n))[..., None, None]


def to_algebra(X):
    X = 0.5 * (X - dag(X))
    n = X.shape[-1]
    tr = np.trace(X, axis1=-2, axis2=-1) / n
    return X - tr[..., None, None] * np.eye(n)


def haar(N, n):
    Z = (rng.normal(size=(N, n, n)) + 1j * rng.normal(size=(N, n, n))) / np.sqrt(2)
    Q, R = np.linalg.qr(Z)
    d = np.diagonal(R, axis1=1, axis2=2)
    Q = Q * (d / np.abs(d))[:, None, :]
    return Q / (np.linalg.det(Q) ** (1.0 / n))[:, None, None]


def comm_trace(A, B):
    return np.trace(A @ B @ dag(A) @ dag(B), axis1=-2, axis2=-1)


def expo(A, B, iters=ITER):
    """finite-time exponent of M at each pair; also the largest drift of c along the orbit"""
    N, n = A.shape[0], A.shape[-1]
    X = to_algebra(rng.normal(size=(N, n, n)) + 1j * rng.normal(size=(N, n, n)))
    Y = to_algebra(rng.normal(size=(N, n, n)) + 1j * rng.normal(size=(N, n, n)))
    nrm = np.sqrt(np.sum(np.abs(X) ** 2, axis=(1, 2)) + np.sum(np.abs(Y) ** 2, axis=(1, 2)))
    X /= nrm[:, None, None]; Y /= nrm[:, None, None]
    c0 = comm_trace(A, B)
    drift = np.zeros(N)
    s = np.zeros(N)
    for t in range(iters):
        AB = A @ B
        BXB = dag(B) @ X @ B
        X, Y = dag(AB) @ X @ AB + BXB + Y, BXB + Y
        A, B = to_group(A @ AB), to_group(AB)
        X, Y = to_algebra(X), to_algebra(Y)
        nrm = np.sqrt(np.sum(np.abs(X) ** 2, axis=(1, 2)) + np.sum(np.abs(Y) ** 2, axis=(1, 2)))
        s += np.log(nrm)
        X /= nrm[:, None, None]; Y /= nrm[:, None, None]
        if t % 100 == 99 or t == iters - 1:
            drift = np.maximum(drift, np.abs(comm_trace(A, B) - c0))
    return s / iters, c0, drift


def l33_trace_expo(x, y, z, iters=ITER):
    """Listening 33's code, verbatim in its update, for the rank-1 control"""
    v = rng.normal(size=(3, len(x))); v /= np.linalg.norm(v, axis=0)
    s = np.zeros(len(x))
    for _ in range(iters):
        v = np.stack([v[0], v[2], z * v[0] - v[1] + x * v[2]])
        x, y, z = x, z, x * z - y
        v = np.stack([v[2], v[1], -v[0] + z * v[1] + y * v[2]])
        x, y, z = z, y, y * z - x
        nv = np.linalg.norm(v, axis=0); s += np.log(nv); v /= nv
    return s / iters


def l33_sample(kappa, n):
    x = rng.uniform(-2, 2, 20 * n); y = rng.uniform(-2, 2, 20 * n)
    b = -x * y; c = x * x + y * y - 2 - kappa; d = b * b - 4 * c
    ok = d >= 0
    x, y, b, d = x[ok], y[ok], b[ok], d[ok]
    sg = np.where(rng.random(len(x)) < 0.5, 1.0, -1.0)
    z = (-b + sg * np.sqrt(d)) / 2
    ok = np.abs(z) <= 2
    return x[ok][:n], y[ok][:n], z[ok][:n]


def su2_from_traces(x, y, z):
    """(A, B) in SU(2)^2 with tr A = x, tr B = y, tr AB = z"""
    al = np.arccos(np.clip(x / 2, -1, 1))
    a = y / 2
    b = (a * np.cos(al) - z / 2) / np.sin(al)
    q = np.sqrt(np.clip(1 - a * a - b * b, 0, None))
    N = len(x)
    A = np.zeros((N, 2, 2), complex); B = np.zeros((N, 2, 2), complex)
    A[:, 0, 0] = np.exp(1j * al); A[:, 1, 1] = np.exp(-1j * al)
    p = a + 1j * b
    B[:, 0, 0] = p; B[:, 0, 1] = q; B[:, 1, 0] = -q; B[:, 1, 1] = np.conj(p)
    return A, B


def chiral_pair():
    clock = np.diag([1, W, W * W])
    shift = np.roll(np.eye(3), 1, axis=0).astype(complex)
    A, B = clock, shift
    k = np.trace(A @ B @ dag(A) @ dag(B)) / 3
    return A, B, k


def su3_basis():
    E = []
    for i in range(3):
        for j in range(i + 1, 3):
            M = np.zeros((3, 3), complex); M[i, j] = 1; M[j, i] = -1; E.append(M / np.sqrt(2))
            M = np.zeros((3, 3), complex); M[i, j] = 1j; M[j, i] = 1j; E.append(M / np.sqrt(2))
    E.append(np.diag([1j, -1j, 0]) / np.sqrt(2))
    E.append(np.diag([1j, 1j, -2j]) / np.sqrt(6))
    return E


def derivative_at(A, B):
    """the derivative of M at a fixed character (A, B), on the 8-dimensional quotient by conjugation"""
    P, Q = A @ A @ B, A @ B
    # g with g P g^-1 = A and g Q g^-1 = B: the null vector of the linear system on vec(g)
    I = np.eye(3)
    L = np.vstack([np.kron(I, P.T) - np.kron(A, I), np.kron(I, Q.T) - np.kron(B, I)])
    _, sv, vh = np.linalg.svd(L)
    g = vh[-1].conj().reshape(3, 3)
    g = g / np.linalg.det(g) ** (1 / 3)
    gi = np.linalg.inv(g)
    resid = max(np.abs(g @ P @ gi - A).max(), np.abs(g @ Q @ gi - B).max())
    E = su3_basis()

    def vec(X, Y):
        return np.array([np.real(np.trace(dag(e) @ X)) for e in E] + [np.real(np.trace(dag(e) @ Y)) for e in E])

    def push(X, Y):
        AB = A @ B
        BXB = dag(B) @ X @ B
        X1, Y1 = dag(AB) @ X @ AB + BXB + Y, BXB + Y
        return g @ X1 @ gi, g @ Y1 @ gi

    T = np.zeros((16, 16))
    for k in range(16):
        X = E[k] if k < 8 else np.zeros((3, 3), complex)
        Y = E[k - 8] if k >= 8 else np.zeros((3, 3), complex)
        T[:, k] = vec(*push(X, Y))
    V = np.stack([vec(dag(A) @ e @ A - e, dag(B) @ e @ B - e) for e in E], axis=1)
    q, _ = np.linalg.qr(V)
    Hb = np.linalg.svd(np.eye(16) - q @ q.T)[0][:, :8]
    Tq = Hb.T @ T @ Hb
    ev = np.linalg.eigvals(Tq)
    order = None
    for m in range(1, 25):
        if np.allclose(np.linalg.matrix_power(Tq, m), np.eye(8), atol=1e-9):
            order = m
            break
    return ev, order, float(resid), float(sv[-2])


def perturb(A0, B0, eps, N):
    n = A0.shape[-1]

    def rnd():
        X = to_algebra(rng.normal(size=(N, n, n)) + 1j * rng.normal(size=(N, n, n)))
        X /= np.sqrt(np.sum(np.abs(X) ** 2, axis=(1, 2)))[:, None, None]
        w, V = np.linalg.eigh(-1j * X)
        return V @ (np.exp(1j * eps * w)[..., None] * dag(V))

    return to_group(A0 @ rnd()), to_group(B0 @ rnd())


def main():
    out = {"note": "Listening 34: R o L on F_2's SU(3) leaves; data-free", "seed": SEED, "iterations": ITER,
           "threshold": THR}
    t0 = time.time()
    # P1
    # clock and shift give [A, B] = w I, which is 0- in H9's convention; 0+ is its complex conjugate
    # (labels fixed after the expectations' commit and before the run; the computation is unchanged)
    out["P1"] = {}
    A, B, k = chiral_pair()
    for name, (a, b) in (("0- ([A,B] = w I)", (A, B)), ("0+ ([A,B] = w^-1 I)", (np.conj(A), np.conj(B)))):
        ev, order, resid, gap = derivative_at(a, b)
        kk = np.trace(a @ b @ dag(a) @ dag(b)) / 3
        out["P1"][name] = {"commutator_scalar": [kk.real, kk.imag], "eigenvalues": sorted([[round(e.real, 9),
                           round(e.imag, 9)] for e in ev]), "order": order, "conjugator_residual": resid,
                           "conjugator_second_singular_value": gap}
        print("P1", name, out["P1"][name], flush=True)
    # C2: rank 1 against Listening 33's code
    rows = []
    for kappa in (-1.5, 0.0, 1.5):
        x, y, z = l33_sample(kappa, 100)
        e_tr = l33_trace_expo(x.copy(), y.copy(), z.copy())
        A1, B1 = su2_from_traces(x, y, z)
        chk = max(np.abs(np.trace(A1, axis1=1, axis2=2) - x).max(), np.abs(np.trace(B1, axis1=1, axis2=2) - y).max(),
                  np.abs(np.trace(A1 @ B1, axis1=1, axis2=2) - z).max())
        e_mx, c0, drift = expo(A1, B1)
        rows.append({"kappa": kappa, "points": int(len(x)), "trace_rebuild_error": float(chk),
                     "same_call": float(np.mean((e_tr > THR) == (e_mx > THR))),
                     "mean_trace_code": float(e_tr.mean()), "mean_matrix_code": float(e_mx.mean()),
                     "kappa_from_matrices": float(np.real(c0).mean()), "max_c_drift": float(drift.max())})
        print("C2", rows[-1], flush=True)
    out["C2"] = rows
    # H: the landscape
    NH = int(sys.argv[1]) if len(sys.argv) > 1 else 24000
    A, B = haar(NH, 3), haar(NH, 3)
    e, c, drift = expo(A, B)
    out["H"] = {"points": NH, "c": [[round(float(v.real), 6), round(float(v.imag), 6)] for v in c],
                "exponent": [round(float(v), 6) for v in e]}
    out["C1"] = {"max_c_drift_haar": float(drift.max())}
    print("H done", NH, "max drift", float(drift.max()), round(time.time() - t0), "s", flush=True)
    # K: near each cusp
    A0c, B0c, _ = chiral_pair()
    cusps = {"0- (chiral, [A,B] = w I)": (A0c, B0c), "0+ (chiral, [A,B] = w^-1 I)": (np.conj(A0c), np.conj(B0c))}
    rowsK = []
    for name in list(cusps) + ["abelian"]:
        for eps in (0.01, 0.03, 0.1, 0.2, 0.4, 0.8):
            if name == "abelian":
                th = rng.uniform(0, 2 * np.pi, size=(200, 2, 2))
                D = lambda t: np.stack([np.diag([np.exp(1j * a), np.exp(1j * b), np.exp(-1j * (a + b))]) for a, b in t])
                A0, B0 = D(th[:, 0]), D(th[:, 1])
                A1, B1 = perturb(A0, B0, eps, 200)
                ctr = 3
            else:
                A0, B0 = cusps[name]
                A1, B1 = perturb(np.broadcast_to(A0, (200, 3, 3)).copy(), np.broadcast_to(B0, (200, 3, 3)).copy(), eps, 200)
                ctr = np.trace(A0 @ B0 @ dag(A0) @ dag(B0))
            e, c, drift = expo(A1, B1)
            d = np.abs(c - ctr)
            rowsK.append({"cusp": name, "eps": eps, "points": 200, "median_distance": float(np.median(d)),
                          "max_distance": float(d.max()), "share_positive": float(np.mean(e > THR)),
                          "mean_exponent": float(e.mean()), "median_exponent": float(np.median(e)),
                          "max_exponent": float(e.max()), "max_c_drift": float(drift.max())})
            print("K", rowsK[-1], flush=True)
    out["K"] = rowsK
    out["seconds"] = round(time.time() - t0)
    json.dump(out, open(HERE / "listen34_run.json", "w"), indent=1)
    print("written", out["seconds"], "s")


if __name__ == "__main__":
    main()
