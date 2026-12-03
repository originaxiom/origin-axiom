"""Listening 35 (main, 2026-12-03; data-free): H9's voice one rank up. R o L, M(A, B) = (A^2 B, A B), on F_2's SU(n)
characters at the Heisenberg points (commutator a primitive n-th root of unity times I), with Listening 34's
instrument written for any n (imported from ../listening-34/listen34.py where it is generic).

Parts (written to listen35_run.json):
  P1  the linear map of M at every Heisenberg point of SU(n), n = 2 to 5, on the (n^2 - 1)-dimensional tangent of the
      character variety: its eigenvalues and order (C3 at n = 2, C2 at n = 3);
  C2  at n = 3, near 0- at eps = 0.2: the mean exponent (Listening 34 gave 0.055);
  K   at n = 4, pairs moved eps from: the chiral pair (commutator i I and -i I); a point of the -1 leaf (a quaternion
      pair doubled); and commuting pairs. eps = 0.03, 0.1, 0.2, 0.4; 150 pairs each;
  H   at n = 4, Haar-random pairs, with their c = tr[A, B] and exponent.
    python3 -B listen35.py [haar points]"""
import json, pathlib, sys, time
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "listening-34"))
import listen34 as L  # noqa: E402

SEED = 20261205
L.rng = np.random.default_rng(SEED)
dag = L.dag


def heisenberg(n, k=1):
    """clock and shift in SU(n), with [A, B] = z^k I up to the sign convention, z = e(1/n); scaled to det 1"""
    z = np.exp(2j * np.pi / n)
    C = np.diag([z ** (k * j) for j in range(n)])
    S = np.roll(np.eye(n), 1, axis=0).astype(complex)
    C = C / np.linalg.det(C) ** (1 / n)
    S = S / np.linalg.det(S) ** (1 / n)
    return C, S


def sun_basis(n):
    E = []
    for i in range(n):
        for j in range(i + 1, n):
            M = np.zeros((n, n), complex); M[i, j] = 1; M[j, i] = -1; E.append(M / np.sqrt(2))
            M = np.zeros((n, n), complex); M[i, j] = 1j; M[j, i] = 1j; E.append(M / np.sqrt(2))
    for m in range(1, n):
        d = np.zeros(n); d[:m] = 1; d[m] = -m
        E.append(np.diag(1j * d) / np.sqrt(m * (m + 1)))
    return E


def derivative_at(A, B):
    n = A.shape[0]
    P, Q = A @ A @ B, A @ B
    I = np.eye(n)
    Lm = np.vstack([np.kron(I, P.T) - np.kron(A, I), np.kron(I, Q.T) - np.kron(B, I)])
    _, sv, vh = np.linalg.svd(Lm)
    g = vh[-1].conj().reshape(n, n)
    g = g / np.linalg.det(g) ** (1 / n)
    gi = np.linalg.inv(g)
    resid = max(np.abs(g @ P @ gi - A).max(), np.abs(g @ Q @ gi - B).max())
    E = sun_basis(n)
    m = len(E)

    def vec(X, Y):
        return np.array([np.real(np.trace(dag(e) @ X)) for e in E] + [np.real(np.trace(dag(e) @ Y)) for e in E])

    def push(X, Y):
        AB = A @ B
        BXB = dag(B) @ X @ B
        X1, Y1 = dag(AB) @ X @ AB + BXB + Y, BXB + Y
        return g @ X1 @ gi, g @ Y1 @ gi

    T = np.zeros((2 * m, 2 * m))
    Z = np.zeros((n, n), complex)
    for k in range(2 * m):
        T[:, k] = vec(*push(E[k] if k < m else Z, E[k - m] if k >= m else Z))
    V = np.stack([vec(dag(A) @ e @ A - e, dag(B) @ e @ B - e) for e in E], axis=1)
    q, _ = np.linalg.qr(V)
    Hb = np.linalg.svd(np.eye(2 * m) - q @ q.T)[0][:, :m]
    Tq = Hb.T @ T @ Hb
    ev = np.linalg.eigvals(Tq)
    order = None
    for r in range(1, 61):
        if np.allclose(np.linalg.matrix_power(Tq, r), np.eye(m), atol=1e-8):
            order = r
            break
    return ev, order, float(resid), float(sv[-2])


def ev_summary(ev):
    """eigenvalues as angles in units of 2 pi, with multiplicities, and their largest distance from the unit circle"""
    ang = np.round((np.angle(ev) / (2 * np.pi)) % 1, 6) % 1
    vals, cnt = np.unique(ang, return_counts=True)
    return {"angles_over_2pi": [[float(v), int(c)] for v, c in zip(vals, cnt)],
            "max_off_circle": float(np.max(np.abs(np.abs(ev) - 1)))}


def main():
    out = {"note": "Listening 35: R o L at the Heisenberg points of SU(n); data-free", "seed": SEED,
           "iterations": L.ITER, "threshold": L.THR}
    t0 = time.time()
    p1 = []
    for n in (2, 3, 4, 5):
        for k in range(1, n):
            if np.gcd(k, n) != 1:
                continue
            A, B = heisenberg(n, k)
            kk = np.trace(A @ B @ dag(A) @ dag(B)) / n
            ev, order, resid, gap = derivative_at(A, B)
            row = {"n": n, "k": k, "commutator_scalar_angle_over_2pi": round(float(np.angle(kk) / (2 * np.pi)) % 1, 9),
                   "order": order, "conjugator_residual": resid, "conjugator_second_singular_value": gap}
            row.update(ev_summary(ev))
            p1.append(row)
            print("P1", row, flush=True)
    out["P1"] = p1
    # C2: n = 3, near 0- ([A,B] = w I) at eps = 0.2
    A3, B3 = heisenberg(3, 1)
    A1, B1 = L.perturb(np.broadcast_to(A3, (150, 3, 3)).copy(), np.broadcast_to(B3, (150, 3, 3)).copy(), 0.2, 150)
    e, c, drift = L.expo(A1, B1)
    out["C2"] = {"n": 3, "eps": 0.2, "points": 150, "mean_exponent": float(e.mean()),
                 "share_positive": float(np.mean(e > L.THR)), "max_c_drift": float(drift.max())}
    print("C2", out["C2"], flush=True)
    # K at n = 4
    n = 4
    q = np.array([[1j, 0], [0, -1j]]); j = np.array([[0, 1], [-1, 0]], complex)
    Z2 = np.zeros((2, 2), complex)
    Aq, Bq = np.block([[q, Z2], [Z2, q]]), np.block([[j, Z2], [Z2, j]])
    Ac, Bc = heisenberg(4, 1)
    bases = {"chiral, commutator i I": (Ac, Bc), "chiral, commutator -i I": (np.conj(Ac), np.conj(Bc)),
             "the -1 leaf (a quaternion pair doubled)": (Aq, Bq)}
    rowsK = []
    for name in list(bases) + ["commuting"]:
        for eps in (0.03, 0.1, 0.2, 0.4):
            N = 150
            if name == "commuting":
                th = L.rng.uniform(0, 2 * np.pi, size=(N, 2, 3))
                D = lambda t: np.stack([np.diag(np.exp(1j * np.array([a, b, c, -(a + b + c)]))) for a, b, c in t])
                A0, B0 = D(th[:, 0]), D(th[:, 1])
                ctr = 4
            else:
                A0, B0 = (np.broadcast_to(M, (N, 4, 4)).copy() for M in bases[name])
                ctr = np.trace(bases[name][0] @ bases[name][1] @ dag(bases[name][0]) @ dag(bases[name][1]))
            A1, B1 = L.perturb(A0, B0, eps, N)
            e, c, drift = L.expo(A1, B1)
            d = np.abs(c - ctr)
            rowsK.append({"base": name, "eps": eps, "points": N, "commutator_trace_at_base": [float(np.real(ctr)),
                          float(np.imag(ctr))], "median_distance": float(np.median(d)),
                          "share_positive": float(np.mean(e > L.THR)), "mean_exponent": float(e.mean()),
                          "median_exponent": float(np.median(e)), "max_exponent": float(e.max()),
                          "max_c_drift": float(drift.max())})
            print("K", rowsK[-1], flush=True)
    out["K"] = rowsK
    NH = int(sys.argv[1]) if len(sys.argv) > 1 else 12000
    A, B = L.haar(NH, 4), L.haar(NH, 4)
    e, c, drift = L.expo(A, B)
    out["H"] = {"n": 4, "points": NH, "c": [[round(float(v.real), 6), round(float(v.imag), 6)] for v in c],
                "exponent": [round(float(v), 6) for v in e]}
    out["C1"] = {"max_c_drift_haar": float(drift.max()), "max_c_drift_K": max(r["max_c_drift"] for r in rowsK)}
    print("H done", NH, out["C1"], round(time.time() - t0), "s", flush=True)
    out["seconds"] = round(time.time() - t0)
    json.dump(out, open(HERE / "listen35_run.json", "w"), indent=1)
    print("written", out["seconds"], "s")


if __name__ == "__main__":
    main()
