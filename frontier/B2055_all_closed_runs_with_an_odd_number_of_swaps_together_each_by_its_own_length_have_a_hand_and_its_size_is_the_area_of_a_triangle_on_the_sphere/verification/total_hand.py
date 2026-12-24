"""All closed runs with an odd number of swaps at once, each by its own length: main's own check of the web seat's area theorem (its A151, A152). No
code of the seat's; no data; no run picked.
A run (m1, ..., mk), k odd, is the product of the matrices [[m, 1], [1, 0]] = L^m P: determinant -1, trace T, length l = 2 arcsinh(T/2). In a doublet
where L has the eigenvalues exp(+-i A), -1 acts as -1 and P P = 1, the trace of an odd run is i times a real number; h(run) = i times the trace. By
the seat's identity
    Tr D exp(-t D^2) = sum over classes of trace l0/cosh(l/2) (1/2 pi) int k exp(-t k^2 + i k l) dk,
and a sum over classes of l0 f is the sum over all sequences of (l/k) f, so no necklaces are needed. The count of positive minus negative eigenvalues
is eta = pi^(-1/2) int_0^inf t^(-1/2) Tr D exp(-t D^2) dt: Gauss-Legendre to t = 2 and one decaying term beyond, its rate read off the sum itself.
The area: v1, v2, v3 with products 0, -1/2, -cos A; cos(Omega/2) = (1/2 - cos A)/sqrt(1 - cos A); eta = Omega/(2 pi) up to the swap's sign.
    python3 total_hand.py [TMAX] [PROCESSES]      TMAX: runs with trace up to it"""
import sys, multiprocessing as mp
from math import erfc
import numpy as np
ANGLES = (0.22, 0.25, 0.30, 0.35, 0.40, 0.45, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80)
def runs(tmax, A):
    """(length, weight h l / k) of every sequence (m1..mk), k odd, with trace <= tmax"""
    c, s = np.cos(A), np.sin(A); uL = np.array([[c + 1j * s, 0], [0, c - 1j * s]])
    g = np.arccos((0.5 - c * c) / (s * s))                                              # the angle of the axes of L and R, from tr(L R^-1) = 1
    n = np.array([np.sin(g / 2), 0, np.cos(g / 2)]); Pm = -(n[0] * np.array([[0, 1], [1, 0]]) + n[2] * np.diag([1.0, -1.0]))      # the swap, P P = 1
    pw = np.array([np.linalg.matrix_power(uL, m) @ Pm for m in range(1, tmax + 1)]); M = np.array([[1, 0, 0, 1]], dtype=np.int64); U = np.eye(2, dtype=complex)[None]; k = 0; ls, ws = [], []
    while len(M):
        k += 1; reps = np.minimum(tmax // np.maximum(M[:, 0], 1), tmax) if k > 1 else np.array([tmax]); idx = np.repeat(np.arange(len(M)), reps)
        m = np.arange(len(idx)) - np.repeat(np.cumsum(reps) - reps, reps) + 1; a, b, cc, d = M[idx].T; N = np.stack([m * a + b, a, m * cc + d, cc], 1)
        keep = N[:, 0] <= tmax; N, m, idx = N[keep], m[keep], idx[keep]; V = np.einsum('nij,njk->nik', U[idx], pw[m - 1])
        if k % 2:
            tr = N[:, 0] + N[:, 3]; ok = tr <= tmax; ell = 2 * np.arcsinh(tr[ok] / 2.0); h = 1j * np.trace(V[ok], axis1=1, axis2=2); assert abs(h.imag).max(initial=0) < 1e-7
            ls.append(ell); ws.append(h.real * ell / k)
        M, U = N, V
    return np.concatenate(ls), np.concatenate(ws)
def F(t, l, w):                                       # Tr D exp(-t D^2), with (1/2 pi) int k exp(-t k^2 + i k l) dk = i l exp(-l^2/4t) / (4 sqrt(pi) t^(3/2))
    return float(np.sum(w / np.cosh(l / 2) * l * np.exp(-l * l / (4 * t)))) / (4 * np.sqrt(np.pi) * t ** 1.5)
def eta(A, tmax, T=2.0, nodes=160):
    l, w = runs(tmax, A); x, g = np.polynomial.legendre.leggauss(nodes); r = np.sqrt(T); u = (x + 1) / 2 * r
    head = np.sum(g * r * np.array([F(v * v, l, w) if v > 0.05 else 0.0 for v in u])) / np.sqrt(np.pi)
    f1, f2 = F(T - 0.25, l, w), F(T, l, w); L2 = -np.log(f2 / f1) / 0.25; tail = f2 / (np.sqrt(L2) * np.exp(-T * L2)) * erfc(np.sqrt(T * L2)); return head + tail, tail, len(l)
def area(A):                                          # Omega/(2 pi) from the closed form
    return float(np.arccos((0.5 - np.cos(A)) / np.sqrt(1 - np.cos(A))) / np.pi)
def area_from_directions(A):                          # the same from three unit vectors with products 0, -1/2, -cos A
    x, y, z = 0.0, -0.5, -np.cos(A); vol = np.sqrt(max(0.0, 1 + 2 * x * y * z - x * x - y * y - z * z)); return float((2 * np.arctan2(vol, 1 + x + y + z)) % (2 * np.pi) / (2 * np.pi))
def job(a): return a[0], eta(a[0] * np.pi, a[1])
if __name__ == "__main__":
    tmax = int(sys.argv[1]) if len(sys.argv) > 1 else 700; worst = 0.0
    with mp.get_context("spawn").Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 4) as p:
        for a, (e, tail, n) in p.imap(job, [(a, tmax) for a in ANGLES]):
            want = area(a * np.pi); d = abs(abs(e) - want); worst = max(worst, d); assert abs(area_from_directions(a * np.pi) - want) < 1e-12
            print("A = %.2f pi: from the runs %+.6f   from the area %.6f   difference in size %.1e   (%d runs; beyond t = 2: %+.1e)" % (a, e, want, d, n, tail), flush=True)
    print("largest difference in size, at %d angles: %.1e" % (len(ANGLES), worst))
