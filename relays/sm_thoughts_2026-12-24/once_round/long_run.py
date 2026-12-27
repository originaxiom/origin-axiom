"""ONCE_ROUND.md: long runs. The blocks' shapes are made sharp by Newton's steps on their own closing equations (python-flint), then once_round.solve goes on with as many digits as the length asks for.
python3 long_run.py MOVES HOW_MANY SECONDS [SEED]"""
import sys, time, pickle, warnings; warnings.filterwarnings("ignore")
import numpy as np, mpmath as mp, snappy, flint
import once_round as O
from names import kept, curved, twice
def sharp(M, digits):
    """shapes to that many digits; one of the edges' equations follows from the others"""
    eq = M.gluing_equations("rect"); n = M.num_tetrahedra(); rows = eq[1:n] + eq[n:]; assert len(rows) == n; H = M.high_precision(); z = [str(s.real()).replace(" ", "").replace("E", "e") for s in H.tetrahedra_shapes("rect")], [str(s.imag()).replace(" ", "").replace("E", "e") for s in H.tetrahedra_shapes("rect")]; d = 55; last = None
    flint.ctx.dps = 70; Z = [flint.acb(flint.arb(a), flint.arb(b)) for a, b in zip(*z)]
    while True:
        d = min(2 * d, digits); flint.ctx.dps = d + 15; Z = [flint.acb(q.real.mid(), q.imag.mid()) for q in Z]; E = []; J = []
        for A, Bb, c in rows:
            P = flint.acb(c)
            for j in range(n):
                if A[j]: P *= Z[j] ** A[j]
                if Bb[j]: P *= (1 - Z[j]) ** Bb[j]
            E.append([1 - P]); J.append([(A[j] / Z[j] if A[j] else flint.acb(0)) - (Bb[j] / (1 - Z[j]) if Bb[j] else flint.acb(0)) for j in range(n)])
        D = flint.acb_mat(J).solve(flint.acb_mat(E), algorithm="approx") if "algorithm" in (flint.acb_mat.solve.__doc__ or "") else flint.acb_mat(J).solve(flint.acb_mat(E)); step = max(float(abs(D[j, 0]).mid()) for j in range(n)); Z = [q + flint.acb(D[j, 0].real.mid(), D[j, 0].imag.mid()) for j, q in enumerate(Z)]
        if d >= digits and last is not None: break
        last = step
    return Z, step
def group(run, digits):
    N = 2 * len(run); M = snappy.Manifold("b++" + twice(run)); M.dehn_fill((0, 1)); st = M.solution_type(); Z, step = sharp(M, digits); mp.mp.dps = digits; f = lambda q: mp.mpf(q.mid().str(digits + 5, radius=False)); return [mp.mpc(f(q.real), f(q.imag)) for q in Z], st, float(M.volume()), step
def solve(run, chi):
    digits = int(.42 * 2 * len(run)) + 45; z, st, vol, step = group(run, digits); keep = O.shapes_of; O.shapes_of = lambda r: (z, st, vol)
    try: d = O.solve(run, chi)
    finally: O.shapes_of = keep
    d["step"] = step; return d
if __name__ == "__main__":
    n, many, secs = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]); rng = np.random.default_rng(int(sys.argv[4]) if len(sys.argv) > 4 else 5000 + n); t0 = time.time(); out = []
    while len(out) < many and time.time() - t0 < secs:
        r = "".join(rng.choice(["L", "F"], size=n))
        if r.count("F") % 2 == 0 or not kept(r): continue
        r = r[r.index("F"):] + r[:r.index("F")]; c = kept(r)[rng.integers(len(kept(r)))]
        try: d = solve(r, c)
        except Exception as x: print(n, r[:30], repr(x)[:90], flush=True); continue
        C = d["C"]; q = (C[0, 1] - C[1, 0]) / 2; t = (C[0, 0] + C[1, 1]) / 2; u = np.hypot((C[0, 0] - C[1, 1]) / 2, (C[0, 1] + C[1, 0]) / 2); s = np.linalg.svd(C)[1]; ring = np.pi / d["ell"] ** 2; out.append((d["ell"], q, t, u, s[0], s[1], d["vol"], r, c, d["closes"])); print("%d moves: ring x moves %.2f, closes to %.0e, %s | C h h/pi: quarter %+.4f, same %+.4f, unlike %.4f | %.0f s" % (n, d["ell"] * n, d["closes"], d["st"][:14], q / ring, t / ring, u / ring, time.time() - t0), flush=True); pickle.dump(out, open("long_%d_%d.pkl" % (n, int(sys.argv[4]) if len(sys.argv) > 4 else 0), "wb"))
