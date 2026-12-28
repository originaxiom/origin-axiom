"""Build the canonical S4 multiplets at weights 2 and 4 from theta constants, apply the weight rule, and
construct mass matrices. Imported by m4_fit.py."""
import sys, os, math, cmath, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from m4_model import action, group, nullspace, irreducible_pieces, unitarize, cp_basis, realify, invariants, thetas, monomials

def label(rS, rT):
    d = rS.shape[0]; trS = np.trace(rS).real; trT = np.trace(rT).real
    if d == 1: return "1" if abs(trT - 1) < 1e-6 else "1'"
    if d == 2: return "2"
    # NPPT naming: 3' has T = diag(1, i, -i) (trace +1); 3 has T = -diag(1, i, -i) (trace -1)
    return "3'" if abs(trT - 1) < 1e-6 else "3"

def multiplets(k):
    Sm, Tm, res = action(k)
    AS, AT = Sm.T, Tm.T                     # action on coefficient vectors (Y_a = b_a . monomials)
    pieces, _ = irreducible_pieces(AS, AT)
    out = []
    for B in pieces:
        RS = np.linalg.lstsq(B, AS @ B, rcond=None)[0]; RT = np.linalg.lstsq(B, AT @ B, rcond=None)[0]
        rS, rT = RS.T, RT.T                 # Y -> rho Y
        d = B.shape[1]
        if d == 1:
            W = np.eye(1, dtype=complex)
        else:
            uS, uT, _ = unitarize(rS, rT)
            G = group(rS, rT); H = sum(g.conj().T @ g for g in G)
            w, V = np.linalg.eigh(H); Hh = V @ np.diag(np.sqrt(w)) @ V.conj().T
            cS, cT, V2 = cp_basis(Hh @ rS @ np.linalg.inv(Hh), Hh @ rT @ np.linalg.inv(Hh))
            W = np.linalg.inv(Hh) @ V2      # Y_c = W^-1 Y
        Bc = B @ np.linalg.inv(W).T         # coefficient vectors of the canonical components
        # overall phase so coefficient vectors are real (real q-expansion => Y(-conj tau) = conj Y(tau))
        j = np.unravel_index(np.argmax(np.abs(Bc)), Bc.shape)
        Bc = Bc * cmath.exp(-1j * cmath.phase(Bc[j]))
        Bc = Bc / np.abs(Bc).max()
        cS = np.linalg.lstsq(Bc, AS @ Bc, rcond=None)[0].T; cT = np.linalg.lstsq(Bc, AT @ Bc, rcond=None)[0].T
        out.append({"k": k, "rep": label(cS, cT), "B": Bc, "S": cS, "T": cT,
                    "imag_coeff": float(np.abs(Bc.imag).max()), "S_imag": float(np.abs(cS.imag).max()),
                    "T_offdiag": float(np.abs(cT - np.diag(np.diag(cT))).max()), "fit_residual": float(res)})
    return out

def evaluate(mult, tau, th=None):
    k = mult["k"]
    x, y, z = th if th is not None else thetas(tau)
    m = np.array([x ** a * y ** b * z ** c for (a, b, c) in monomials(k)], dtype=complex)
    return mult["B"].T @ m

# one-dim irreps in canonical form
SING = {"1": (np.eye(1, dtype=complex), np.eye(1, dtype=complex)),
        "1'": (-np.eye(1, dtype=complex), -np.eye(1, dtype=complex))}

def build():
    M2 = multiplets(2); M4 = multiplets(4)
    allm = M2 + M4
    trip = {m["rep"]: m for m in M2 if m["S"].shape[0] == 3}
    # field rep for L: a triplet (3 and 3' give the same model, see weinberg_equivalence below); take the weight-2 triplet's rep
    return M2, M4

def tensor_invariants_sym(rY, rL):
    """invariants in Y (x) L (x) L, symmetrised in the two L's; returns list of arrays C[y,a,b]"""
    N = invariants([rY[0], rL[0], rL[0]], [rY[1], rL[1], rL[1]])
    dY = rY[0].shape[0]; dL = rL[0].shape[0]
    out = []
    if N.shape[1] == 0: return out
    Cs = [N[:, i].reshape(dY, dL, dL) for i in range(N.shape[1])]
    Cs = [(C + C.transpose(0, 2, 1)) / 2 for C in Cs]
    flat = np.array([C.flatten() for C in Cs]).T
    if np.abs(flat).max() < 1e-10: return out
    u, s, vh = np.linalg.svd(flat, full_matrices=False)
    r = int((s > 1e-8).sum())
    basis = realify(u[:, :r])
    return [basis[:, i].reshape(dY, dL, dL) for i in range(basis.shape[1])]

def tensor_invariants_e(rE, rL, rY):
    N = invariants([rE[0], rL[0], rY[0]], [rE[1], rL[1], rY[1]])
    if N.shape[1] == 0: return []
    N = realify(N)
    return [N[:, i].reshape(rE[0].shape[0], rL[0].shape[0], rY[0].shape[0]) for i in range(N.shape[1])]
