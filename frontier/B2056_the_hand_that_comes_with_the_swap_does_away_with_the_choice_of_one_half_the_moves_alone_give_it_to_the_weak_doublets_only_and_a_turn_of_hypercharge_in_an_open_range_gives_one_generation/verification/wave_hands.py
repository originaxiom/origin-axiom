"""P-894, the second route: the wave equation solved on a closed run, and the hand of each wave read off the solution itself, with no index theorem.
On the double cover a zero mode psi obeys psi(g P) = R(g) x k(g, P) psi(P). The turn of orientation is T(P) = Q . conj(P), and
    (m psi)(T P) = X x k(Q, conj P) sigma_y psi(P),   X = e(theta) U,   m m = 1.
Where there is one wave, m psi = +psi or -psi: its hand, up to one sign for the whole run. The solver is B2053's (main's own). No data.
    python3 wave_hands.py [WORD] [PROCESSES]"""
import glob, importlib.util, multiprocessing as mp, pathlib, sys
from fractions import Fraction as Fr
import numpy as np
H = pathlib.Path(__file__).resolve().parent
def solver():
    f = sorted(glob.glob(str(H.parents[1] / "B2053_*" / "verification" / "solve_run.py"))) + [str(H.parents[1] / "b2053" / "verification" / "solve_run.py")]
    s = importlib.util.spec_from_file_location("b2053_solve_run", f[0]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
sr = solver(); cp, mem, inv = sr.cp, sr.mem, np.linalg.inv; SY = np.array([[0, -1j], [1j, 0]])
SIXY = {"Q": 1, "u": -4, "d": 2, "e": 6, "L": -3}
def turn_matrix(word):                                # Q of T(P) = Q . conj(P), as in solve_run.geometry
    t, _ = mem.solve(word); A, B = mem.matrices(t); a, b = mem.word_images(word, A, B); I = np.eye(2)
    M = np.vstack([np.kron(A.conj().T, I) - np.kron(I, a), np.kron(B.conj().T, I) - np.kron(I, b)]); Q = np.linalg.svd(M)[2][-1].conj().reshape(2, 2, order="F"); return Q / np.sqrt(np.linalg.det(Q))
def modes(run, al, vec, z, t):                        # the solver's basis at one point: (bundle x spinor, modes)
    la, ll = abs(run.la), abs(run.ll); ua, ul = run.la / la, run.ll / ll; q, i = [], []
    J, N = int(run.kmax * la / 2 / np.pi) + 2, int(run.kmax * ll / 2 / np.pi) + 2
    for k, x in enumerate(al):
        for j in range(-J, J + 1):
            for m in range(-N, N + 1):
                w = 2 * np.pi * ((j + x) / la * ua + m / ll * ul)
                if 1e-9 < abs(w) < run.kmax: q.append(w); i.append(k)
    q = np.array(q); a = abs(q); u = np.stack([1j * q.real - q.imag, a + 0j]) / (np.sqrt(2) * a); f = t * np.exp(1j * (q.real * z.real + q.imag * z.imag) - a * (t - run.lowest))
    return (vec[:, i][:, None, :] * u[None] * f).reshape(-1, len(q))
def hand(run, Q, theta, points=24):
    """(least angle, the next, m on the wave, how far m psi is from +-psi)"""
    U = cp.lift(run.word); X = np.exp(2j * np.pi * theta) * U; Ra = X @ X; w, v = np.linalg.eig(Ra); v = np.linalg.qr(v)[0] if abs(w[0] - w[1]) > 1e-9 else np.eye(2, dtype=complex)
    al = (np.angle(np.diag(v.conj().T @ Ra @ v)) / 2 / np.pi) % 1.0; R = {"A": cp.qi, "B": cp.qj, "T": Ra}; R.update({k.lower(): inv(g) for k, g in list(R.items())})
    M, N = run.matrix(R, al, v); q, r = np.linalg.qr(np.concatenate([M, N])); _, s, vh = np.linalg.svd(q[:len(M)]); c = np.linalg.solve(r, vh[-1].conj())
    rng = np.random.default_rng(3); top = bottom = far = 0
    for _ in range(points):
        z, t = rng.uniform() * run.la + rng.uniform() * run.ll, run.t0 * (1 + rng.uniform() * 0.6); zc = np.conj(z); z2, t2 = sr.act(Q, zc, t); k = inv(sr.s_(z2, t2)) @ Q @ sr.s_(zc, t)
        here, there = modes(run, al, v, z, t) @ c, modes(run, al, v, z2, t2) @ c; moved = np.kron(X, k @ SY) @ here; top += np.vdot(there, moved); bottom += np.vdot(there, there).real; far += np.vdot(moved, moved).real
    m = top / bottom; return float(s[-1]), float(s[-2]), complex(m), float(abs(far / bottom - 1))
_run = {}
def job(a):
    word, th = a
    if word not in _run: _run[word] = (sr.Run(word), turn_matrix(word))
    return th, hand(*_run[word], th)
def main():
    word = sys.argv[1] if len(sys.argv) > 1 else "LPLPLP"; procs = int(sys.argv[2]) if len(sys.argv) > 2 else 6; U = cp.lift(word); b = float(np.arccos(min(1.0, abs(np.trace(U).real) / 2)) / 2 / np.pi)
    # at phi = 1/4 an unturned cube puts u, d and e on a wall, where the sign sum does not speak: not asked there
    phis = [Fr(1, 5), Fr(7, 40), Fr(9, 40), Fr(3, 20), Fr(11, 40), Fr(2, 5), Fr(4, 5)] if b < 1e-6 else [Fr(1, 4), Fr(3, 4), Fr(1, 5)]; need = sorted({float(p * y % 1) for p in phis for y in SIXY.values()}); sweep = [(i + 0.5) / 16 for i in range(16)]
    ths = sorted(set(need + sweep)); chunks = [(word, t) for t in ths]
    with mp.get_context("spawn").Pool(procs) as p: got = dict(p.imap_unordered(job, chunks, chunksize=max(1, len(chunks) // procs)))
    print("the run %s: the cube turned by b = %.4f (least of the two angles)" % (word, b)); worst = 0.0
    for t in ths:
        s0, s1, m, far = got[t]
        if s0 < 1e-2: worst = max(worst, abs(abs(m) - 1), abs(m.imag), far)
    print("round the circle, at %d angles: " % len(sweep) + " ".join("%s" % ("+" if got[t][2].real > 0 else "-") if got[t][0] < 1e-2 else "." for t in sweep) + "   (+ and - the hand of the one wave there, . no wave)")
    print("one wave wherever there is one: the next angle is at least %.2f; m psi = +-psi to %.0e" % (min(g[1] for g in got.values()), worst))
    for f in phis:
        w = {k: got[float(f * y % 1)] for k, y in SIXY.items()}; h = {k: ("+" if g[2].real > 0 else "-") if g[0] < 1e-2 else "none" for k, g in w.items()}
        print("phi = %-6s: %s   %s" % (f, ", ".join("%s %s" % x for x in h.items()), "one hand on all five" if len(set(h.values())) == 1 and "none" not in h.values() else "not one hand"))
if __name__ == "__main__":
    main()
