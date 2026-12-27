"""NO_THIRD_BENDING.md: closed histories from the group itself. The matrices of the two records are followed from the open history to the closed one, the angle about the closing ring going from 0 to 2 pi; then the turn on all four ways round.
python3 closed_group.py RUN [RUN ...]"""
import sys, itertools
import numpy as np
import from_the_group as G
def mats(t): x, y, z = t; u = np.roots([1, -z, 1])[0]; return np.array([[x, -1], [1, 0]]), np.array([[0, u], [-1 / u, y]])
def follow(run, steps=60):
    t, *_ = G.traces(run); wa, wb = G.words(run); n = len(run); assert run.count("F") % 2
    im = G.step_traces(run, t); g = np.array(min(itertools.product((1, -1), repeat=3), key=lambda g: np.abs(im - np.array(g) * t.conj()).max()))
    def ev(A, B, wd):
        M = np.eye(2, dtype=complex)
        for c in wd: M = M @ (A if c == "a" else B)
        return M
    def turn(t):
        A, B = mats(t); best = None
        for sa in (1, -1):
            for sb in (1, -1):
                K = np.vstack([np.kron(ev(A, B, wa), np.eye(2)) - sa * np.kron(np.eye(2), A.conj().T), np.kron(ev(A, B, wb), np.eye(2)) - sb * np.kron(np.eye(2), B.conj().T)]); q, vh = np.linalg.svd(K)[1:]
                if best is None or q[-1] / q[0] < best[0]: best = (q[-1] / q[0], vh[-1].conj().reshape(2, 2))
        M = best[1]; return M / np.sqrt(np.linalg.det(M)), best[0]
    s0 = None
    def F(v, c):
        q = v[:3] + 1j * v[3:]; r = G.step_traces(run, q) - g * q.conj(); M, _ = turn(q); tr = np.trace(M @ M.conj()).real; return np.concatenate([r.real, r.imag, [tr * s0 - c]])
    M, _ = turn(t); s0 = np.sign(np.trace(M @ M.conj()).real); v = np.concatenate([t.real, t.imag]); hist = [v]
    # the first step: off the parabolic point along the curve of matrices that the turn gives back
    J = np.array([(F(v + h, 2.)[:6] - F(v - h, 2.)[:6]) / 2e-6 for h in np.eye(6) * 1e-6]).T; d = np.linalg.svd(J)[2][-1]; e = 1e-3 * np.linalg.norm(v); lo = [F(v + k * e * d, 2.)[6] for k in (1, -1)]; v1 = v + (1 if lo[0] < lo[1] else -1) * e * d; c0 = 2 + min(lo); hist.append(v1); cs = [2., c0]
    for a in np.linspace(np.arccos(c0 / 2), np.pi, steps):
        c = 2 * np.cos(a); w = hist[-1] + (hist[-1] - hist[-2]) * (c - cs[-1]) / (cs[-1] - cs[-2]) if cs[-1] != cs[-2] else hist[-1]
        for _ in range(12):
            r = F(w, c); J = np.array([(F(w + h, c) - F(w - h, c)) / 2e-7 for h in np.eye(6) * 1e-7]).T; s = np.linalg.lstsq(J, r, rcond=1e-9)[0]; w = w - s * min(1, .3 / max(np.abs(s).max(), 1e-9))
            if np.abs(s).max() < 1e-12: break
        hist.append(w); cs.append(c)
    q = w[:3] + 1j * w[3:]; M, off = turn(q); return q, M, off, np.abs(F(w, -2.)).max(), wa, wb
for run in sys.argv[1:] or ["FFFFF", "FFFFFL", "LFLFFFF"]:
    q, M, off, res, wa, wb = follow(run); A, B = mats(q); MM = M @ M.conj(); p = A @ B @ np.linalg.inv(A) @ np.linalg.inv(B); ell = np.log(np.linalg.eigvals(p)); ell = 2 * ell[np.argmax(np.abs(ell.real))]
    LA, LB, LM = G.lor(A), G.lor(B), G.lor(M, True); Z = {"a": np.eye(4, 8), "b": np.eye(4, 8, 4)}; g = {"a": LA, "b": LB}
    def way(wd):
        out = np.zeros((4, 8)); P = np.eye(4)
        for c in wd: out = out + P @ Z[c]; P = P @ g[c]
        return out
    Mi = np.linalg.inv(LM); T = np.vstack([Mi @ way(wa), Mi @ way(wb)]); cob = np.vstack([np.eye(4) - LA, np.eye(4) - LB]); N = np.linalg.svd(cob)[0][:, 4:]; T4 = N.T @ T @ N; H4 = N.T @ G.half_turn(LA, LB, g) @ N; u, vec = np.linalg.eig(T4); big = vec[:, [np.argmax(np.abs(u)), np.argmin(np.abs(u))]].real; hv = (np.abs(H4 @ big + big).max(), abs(np.trace(H4)), np.abs(H4 @ H4 - np.eye(4)).max()); ev = np.linalg.eigvals(T4); ev = ev[np.argsort(-np.abs(ev))]
    print("%-8s closed to %.0e (the turn done twice moves places by %.0e) | the ring is %.4f long and turns by %.4f | the turn on the four ways: %s | of the two that are not 1: trace of the turn done twice %.4f, and the half turn is -1 on them to %.0e (its trace on all four %.0e)" % (run, res, np.abs(LM @ LM - np.eye(4)).max(), abs(ell.real), ell.imag, np.round(ev.real, 6) if np.abs(ev.imag).max() < 1e-6 else np.round(ev, 5), (ev[0] ** 2 + ev[-1] ** 2).real, *hv[:2]))
