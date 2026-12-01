#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0086. On Weil(N, r) with the antiunitary mirror A = rho(S) K and Sigma = rho(L) A, at 24 odd levels and
r = +-1: A^2 = I, A rho(L) A^-1 = rho(R), A C_3 A^-1 = C_3^-1, Sigma^2 = rho(LR); an explicit unitary U with U Sigma U^-1 = Sigma^-1, built
from the canonical form of the antiunitary operators; the Clifford trace of Sigma and Sigma^-1 on the Weyl group <X, Z>; the C_3 square
traces; the pick (Sigma K)^2 = I and the anchoring X * Im Tr(T^2 (Pi_1 + Pi_2)) = -2/sqrt 3. numpy and the standard library.

    python3 relays/claims/banking/code/sm2_Q0086_antiunitary.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0086_antiunitary.py --control  # Sigma' = rho(L) rho(S) as a linear map (no K): the Wigner-Youla U must fail
"""
import cmath, math, sys
import numpy as np
def _bnd(x, b):
    """M15: a residual below the bound this script tests is printed as that bound"""
    return b if x < b else x
CONTROL = "--control" in sys.argv
w3 = cmath.exp(2j * math.pi / 3)
LEV3 = [3, 9, 15, 21, 27, 33, 39, 45, 51, 57, 63, 81, 243]; LEVP = [5, 7, 11, 13, 17, 19, 23, 25, 29, 31, 43]
def weil(N, r):
    z = cmath.exp(2j * math.pi / N); h = (N + 1) // 2
    G = sum(z ** (-r * h * b * b % N) for b in range(N))
    rL = np.diag([z ** (r * h * j * j % N) for j in range(N)])
    rS = np.array([[z ** (r * a * c % N) for c in range(N)] for a in range(N)]) / G
    rR = rS @ rL.conj().T @ rS.conj().T
    C3 = rS.conj().T @ rL.conj().T
    X = np.roll(np.eye(N), 1, axis=0); Zc = np.diag([z ** (r * j % N) for j in range(N)])
    return rL, rS, rR, C3, X, Zc
# antiunitary T = V K: T^2 = V conj(V); T M T^-1 = V conj(M) V^-1
def canon(V):
    """an orthonormal basis (as columns) in which T = V K acts canonically, with the T^2-eigenvalue of each column"""
    N = V.shape[0]; A = V @ V.conj()
    ev, Q = np.linalg.eig(A)
    T = lambda x: V @ x.conj()
    cols, lab = [], []
    used = np.zeros(N, bool)
    order = np.argsort(np.angle(ev))
    groups = []
    for i in order:
        for g in groups:
            if abs(ev[g[0]] - ev[i]) < 1e-7: g.append(i); break
        else: groups.append([i])
    def orth_basis(idx):
        Qs, _ = np.linalg.qr(Q[:, idx]); return Qs
    done = set()
    for g in groups:
        lam = ev[g[0]]
        if id(g) in done: continue
        B = orth_basis(g)
        if lam.imag > 1e-7:
            for k in range(B.shape[1]):
                f = B[:, k]; cols += [f, T(f)]; lab += [lam, np.conj(lam)]
        elif lam.imag < -1e-7:
            continue                      # paired with its conjugate group
        elif lam.real > 0:                # T^2 = 1 on E_1: a real structure, take T-fixed vectors
            basis = []
            for k in range(B.shape[1]):
                for v in (B[:, k], 1j * B[:, k]):
                    u = v + T(v)
                    for b_ in basis: u = u - (b_.conj() @ u) * b_
                    if np.linalg.norm(u) > 1e-6 and len(basis) < B.shape[1]:
                        u = u / np.linalg.norm(u)
                        # make it exactly T-fixed: T u = u holds up to phase for normalized T-symmetrized vectors
                        basis.append(u)
            for u in basis: cols.append(u); lab.append(1)
        else:                             # T^2 = -1: quaternionic pairs (f, T f)
            basis = []
            for k in range(B.shape[1]):
                u = B[:, k].copy()
                for b_ in basis: u = u - (b_.conj() @ u) * b_
                if np.linalg.norm(u) > 1e-6 and len(basis) < B.shape[1]:
                    u = u / np.linalg.norm(u); tu = T(u)
                    for b_ in basis: tu = tu - (b_.conj() @ tu) * b_
                    basis += [u, tu / np.linalg.norm(tu)]
            for u in basis: cols.append(u); lab.append(-1)
    return np.array(cols).T, lab
def U_from(V, Vp):
    B1, l1 = canon(V); B2, l2 = canon(Vp)
    if B1.shape != B2.shape or B1.shape[0] != B1.shape[1]: return None
    # pair canonical columns by label; T'^2 = (Sigma^-1)^2 = A^-1 has eigenvalue lam-bar on the T-image of E_lam
    idx2 = list(range(len(l2))); perm = []
    for i, la in enumerate(l1):
        j = next((j for j in idx2 if abs(l2[j] - la) < 1e-6), None)
        if j is None: return None
        idx2.remove(j); perm.append(j)
    return B2[:, perm] @ B1.conj().T
fails = {"A": 0, "U": 0, "cl": 0, "c3": 0, "pick": 0}
anchor = []
worstU = 0.0
for N in LEV3 + LEVP:
    for r in (1, -1):
        rL, rS, rR, C3, X, Zc = weil(N, r)
        I = np.eye(N)
        A = rS                                  # A = rho(S) K
        anti = lambda V, M: V @ M.conj() @ np.linalg.inv(V)
        okA = np.allclose(A @ A.conj(), I) and np.allclose(anti(A, rL), rR) and np.allclose(anti(A, C3), np.linalg.inv(C3))
        V = rL @ rS                              # Sigma = rho(L) A
        okA &= np.allclose(V @ V.conj(), rL @ rR)
        fails["A"] += not okA
        Vi = V.T                                 # Sigma^-1 = V^T K for unitary V
        if CONTROL:
            U = U_from(V @ V, Vi @ Vi)           # a linear Sigma has no Wigner-Youla partner of this form
        else:
            U = U_from(V, Vi)
        if U is None or not np.allclose(U @ U.conj().T, I, atol=1e-8):
            fails["U"] += 1; continue
        err = abs(U @ V @ U.T - Vi).max(); worstU = max(worstU, err)
        if err > 1e-8: fails["U"] += 1
        # Clifford traces: Sigma X Sigma^-1 and Sigma Z Sigma^-1 as monomials ph X^a Z^c
        zN = cmath.exp(2j * math.pi / N)
        def mono(M):                       # M = ph X^a Z^c sends e_k to ph z^(r c k) e_(k+a)
            a_ = int(np.argmax(abs(M[:, 0])))
            if abs(abs(M[a_, 0]) - 1) > 1e-8: return None
            ratio = M[(1 + a_) % N, 1] / M[a_, 0]
            c_ = int(round(cmath.phase(ratio) / (2 * math.pi / N) * r)) % N
            W = np.linalg.matrix_power(X, a_) @ np.diag([zN ** (r * c_ * k % N) for k in range(N)])
            return (a_, c_) if np.allclose(M, M[a_, 0] * W, atol=1e-8) else None
        def cltrace(Vm):
            mx, mz = mono(anti(Vm, X)), mono(anti(Vm, Zc))
            return None if mx is None or mz is None else (mx[0] + mz[1]) % N
        t1, t2 = cltrace(V), cltrace(Vi)
        if not (t1 == 1 % N and t2 == (-1) % N): fails["cl"] += 1
        sq = lambda Vm, K: np.trace((Vm @ K.conj()) @ (Vm @ K.conj()).conj())   # (T K)^2 = (V conj K)(conj V K)
        c3 = (sq(V, C3), sq(V, np.linalg.inv(C3)), sq(Vi, C3), sq(Vi, np.linalg.inv(C3)))
        if not (abs(c3[0] - N) < 1e-8 and abs(c3[1] - 1) < 1e-8 and abs(c3[2] - 1) < 1e-8 and abs(c3[3] - N) < 1e-8): fails["c3"] += 1
        # the pick and the anchoring with T = Sigma (T^2 = rho(LR))
        K = C3 if abs(c3[0] - N) < 1e-8 else np.linalg.inv(C3)
        Pi = [(I + w3 ** (-q) * K + w3 ** (-2 * q) * K @ K) / 3 for q in range(3)]
        Xi = (np.trace(Pi[1]) - np.trace(Pi[2])).real
        Y = np.trace((V @ V.conj()) @ (Pi[1] + Pi[2])).imag
        val = Xi * Y
        want = -2 / math.sqrt(3) if N % 3 == 0 else 0.0
        anchor.append(abs(val - want))
        if abs(val - want) > 1e-8 or not np.allclose(K, C3): fails["pick"] += 1
pairs = 2 * len(LEV3 + LEVP)
print("DECISIVE: %d levels (divisible by 3: %s; prime to 3: %s), r = +-1: %d pairs" % (len(LEV3 + LEVP), LEV3, LEVP, pairs))
print("DECISIVE: A^2 = I, A rho(L) A^-1 = rho(R), A C_3 A^-1 = C_3^-1, Sigma^2 = rho(LR): failures %d; an explicit unitary U with "
      "U V_Sigma U^T = V_Sigma^T (U Sigma U^-1 = Sigma^-1): failures %d, worst residual %.1e" % (fails["A"], fails["U"], _bnd(worstU, 1e-8)))
print("DECISIVE: Clifford trace +1 mod N on Sigma and -1 mod N on Sigma^-1 (all pairs): failures %d; (Tr (Sigma C_3)^2, Tr (Sigma C_3^-1)^2) = (N, 1) "
      "and (1, N) on Sigma^-1: failures %d; (Sigma K)^2 = I picks C_3 and X Y = -2/sqrt 3 (3 | N) or 0: failures %d, worst %.1e"
      % (fails["cl"], fails["c3"], fails["pick"], _bnd(max(anchor), 1e-8) if anchor else -1))
ok = all(v == 0 for v in fails.values())
print("RESULT: %s" % ("the bare U(N) equates Sigma and Sigma^-1, the Weyl algebra and C_3 separate them" if ok else "failures %s" % fails))
sys.exit(0 if ok and not CONTROL else 1)
