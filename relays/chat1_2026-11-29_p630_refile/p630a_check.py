#!/usr/bin/env python3
"""P-630, part A, on its own card (Q0012's settlement): the deviation read-out's positive control on the golden chain.
Data-free; reads no file; the chain is built from B220's rule, not from main's code.

    python3 relays/chat1_2026-11-29_p630_refile/p630a_check.py            # decisive: exit 0 when the claim holds
    python3 relays/chat1_2026-11-29_p630_refile/p630a_check.py --control  # one input made wrong per condition; exits 1

Self-contained. The chain's code (states to fit_pow_plus_inv) is copied from this seat's sealed p630_control.py of
2026-11-25 (relays/chat1_2026-11-25_p630/, SHA-256 2a5841e1c035ddc9), lines 50 to 197, each function AST-identical
to its original. main() is new: it carries this card's criteria and a control switch.

THE OBJECT. N Fibonacci anyons on a ring (N even), fusion-path labels l_i in {0 = identity, 1 = tau}, no two
cyclically adjacent 0s; H_c = -sum_i P_i, with P_i the projector of anyons (i, i+1) onto the identity channel (B220,
B222: on l_i given (l_{i-1}, l_{i+1}) it is 1 for (0, 0), 0 for mixed neighbours, and the block
[[phi^-2, phi^-3/2], [phi^-3/2, phi^-1]] for (1, 1)). Its continuum limit is tricritical Ising, c = 7/10 (B220).

THE METHOD (the one P-630 asks for, run where the answer is known). Deviate H_c -> H_c + g V along the density of
identity labels V_mu = sum_i (1 - l_i) and linearise at g = 0. The component <phi| V |0> on the finite-size state of a
scaling field phi scales as N^(y - 1), y = 2 - x_phi; h = x / 2 = (1 - s) / 2 from the slope s of the least-squares
fit ln|<phi| V |0>| = b + s ln N + c / N + d / N^2 over N = 12, 14, ..., 30. At k = 0, level 1 is epsilon (h = 1/10)
and level 2 is epsilon' (h = 3/5); at k = pi, level 0 is sigma. V_Y = sum_i (P_i P_{i+1} + P_{i+1} P_i) commutes with
the topological symmetry Y, which V_mu does not; epsilon and epsilon' lie in Y's tau-flux sector (Feiguin et al.
2007, an import, not built here), so V_Y's components on them vanish.

THE CONDITION. G1, G2, A1 and A3 are the sealed cells of 2026-11-25, with the thresholds written before that sealed run,
which they passed; the claim holds iff all four hold again:
  G1. At N = 10 and 12 the union of all momentum sectors' spectra equals the full spectrum to 1e-10, and every
      sector matrix is Hermitian to 1e-12.
  G2. At N = 30, (E_2 - E_0) / (E_1 - E_0) is within 0.3 of 6, and (E_pi,0 - E_0) / (E_1 - E_0) within 0.03 of 3/8.
  A1. From <1| V_mu |0>, |h - 1/10| <= 0.01: the read-out recovers epsilon's dimension.
  A3. For N = 12 to 22, |<1| V_Y |0>| and |<2| V_Y |0>| are below 1e-10, while V_Y has a component above 1e-6 on at
      least one of the k = 0 levels 3 to 7.
POST HOC, INFORMATION ONLY, OUTSIDE THE VERDICT. epsilon prime's h from <2| V_mu |0> (the sealed A2 expected
|h - 3/5| <= 0.03 and failed with 0.50860, so the sealed control's "passes" was False); the size map's two readings
(the sealed B1 held; the sealed B2, epsilon's gap within 0.06 of 3/5, failed with 0.52820); the local h from N = 28 and
30; the per-size table, with absolute values of the amplitudes, so that the output does not depend on the eigensolver's
signs. A first version of this script (committed at 2cd3c6643) put A2 in its verdict with its sense reversed
(|h - 3/5| > 0.03); a cold referee read showed that is a criterion fitted to a known failure, and this version prints it
as information. h is printed to three decimals on the DECISIVE lines.

THE CONTROL (--control) makes one input wrong for each condition: one momentum sector is left out of the union (G1);
sigma's level is read at k = 0 in place of k = pi (G2); epsilon's amplitude is read from level 2 (A1); V_mu stands in
for V_Y (A3). Each condition then fails, and the control exits 1.

NOT CLAIMED: epsilon prime's dimension either way; anything about N > 30 (this seat's post hoc rings to N = 36 of
2026-11-25 are not part of this card); the trace maps (part B, its own card); data of any kind.
"""
import sys

CONTROL = "--control" in sys.argv


def say(text):
    print("DECISIVE: " + text, flush=True)


# ---- copied from relays/chat1_2026-11-25_p630/p630_control.py (SHA-256 2a5841e1c035ddc9), lines 50 to 197
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh

PHI = (1 + 5 ** 0.5) / 2
D0, D1, OFF = PHI ** -2, PHI ** -1, PHI ** -1.5
DENSE = 2000


def states(N):
    """All cyclic N-bit labellings with no two adjacent 0s, as integers (bit i = l_i), sorted."""
    X = np.array([0, 1], dtype=np.int64)
    for i in range(1, N):
        prev = (X >> (i - 1)) & 1
        X = np.concatenate([X[prev == 1], X | (1 << i)])
    X = X[((X & 1) | ((X >> (N - 1)) & 1)) == 1]
    return np.sort(X)


def rot(X, m, N):
    """T^m: the label at site i moves to site i + m."""
    m %= N
    if m == 0:
        return X.copy()
    return ((X << m) | (X >> (N - m))) & ((1 << N) - 1)


def orbits(X, N):
    """For every state: its representative (least rotation), the shift d with state = T^d rep, and its period."""
    rep = X.copy()
    for m in range(1, N):
        rep = np.minimum(rep, rot(X, m, N))
    shift = np.full(len(X), -1)
    for m in range(N):
        hit = (rot(rep, m, N) == X) & (shift < 0)
        shift[hit] = m
    per = np.full(len(X), N)
    for m in range(N - 1, 0, -1):
        per = np.where(rot(X, m, N) == X, m, per)
    return rep, shift, per


def apply_P(X, A, i, N):
    """P_i on states X (bits above N are carried untouched) with amplitudes A."""
    bm, bi, bp = (X >> ((i - 1) % N)) & 1, (X >> i) & 1, (X >> ((i + 1) % N)) & 1
    m00, m11 = (bm == 0) & (bp == 0), (bm == 1) & (bp == 1)
    Xs, As, bs = X[m11], A[m11], bi[m11]
    return (np.concatenate([X[m00], Xs, Xs ^ (1 << i)]),
            np.concatenate([A[m00], As * np.where(bs == 0, D0, D1), As * OFF]))


def op_H(X, A, i, N):
    return apply_P(X, -A, i, N)


def op_VY(X, A, i, N):
    j = (i + 1) % N
    X1, A1 = apply_P(*apply_P(X, A, j, N), i, N)
    X2, A2 = apply_P(*apply_P(X, A, i, N), j, N)
    return np.concatenate([X1, X2]), np.concatenate([A1, A2])


class Chain:
    def __init__(self, N):
        self.N = N
        self.X = states(N)
        assert len(self.X) == round(PHI ** N + (-PHI) ** (-N))          # the Lucas number L_N
        self.rep, self.shift, self.per = orbits(self.X, N)
        isrep = self.rep == self.X
        self.R, self.P = self.X[isrep], self.per[isrep]

    def sector(self, j):
        ok = (j * self.P) % self.N == 0
        return self.R[ok], self.P[ok]

    def matrix(self, j, op):
        """The k = 2 pi j / N block of sum_i op_i (or of V_mu when op is None): column = source representative,
        entry amp * exp(i k d) * sqrt(P_src / P_tgt) for an image T^d r'."""
        N = self.N
        R, P = self.sector(j)
        D = len(R)
        if op is None:
            M = sp.diags(np.array([N - bin(int(r)).count("1") for r in R], float)).tocsr()
        else:
            k = 2 * np.pi * j / N
            secpos = -np.ones(len(self.X), dtype=np.int64)
            secpos[np.searchsorted(self.X, R)] = np.arange(D)
            tagged = R | (np.arange(D, dtype=np.int64) << N)
            rows, cols, vals = [], [], []
            for i in range(N):
                Xt, At = op(tagged, np.ones(D), i, N)
                src, st = Xt >> N, Xt & ((1 << N) - 1)
                idx = np.searchsorted(self.X, st)
                assert np.all(self.X[idx] == st)                         # images stay in the constrained space
                tgt = secpos[np.searchsorted(self.X, self.rep[idx])]
                keep = tgt >= 0
                ph = np.exp(1j * k * self.shift[idx][keep])
                rows.append(tgt[keep])
                cols.append(src[keep])
                vals.append(At[keep] * ph * np.sqrt(P[src[keep]] / self.per[idx][keep]))
            M = sp.coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))),
                              shape=(D, D)).tocsr()
            if (2 * j) % N == 0:
                assert abs(M.imag).max() < 1e-12 if M.nnz else True
                M = M.real.tocsr()
        return M


def full_H(N):
    X = states(N)
    D = len(X)
    H = np.zeros((D, D))
    for i in range(N):
        tagged = X | (np.arange(D, dtype=np.int64) << N)
        Xt, At = op_H(tagged, np.ones(D), i, N)
        np.add.at(H, (np.searchsorted(X, Xt & ((1 << N) - 1)), Xt >> N), At)
    return H


def low(M, n):
    """The n lowest eigenpairs of a real symmetric block, dense below DENSE, else Lanczos to machine precision."""
    if M.shape[0] <= DENSE:
        w, v = np.linalg.eigh(M.toarray() if sp.issparse(M) else M)
        return w[:n], v[:, :n]
    w, v = eigsh(M, k=n, which="SA", tol=0)
    o = np.argsort(w)
    return w[o], v[:, o]


def fit_log(Ns, F):
    """ln|F| = b + s ln N + c/N + d/N^2; returns s."""
    Ns = np.asarray(Ns, float)
    A = np.stack([np.ones_like(Ns), np.log(Ns), 1 / Ns, 1 / Ns ** 2], 1)
    return np.linalg.lstsq(A, np.log(np.abs(F)), rcond=None)[0][1]


def fit_pow_plus_inv(Ns, F):
    """F = a N^s + c/N, s on a grid of step 1e-4 in [-1.5, 1.5]; returns s."""
    Ns, F = np.asarray(Ns, float), np.asarray(F, float)
    best = (np.inf, None)
    for s in np.arange(-1.5, 1.5, 1e-4):
        A = np.stack([Ns ** s, 1 / Ns], 1)
        r = F - A @ np.linalg.lstsq(A, F, rcond=None)[0]
        if r @ r < best[0]:
            best = (r @ r, s)
    return best[1]


# ---- end of the copied block


def main():
    out = {}
    # G1: the gate
    g1 = True
    for N in (10, 12):
        ch = Chain(N)
        full = np.sort(np.linalg.eigvalsh(full_H(N)))
        pieces, herm = [], 0.0
        for j in range(N):
            if CONTROL and j == N - 1:
                continue                                    # wrong on purpose in the control (G1): a sector left out
            M = ch.matrix(j, op_H)
            if M.shape[0] == 0:
                continue
            Md = M.toarray()
            herm = max(herm, np.abs(Md - Md.conj().T).max())
            pieces.append(np.linalg.eigvalsh(Md))
        union = np.sort(np.concatenate(pieces))
        diff = np.abs(union - full).max() if len(union) == len(full) else np.inf
        g1 &= bool(diff < 1e-10 and herm < 1e-12)
        print("  G1 N=%d: dim %d, sectors' union vs full spectrum %.1e, worst non-Hermiticity %.1e"
              % (N, len(full), diff, herm), flush=True)
    out["G1"] = g1
    say("G1 at N = 10 and 12 the momentum sectors' spectra make the full spectrum, every block Hermitian: %s" % g1)

    sizes = list(range(12, 31, 2))
    rec = {k: [] for k in ("A_eps", "A_epsp", "D_sig", "D_eps", "r6", "rsig")}
    a3 = True
    for N in sizes:
        ch = Chain(N)
        H0, Hpi = ch.matrix(0, op_H), ch.matrix(N // 2, op_H)
        V0, Vpi = ch.matrix(0, None), ch.matrix(N // 2, None)
        E0, U0 = low(H0, 8)
        Ep, Up = low(Hpi, 2)
        if CONTROL:
            Ep, Up = E0[1:], U0[:, 1:]                      # wrong on purpose in the control (G2): sigma read at k = 0
        g = U0[:, 0]
        Vg = V0 @ g
        a_eps, a_epsp = U0[:, 1] @ Vg, U0[:, 2] @ Vg
        if CONTROL:
            a_eps = U0[:, 2] @ Vg                                 # wrong on purpose in the control (A1): level 2
        d_eps = U0[:, 1] @ (V0 @ U0[:, 1]) - g @ Vg
        d_sig = Up[:, 0] @ ((V0 if CONTROL else Vpi) @ Up[:, 0]) - g @ Vg
        r6 = (E0[2] - E0[0]) / (E0[1] - E0[0])
        rsig = (Ep[0] - E0[0]) / (E0[1] - E0[0])
        for k_, v_ in zip(rec, (a_eps, a_epsp, d_sig, d_eps, r6, rsig)):
            rec[k_].append(v_)
        line = ("  N=%2d dim0 %6d dimpi %6d | E1-E0 %.6f  r6 %.4f  rsig %.4f | |<1|Vmu|0>| %.6e |<2|Vmu|0>| %.6e"
                % (N, H0.shape[0], Hpi.shape[0], E0[1] - E0[0], r6, rsig, abs(a_eps), abs(a_epsp)))
        if N <= 22:
            VY = V0 if CONTROL else ch.matrix(0, op_VY)           # wrong on purpose in the control (A3): V_mu for V_Y
            assert np.abs((VY - VY.T)).max() < 1e-12
            VYg = VY @ g
            comps = [abs(U0[:, n] @ VYg) for n in range(1, 8)]
            ok = comps[0] < 1e-10 and comps[1] < 1e-10 and max(comps[2:]) > 1e-6
            a3 &= bool(ok)
            line += " | V_Y on levels 1..7: " + " ".join("%.1e" % c for c in comps)
        print(line, flush=True)
    out["G2"] = bool(abs(rec["r6"][-1] - 6) <= 0.3 and abs(rec["rsig"][-1] - 3 / 8) <= 0.03)
    say("G2 at N = 30 the levels are the ones named: r6 within 0.3 of 6 and sigma's ratio within 0.03 of 3/8: %s"
        % out["G2"])
    h1 = (1 - fit_log(sizes, rec["A_eps"])) / 2
    h2 = (1 - fit_log(sizes, rec["A_epsp"])) / 2
    out["A1"] = bool(abs(h1 - 0.1) <= 0.01)
    say("A1 epsilon from <1|V_mu|0>: h = %.3f; within 0.01 of 1/10: %s" % (h1, out["A1"]))
    print("  (information, post hoc) epsilon' from <2|V_mu|0>: h = %.3f (3/5 expected by the sealed A2, within 0.03)"
          % h2, flush=True)
    out["A3"] = a3
    say("A3 V_Y has no component on epsilon or epsilon' (below 1e-10) and one on a level 3 to 7 (above 1e-6), "
        "N = 12 to 22: %s" % a3)
    hb1 = (1 - fit_log(sizes, rec["D_sig"])) / 2
    hb2 = (1 - fit_pow_plus_inv(sizes, rec["D_eps"])) / 2
    loc = [(1 - (np.log(abs(F[-1])) - np.log(abs(F[-2]))) / (np.log(sizes[-1]) - np.log(sizes[-2]))) / 2
           for F in (rec["A_eps"], rec["A_epsp"])]
    print("  (information) A1 h = %.5f, epsilon prime h = %.5f; local h from N = 28, 30: %.5f and %.5f"
          % (h1, h2, loc[0], loc[1]))
    print("  (information) the size map: from sigma's gap h = %.5f, from epsilon's gap h = %.5f" % (hb1, hb2))
    if CONTROL:
        caught = not any(out.values())
        print("CONTROL: the checks %s the errors made on purpose (G1, G2, A1, A3 each fail: %s)"
              % ("caught" if caught else "MISSED", caught))
        return 1 if caught else 0
    ok = all(out.values())
    say("VERDICT: the claim holds (G1, G2, A1, A3): %s; failing: %s" % (ok, [k for k, v in out.items() if not v]))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
