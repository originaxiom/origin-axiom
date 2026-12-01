#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0086: an own recomputation from the claim card's definitions alone, sharing nothing
with the producer's code. Derivation only: no value is compared with a measured one. Numerical to 1e-9 where the card is
exact. Antiunitaries are pairs T = V K: T^-1 = V^T K, T M T^-1 = V conj(M) V^dag, (V K)(W K) = V conj(W), (V K)^2 = V conj(V).
At the card's 24 levels and r = +-1:
  E1 A = rho(S) K and Sigma = rho(L) A: A^2, A rho(L) A^-1, A C_3 A^-1, Sigma^2;
  E2 an explicit unitary U with U V_Sigma U^T = V_Sigma^T, built from Sigma^2's eigenspaces;
  E3 the Weyl automorphisms' traces a + d mod N of Sigma, Sigma^-1, A and K (the card's D control);
  E4 (Tr[(T C_3)^2], Tr[(T C_3^-1)^2]) for Sigma, Sigma^-1, A, K;
  E5 sector overlaps Tr(Pi_p V conj(Pi_q) V^dag) for A and Sigma;
  E6 the pick by (T K)^2 = I and X(K) Im Tr(T^2 (Pi_1 + Pi_2)).
    python3 relays/claims/banking/q0086_own.py               the decisive run
    python3 relays/claims/banking/q0086_own.py --control     the failing control: Sigma built from rho(R) in place of rho(L)
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
import numpy as np
from scipy.linalg import schur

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


LEVELS = [3, 9, 15, 21, 27, 33, 45, 63, 81, 99, 135, 189, 243, 5, 7, 11, 13, 17, 19, 23, 25, 29, 31, 43]
w = np.exp(2j * np.pi / 3)
TOL = 1e-9
c = {k: 0 for k in ("E1", "E2", "E3", "E4", "E5A", "E5S", "E6pick", "E6val")}
fail = []


def close(A, B):
    return np.abs(A - B).max() < TOL


def weyl(Y, N, r):
    """(a, c) with Y = phase X^a Z^c, X the shift and Z = diag(z^(r j)); None if Y is not of that form"""
    j0 = int(np.argmax(np.abs(Y[:, 0])))
    a = j0 % N
    z = np.exp(2j * np.pi / N)
    j = np.arange(N)
    vals = Y[(j + a) % N, j]
    if np.abs(np.abs(vals) - 1).max() > 1e-6:
        return None
    ratio = vals[1] / vals[0] if N > 1 else 1
    cc = int(round(np.angle(ratio) / (2 * np.pi / N))) * r % N
    Xa = np.roll(np.eye(N), a, axis=0)
    Zc = np.diag(z ** ((r * cc * j) % N))
    M = Xa @ Zc
    ph = vals[0] / M[a, 0]
    return (a, cc) if close(Y, ph * M) else None


def tr_cl(V, N, r):
    z = np.exp(2j * np.pi / N)
    j = np.arange(N)
    X = np.roll(np.eye(N), 1, axis=0)
    Z = np.diag(z ** ((r * j) % N))
    ac = weyl(V @ np.conj(X) @ V.conj().T, N, r)
    bd = weyl(V @ np.conj(Z) @ V.conj().T, N, r)
    if ac is None or bd is None:
        return None
    return (ac[0] + bd[1]) % N


def sq_trace(V, K):
    W = V @ np.conj(K)                       # (V K) K_lin = V conj(K) K
    return np.trace(W @ np.conj(W))


def projs(K):
    I = np.eye(K.shape[0]); K2 = K @ K
    return [(I + w ** (-q) * K + w ** (-2 * q) * K2) / 3 for q in range(3)]


for N in LEVELS:
    for r in (1, -1):
        z = np.exp(2j * np.pi / N)
        h = (N + 1) // 2
        j = np.arange(N)
        G = np.sum(z ** ((-r * h * j * j) % N))
        rL = np.diag(z ** ((r * h * j * j) % N))
        rS = z ** ((r * np.outer(j, j)) % N) / G
        rR = rS @ rL.conj().T @ rS.conj().T
        C3 = rS.conj().T @ rL.conj().T
        C3i = C3.conj().T
        VA = rS
        VS = (rR if CONTROL else rL) @ VA
        VSi = VS.T                            # Sigma^-1 = V^T K
        e1 = (close(VA @ np.conj(VA), np.eye(N)) and close(VA @ np.conj(rL) @ VA.conj().T, rR)
              and close(VA @ np.conj(C3) @ VA.conj().T, C3i) and close(VS @ np.conj(VS), rL @ rR))
        c["E1"] += e1
        if not e1:
            fail.append(("E1", N, r))
        # E2: U from Sigma^2's eigenspaces
        M2 = VS @ np.conj(VS)
        T, Q = schur(M2, output="complex")
        lam = np.diag(T)
        U = np.zeros((N, N), dtype=complex)
        used = np.zeros(N, dtype=bool)
        for k in range(N):
            if used[k]:
                continue
            l = lam[k]
            if abs(l - 1) < 1e-7:
                used[k] = True; U += np.outer(Q[:, k], Q[:, k].conj())
            elif abs(l + 1) < 1e-7:
                used[k] = True; U += 1j * np.outer(Q[:, k], Q[:, k].conj())
            elif l.imag > 0:
                idx = [m for m in range(N) if not used[m] and abs(lam[m] - l) < 1e-7]
                Vb = Q[:, idx]
                Vb, _ = np.linalg.qr(Vb)
                Ub = VS @ np.conj(Vb)              # Sigma v
                U += Ub @ Vb.conj().T + Vb @ Ub.conj().T
                for m in idx:
                    used[m] = True
                for m in range(N):
                    if not used[m] and abs(lam[m] - np.conj(l)) < 1e-7:
                        used[m] = True
        e2 = close(U @ U.conj().T, np.eye(N)) and close(U @ VS @ U.T, VS.T)
        c["E2"] += e2
        if not e2:
            fail.append(("E2", N, r))
        tS, tSi = tr_cl(VS, N, r), tr_cl(VSi, N, r)
        tP = tr_cl(np.eye(N), N, r)                 # K alone (the card's control for D = diag(1, -1)): X -> X, Z -> Z^-1
        tA = tr_cl(VA, N, r)
        e3 = tS == 1 % N and tSi == (-1) % N and tP == 0 and tA == 0
        c["E3"] += e3
        if not e3:
            fail.append(("E3", N, r, tS, tSi, tA, tP))
        q = (sq_trace(VS, C3), sq_trace(VS, C3i)); qi = (sq_trace(VSi, C3), sq_trace(VSi, C3i))
        qA = (sq_trace(VA, C3), sq_trace(VA, C3i)); qK = (sq_trace(np.eye(N), C3), sq_trace(np.eye(N), C3i))
        e4 = (abs(q[0] - N) < TOL and abs(q[1] - 1) < TOL and abs(qi[0] - 1) < TOL and abs(qi[1] - N) < TOL
              and abs(qA[0] - qA[1]) < TOL and abs(qK[0] - qK[1]) < TOL)
        c["E4"] += e4
        if not e4:
            fail.append(("E4", N, r))
        Pi = projs(C3)
        OA = np.array([[np.trace(Pi[p] @ VA @ np.conj(Pi[qq]) @ VA.conj().T) for qq in range(3)] for p in range(3)])
        OS = np.array([[np.trace(Pi[p] @ VS @ np.conj(Pi[qq]) @ VS.conj().T) for qq in range(3)] for p in range(3)])
        c["E5A"] += all(abs(OA[p, qq]) < TOL for qq in (1, 2) for p in range(3) if p != qq)
        dq = [np.trace(Pi[qq]).real for qq in range(3)]
        c["E5S"] += (all(abs(OS[qq, qq]) > TOL for qq in range(3) if dq[qq] > 0.5)
                     and any(abs(OS[p, qq]) > TOL for p in range(3) for qq in range(3) if p != qq))
        for V, want in ((VS, "C3"), (VSi, "C3^-1")):
            picks = [nm for nm, K in (("C3", C3), ("C3^-1", C3i)) if close((V @ np.conj(K)) @ np.conj(V @ np.conj(K)), np.eye(N))]
            c["E6pick"] += picks == [want]
            K = C3 if want == "C3" else C3i
            P_ = projs(K)
            Xk = (np.trace(P_[1]) - np.trace(P_[2])).real
            T2 = V @ np.conj(V)
            val = Xk * np.trace(T2 @ (P_[1] + P_[2])).imag
            target = -2 / np.sqrt(3) if N % 3 == 0 else 0.0
            c["E6val"] += abs(val - target) < TOL
            if abs(val - target) >= TOL:
                fail.append(("E6", N, r, want, round(val, 6)))
n = 2 * len(LEVELS)
show("E1 A^2 = I, A rho(L) A^-1 = rho(R), A C3 A^-1 = C3^-1, Sigma^2 = rho(LR), phase +1 (pairs):", "%d/%d" % (c["E1"], n),
     c["E1"] == n)
show("E2 explicit unitary U with U V_Sigma U^T = V_Sigma^T (pairs):", "%d/%d" % (c["E2"], n), c["E2"] == n)
show("E3 tr_Cl = +1 (Sigma), -1 (Sigma^-1), 0 (A), 0 (K) mod N (pairs):", "%d/%d" % (c["E3"], n), c["E3"] == n)
show("E4 (Tr[(T C3)^2], Tr[(T C3^-1)^2]) = (N, 1) on Sigma, (1, N) on Sigma^-1, equal on A and K (pairs):",
     "%d/%d" % (c["E4"], n), c["E4"] == n)
show("E5 A keeps H_1, H_2 (off-diagonal overlaps 0); Sigma's diagonal overlaps non-zero on every non-empty sector and some off-diagonal overlap non-zero (pairs):",
     "%d/%d, %d/%d" % (c["E5A"], n, c["E5S"], n), c["E5A"] == n)
show("E6 picks (C3 for Sigma, C3^-1 for Sigma^-1); X(K) Im Tr(T^2 (Pi_1 + Pi_2)) = -2/sqrt3 at 3 | N, 0 else (cases):",
     "%d/%d, %d/%d" % (c["E6pick"], 2 * n, c["E6val"], 2 * n), c["E6pick"] == 2 * n and c["E6val"] == 2 * n)
show("failures:", fail[:6], not fail)
sys.exit(0 if not CONTROL else (1 if not ok else 0))
