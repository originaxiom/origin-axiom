#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0108: an own build of the golden chain from the claim card's rule, sharing nothing
with the producer's code. Derivation only: no value is compared with a measured one. Labels are bits (1 = tau, 0 =
identity) on a ring with no two cyclically adjacent 0s; H_c = -sum_i P_i; momentum sectors from rotation representatives.
  G1 N = 10, 12: the momentum sectors' spectra together equal the full spectrum (dense);
  G2 N = 30: (E_2 - E_0)/(E_1 - E_0) and (E_pi,0 - E_0)/(E_1 - E_0);
  A1 N = 12..30: |<1|V_mu|0>| at k = 0 and h = (1 - s)/2 from the fit ln|.| = b + s ln N + c/N + d/N^2;
  A3 N = 12..22: V_Y's components on k = 0 levels 1..7.
    python3 relays/claims/banking/q0108_own.py               the decisive run
    python3 relays/claims/banking/q0108_own.py --control     the failing control: epsilon read from level 2, V_mu for V_Y
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
import numpy as np
import scipy.sparse as sps
from scipy.sparse.linalg import eigsh

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True


def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False


PHI = (1 + 5 ** 0.5) / 2
BLK = np.array([[PHI ** -2, PHI ** -1.5], [PHI ** -1.5, PHI ** -1]])     # rows: new l, cols: old l (0 = identity)


def configs(N):
    xs = np.arange(1 << N, dtype=np.int64) if N <= 22 else None
    if xs is not None:
        mask = (1 << N) - 1
        z = (~xs) & mask
        rot = ((z << 1) | (z >> (N - 1))) & mask
        return xs[(z & rot) == 0]
    # build by linear DP on strings with no adjacent zeros, then the cyclic condition
    ends1, ends0 = np.array([1], dtype=np.int64), np.array([0], dtype=np.int64)      # first bit (bit 0)
    first1, first0 = ends1.copy(), ends0.copy()
    arr = np.array([1, 0], dtype=np.int64)
    last = np.array([1, 0], dtype=np.int64)
    for k in range(1, N):
        keep1 = arr | (1 << k)
        keep0 = arr[last == 1]
        arr = np.concatenate([keep1, keep0])
        last = np.concatenate([np.ones(len(keep1), dtype=np.int64), np.zeros(len(keep0), dtype=np.int64)])
    ok_cyc = ((arr & 1) | ((arr >> (N - 1)) & 1)) == 1
    return np.sort(arr[ok_cyc])


def rot(x, d, N):
    mask = (1 << N) - 1
    d %= N
    return ((x << d) | (x >> (N - d))) & mask if d else x


def rep_of(x, N):
    """representative (least rotation), the shift d with x = rot(rep, d), and the orbit size of rep"""
    R = np.stack([rot(x, m, N) for m in range(N)])
    m = np.argmin(R, axis=0)
    rep = R[m, np.arange(len(x))]
    return rep, (N - m) % N


def orbit_size(rep, N):
    n = np.full(len(rep), N, dtype=np.int64)
    for d in range(N - 1, 0, -1):
        hit = rot(rep, d, N) == rep
        n[hit] = d
    return n


def apply_P(x, amp, src, i, N):
    """P_i on configurations x with amplitudes amp, each carrying its source index: returns (configs, amps, sources)"""
    a = (x >> ((i - 1) % N)) & 1
    b = (x >> ((i + 1) % N)) & 1
    l = (x >> i) & 1
    both0 = (a == 0) & (b == 0)
    both1 = (a == 1) & (b == 1)
    xs, ams, srs = [x[both0]], [amp[both0]], [src[both0]]
    xb, ab, lb, sb = x[both1], amp[both1], l[both1], src[both1]
    for new in (0, 1):
        xs.append((xb & ~np.int64(1 << i)) | (np.int64(new) << i)); ams.append(ab * BLK[new, lb]); srs.append(sb)
    return np.concatenate(xs), np.concatenate(ams), np.concatenate(srs)


def sector(N, k_num, op="H"):
    """reps, orbit sizes, the k-sector matrix of op (H = -sum P_i; VY = sum P_i P_{i+1} + P_{i+1} P_i), k = 2 pi k_num / N"""
    allc = configs(N)
    rep, _ = rep_of(allc, N)
    reps = np.unique(rep)
    n = orbit_size(reps, N)
    k = 2 * np.pi * k_num / N
    good = np.abs(np.exp(-1j * k * n) - 1) < 1e-9
    reps, n = reps[good], n[good]
    order = np.argsort(reps)
    reps, n = reps[order], n[order]
    rows, cols, vals = [], [], []
    src = np.arange(len(reps))
    one = np.ones(len(reps))
    for i in range(N):
        if op == "H":
            pieces = [apply_P(reps, -one, src, i, N)]
        else:
            pieces = []
            for p, q in ((i, (i + 1) % N), ((i + 1) % N, i)):
                y, am, sr = apply_P(reps, one, src, q, N)
                pieces.append(apply_P(y, am, sr, p, N))
        for ys, amps, srcs in pieces:
            keep = amps != 0
            ys, amps, srcs = ys[keep], amps[keep], srcs[keep]
            r2, d = rep_of(ys, N)
            pos = np.searchsorted(reps, r2)
            pos[pos >= len(reps)] = 0
            m = reps[pos] == r2
            tgt = pos[m]
            rows.append(tgt); cols.append(srcs[m])
            vals.append(amps[m] * np.exp(1j * k * d[m]) * np.sqrt(n[srcs[m]] / n[tgt]))
    M = sps.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(len(reps), len(reps)))
    if k_num == 0 or 2 * k_num == N:
        M = sps.csr_matrix(M.real)
    return reps, n, M


def full_H(N):
    c = configs(N)
    idx = {int(x): j for j, x in enumerate(c)}
    H = np.zeros((len(c), len(c)))
    for i in range(N):
        ys, am, src = apply_P(c, -np.ones(len(c)), np.arange(len(c)), i, N)
        for s, y, v in zip(src, ys, am):
            if v:
                H[idx[int(y)], s] += v
    return np.linalg.eigvalsh(H)


g1 = []
for N in (10, 12):
    full = full_H(N)
    secs = np.sort(np.concatenate([np.linalg.eigvalsh(sector(N, m)[2].toarray()) for m in range(N)]))
    g1.append(len(full) == len(secs) and np.allclose(full, secs, atol=1e-9))
show("G1 momentum sectors make the full spectrum at N = 10, 12:", g1, all(g1))


def lowest(M, k):
    if M.shape[0] <= 400:
        w, v = np.linalg.eigh(M.toarray())
        return w[:k], v[:, :k]
    w, v = eigsh(M, k=k, which="SA", tol=1e-12)
    o = np.argsort(w)
    return w[o], v[:, o]


A1 = {}
VY = {}
info2 = {}
for N in range(12, 31, 2):
    reps, n, H0 = sector(N, 0)
    nlev = 8
    E, V = lowest(H0, nlev)
    vmu = np.array([N - bin(int(r)).count("1") for r in reps], dtype=float)           # V_mu, diagonal, constant on orbits
    lev = 2 if CONTROL else 1
    A1[N] = abs(V[:, lev] @ (vmu * V[:, 0]))
    info2[N] = abs(V[:, 2] @ (vmu * V[:, 0]))
    if N == 30:
        _, _, Hpi = sector(N, N // 2)
        Epi, _ = lowest(Hpi, 1)
        G2 = ((E[2] - E[0]) / (E[1] - E[0]), (Epi[0] - E[0]) / (E[1] - E[0]))
    if N <= 22:
        if CONTROL:
            comp = np.abs(V.T @ (vmu * V[:, 0]))
        else:
            _, _, MY = sector(N, 0, op="VY")
            comp = np.abs(V.T @ (MY @ V[:, 0]))
        VY[N] = comp


def fit(d):
    Ns = np.array(sorted(d)); y = np.log(np.array([d[x] for x in Ns]))
    A = np.stack([np.ones(len(Ns)), np.log(Ns), 1 / Ns, 1 / Ns ** 2], axis=1)
    s = np.linalg.lstsq(A, y, rcond=None)[0][1]
    return (1 - s) / 2


h1 = fit(A1)
show("G2 at N = 30: (E2 - E0)/(E1 - E0) within 0.3 of 6; (Epi0 - E0)/(E1 - E0) within 0.03 of 3/8:",
     (bool(abs(G2[0] - 6) < 0.3), bool(abs(G2[1] - 3 / 8) < 0.03)), abs(G2[0] - 6) < 0.3 and abs(G2[1] - 3 / 8) < 0.03)
show("A1 h from epsilon's component (N = 12..30) within 0.01 of 1/10:", bool(abs(h1 - 0.1) < 0.01), abs(h1 - 0.1) < 0.01)
a3 = all(VY[N][1] < 1e-10 and VY[N][2] < 1e-10 and VY[N][3:8].max() > 1e-6 for N in VY)
show("A3 V_Y on levels 1, 2 below 1e-10 and some level 3..7 above 1e-6, N = 12..22:", bool(a3), a3)
print("information: G2 ratios %.4f, %.4f; h(epsilon) = %.5f; h from level 2 = %.5f (not decisive)"
      % (G2[0], G2[1], h1, fit(info2)))
sys.exit(0 if not CONTROL else (1 if not ok else 0))
