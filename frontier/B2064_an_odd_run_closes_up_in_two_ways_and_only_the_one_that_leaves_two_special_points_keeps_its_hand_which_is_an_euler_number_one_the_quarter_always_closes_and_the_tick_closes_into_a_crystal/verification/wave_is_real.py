"""Is the wave its own conjugate at the quarter, so that a field that is the same everywhere can couple to it? On the open space of five runs, by main's solver of B2053 and B2056. No data.
f = psi^T (eps x eps) psi is what a constant field that pairs a wave with itself multiplies. Under the turn T it must come back to itself, and its phase must not wander, or the sum over the space is 0.
For the split: Q (on the doublet times the parity) with u (on the doublet): f' = psi_chi^T (eps x eps) psi for a field without an index of the doublet's own, g' = psi_chi^T (eps q x eps) psi for one with it (q the parity's unit)."""
import importlib.util, multiprocessing as mp, sys
import numpy as np
import pathlib
F = sorted(pathlib.Path(__file__).resolve().parents[2].glob("B2056_*/verification/wave_hands.py")) + sorted(pathlib.Path("/Users/dri/origin-axiom/frontier").glob("B2056_*/verification/wave_hands.py")); s = importlib.util.spec_from_file_location("wh", F[0]); wh = importlib.util.module_from_spec(s); s.loader.exec_module(wh)
sr, cp, inv, SY = wh.sr, wh.cp, np.linalg.inv, wh.SY; EPS = np.array([[0, 1], [-1, 0]], complex); QI, QJ = cp.qi, cp.qj
def wave(run, theta, chi):
    U = cp.lift(run.word); X = np.exp(2j*np.pi*theta) * U; Ra = X @ X; w, v = np.linalg.eig(Ra); v = np.linalg.qr(v)[0] if abs(w[0]-w[1]) > 1e-9 else np.eye(2, dtype=complex)
    al = (np.angle(np.diag(v.conj().T @ Ra @ v)) / 2 / np.pi) % 1.0; R = {"A": QI * (-1)**chi[0], "B": QJ * (-1)**chi[1], "T": Ra}; R.update({k.lower(): inv(g) for k, g in list(R.items())})
    M, N = run.matrix(R, al, v); q, r = np.linalg.qr(np.concatenate([M, N])); _, sv, vh = np.linalg.svd(q[:len(M)]); c = np.linalg.solve(r, vh[-1].conj()); return sv[-1], (lambda z, t: wh.modes(run, al, v, z, t) @ c)
def job(a):
    word, theta, chi = a; run = sr.Run(word); Q = wh.turn_matrix(word); s0, psi = wave(run, theta, chi); rng = np.random.default_rng(5); B = np.kron(EPS, EPS); f, n, ft = [], [], []
    if s0 > 1e-2: return a, None
    P = [(rng.uniform()*run.la + rng.uniform()*run.ll, run.t0*(1 + rng.uniform()*0.6)) for _ in range(40)]
    for z, t in P:
        p = psi(z, t); z2, t2 = sr.act(Q, np.conj(z), t); p2 = psi(z2, t2); f.append(p @ B @ p); ft.append(p2 @ B @ p2); n.append(np.vdot(p, p).real)
    f, ft, n = map(np.array, (f, ft, n)); u = f / n; out = [abs(u).min(), abs(u).max(), np.abs(u/abs(u) - u[0]/abs(u[0])).max(), np.median((ft/f).real), np.abs(ft/f - np.median((ft/f).real)).max()]
    if any(chi):
        s1, psi0 = wave(run, theta, (0, 0)); q = {(1, 0): QJ, (0, 1): QI, (1, 1): QI @ QJ}[chi]; F, G, FT, GT = [], [], [], []
        for z, t in P:
            p, p0 = psi(z, t), psi0(z, t); z2, t2 = sr.act(Q, np.conj(z), t); r, r0 = psi(z2, t2), psi0(z2, t2); m = np.linalg.norm(p)*np.linalg.norm(p0)
            F.append(p @ B @ p0 / m); G.append(p @ np.kron(EPS @ q, EPS) @ p0 / m)
        F, G = np.array(F), np.array(G); out += [abs(F).max(), abs(G).min(), np.abs(G/abs(G) - G[0]/abs(G[0])).max()]
    return a, out
if __name__ == "__main__":
    T = [("LP", .25, (0, 0)), ("LP", .28, (0, 0)), ("LLP", .25, (0, 0)), ("LLP", .2, (0, 0)), ("LLP", .25, (1, 1)), ("LLLP", .25, (0, 0)), ("LPLPLP", .25, (0, 0)), ("LPLPLP", .2, (0, 0)), ("LPLPLP", .25, (1, 0))]
    with mp.get_context("spawn").Pool(5) as p:
        for a, o in p.imap(job, T):
            if o is None: print(a, "no wave"); continue
            print("%-7s theta %.2f parity %s: |f| / |psi|^2 from %.6f to %.6f; its phase wanders by %.1e; f(T P) / f(P) = %+.4f (to %.0e)" % (a[0], a[1], a[2], *o[:5]) + ("" if len(o) == 5 else "\n        Q with u: a constant field without the doublet's index gives |f'| <= %.1e everywhere; with it |g'| >= %.6f, phase wanders %.1e" % tuple(o[5:])), flush=True)
