"""Listening 36 (main, 2026-12-03; data-free): Listening 35's reading at SU(6), where every kind of central commutator
meets, and the linear maps at n = 7 and 8. Instrument imported unchanged from listening-35 and listening-34.

Parts (written to listen36_run.json):
  P1  the linear map's order at every Heisenberg point of SU(n), n = 4 (C2), 6, 7, 8;
  C2  at n = 4, near the -1 leaf at eps = 0.03 (Listening 35 gave 0.949);
  K   at n = 6, pairs moved eps = 0.03, 0.1, 0.2, 0.4 from: the chiral pair (z^1, z^5); the z^2 and z^4 leaves (an SU(3)
      Heisenberg pair tensored with a commuting SU(2) pair, and its mirror); the z^3 leaf (a quaternion pair tensored
      with a commuting SU(3) pair); commuting pairs. 100 pairs each;
  P4  on the tensor families at z^2 and z^3 (100 points each): M as matrices against the cat map on the commuting
      factor after conjugating the Heisenberg factor back, a wrong-map control, and the top exponent.
    python3 -B listen36.py"""
import json, pathlib, sys, time
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "listening-35"))
import listen35 as L35  # noqa: E402

L = L35.L
SEED = 20261207
L.rng = np.random.default_rng(SEED)
dag = L.dag


def torus(N, m):
    """N random diagonal elements of SU(m)"""
    th = L.rng.uniform(0, 2 * np.pi, size=(N, m - 1))
    th = np.concatenate([th, -th.sum(axis=1, keepdims=True)], axis=1)
    return np.stack([np.diag(np.exp(1j * t)) for t in th])


def tensor_family(H, N, m):
    """(H0 (x) X, H1 (x) Y) with X, Y random commuting (diagonal) in SU(m)"""
    X, Y = torus(N, m), torus(N, m)
    A = np.stack([np.kron(H[0], x) for x in X]); B = np.stack([np.kron(H[1], y) for y in Y])
    return A, B, X, Y


def conjugator(P, Q, A, B):
    n = A.shape[0]
    I = np.eye(n)
    Lm = np.vstack([np.kron(I, P.T) - np.kron(A, I), np.kron(I, Q.T) - np.kron(B, I)])
    _, sv, vh = np.linalg.svd(Lm)
    g = vh[-1].conj().reshape(n, n)
    g = g / np.linalg.det(g) ** (1 / n)
    return g, float(sv[-2])


def main():
    out = {"note": "Listening 36: Listening 35's reading at SU(6); data-free", "seed": SEED, "iterations": L.ITER,
           "threshold": L.THR}
    t0 = time.time()
    p1 = []
    for n in (4, 6, 7, 8):
        for k in range(1, n):
            if np.gcd(k, n) != 1:
                continue
            A, B = L35.heisenberg(n, k)
            ev, order, resid, gap = L35.derivative_at(A, B)
            row = {"n": n, "k": k, "order": order, "conjugator_residual": resid, "conjugator_second_singular_value": gap}
            row.update(L35.ev_summary(ev))
            p1.append(row)
            print("P1", {x: row[x] for x in ("n", "k", "order", "conjugator_residual", "max_off_circle")}, flush=True)
    out["P1"] = p1
    # C2: n = 4, near the -1 leaf at eps = 0.03
    q = np.array([[1j, 0], [0, -1j]]); j = np.array([[0, 1], [-1, 0]], complex)
    Z2 = np.zeros((2, 2), complex)
    Aq, Bq = np.block([[q, Z2], [Z2, q]]), np.block([[j, Z2], [Z2, j]])
    A1, B1 = L.perturb(np.broadcast_to(Aq, (100, 4, 4)).copy(), np.broadcast_to(Bq, (100, 4, 4)).copy(), 0.03, 100)
    e, c, drift = L.expo(A1, B1)
    out["C2"] = {"n": 4, "eps": 0.03, "points": 100, "mean_exponent": float(e.mean()), "max_c_drift": float(drift.max())}
    print("C2", out["C2"], flush=True)
    # K at n = 6
    H3 = L35.heisenberg(3, 1)
    Hq = (q, j)
    Hc6 = L35.heisenberg(6, 1)
    z = np.exp(2j * np.pi / 6)
    rowsK = []
    bases = ["chiral z^1", "chiral z^5", "z^2 leaf (SU(3) Heisenberg (x) SU(2) commuting)",
             "z^4 leaf (its mirror)", "z^3 leaf (quaternion (x) SU(3) commuting)", "commuting"]
    for name in bases:
        for eps in (0.03, 0.1, 0.2, 0.4):
            N = 100
            if name == "chiral z^1":
                A0, B0 = (np.broadcast_to(M, (N, 6, 6)).copy() for M in Hc6)
            elif name == "chiral z^5":
                A0, B0 = (np.broadcast_to(np.conj(M), (N, 6, 6)).copy() for M in Hc6)
            elif name.startswith("z^2"):
                A0, B0, _, _ = tensor_family(H3, N, 2)
            elif name.startswith("z^4"):
                A0, B0, _, _ = tensor_family((np.conj(H3[0]), np.conj(H3[1])), N, 2)
            elif name.startswith("z^3"):
                A0, B0, _, _ = tensor_family(Hq, N, 3)
            else:
                A0, B0 = torus(N, 6), torus(N, 6)
            c0 = L.comm_trace(A0, B0)
            A1, B1 = L.perturb(A0, B0, eps, N)
            e, c, drift = L.expo(A1, B1)
            d = np.abs(c - c0)
            rowsK.append({"base": name, "eps": eps, "points": N,
                          "base_commutator_trace": [float(np.real(c0[0])), float(np.imag(c0[0]))],
                          "median_distance": float(np.median(d)), "share_positive": float(np.mean(e > L.THR)),
                          "mean_exponent": float(e.mean()), "median_exponent": float(np.median(e)),
                          "max_exponent": float(e.max()), "max_c_drift": float(drift.max())})
            print("K", {x: rowsK[-1][x] for x in ("base", "eps", "median_distance", "share_positive", "mean_exponent")},
                  flush=True)
    out["K"] = rowsK
    # P4: the tensor families
    p4 = []
    for name, H, m in (("z^2", H3, 2), ("z^3", Hq, 3)):
        A, B, X, Y = tensor_family(H, 100, m)
        g, gap = conjugator(H[0] @ H[0] @ H[1], H[0] @ H[1], H[0], H[1])
        G = np.stack([np.kron(g, np.eye(m))] * 100); Gi = np.linalg.inv(G)
        A2, B2 = A @ A @ B, A @ B
        target_A = np.stack([np.kron(H[0], x) for x in X @ X @ Y]); target_B = np.stack([np.kron(H[1], y) for y in X @ Y])
        diff = max(np.abs(G @ A2 @ Gi - target_A).max(), np.abs(G @ B2 @ Gi - target_B).max())
        wrong = np.stack([np.kron(H[0], x) for x in X @ Y @ Y])
        control = float(np.abs(G @ A2 @ Gi - wrong).max())
        e, c, drift = L.expo(A, B)
        p4.append({"leaf": name, "points": 100, "commutator_trace": [float(np.real(c[0])), float(np.imag(c[0]))],
                   "conjugator_gap": gap, "max_matrix_difference": float(diff), "control_wrong_map_difference": control,
                   "mean_exponent": float(e.mean()), "min_exponent": float(e.min()), "max_exponent": float(e.max()),
                   "max_c_drift": float(drift.max())})
        print("P4", p4[-1], flush=True)
    out["P4"] = p4
    out["C1"] = {"max_c_drift": max([r["max_c_drift"] for r in rowsK] + [r["max_c_drift"] for r in p4])}
    out["seconds"] = round(time.time() - t0)
    json.dump(out, open(HERE / "listen36_run.json", "w"), indent=1)
    print("written", out["seconds"], "s")


if __name__ == "__main__":
    main()
