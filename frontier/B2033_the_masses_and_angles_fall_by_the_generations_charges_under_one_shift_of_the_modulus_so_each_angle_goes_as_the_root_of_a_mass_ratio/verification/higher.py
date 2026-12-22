"""B2033, after the run (post hoc: T5 failed for the lightest ratio at weight 0). Reading S, Re tau = 0.31, F alone (weight 0) and the 3 at
-3/2: the local power of the lightest-to-second ratio between successive heights up to 40, and what a factor of the height would give."""
import concurrent.futures as cf, json, math, pathlib, powers as P
HS = (16.0, 24.0, 32.0, 40.0)
def one(job):
    import determinant_law as DL
    from fractions import Fraction as Fr
    y, i, j = job; Y = DL.parts("0.31", y, Fr(i, 5), Fr(j, 5), "down")[2]["S"]; mp = DL.mp; mp.mp.dps = 150
    return job, [[(mp.nstr(mp.re(Y[m, n]), 130), mp.nstr(mp.im(Y[m, n]), 130)) for n in range(3)] for m in range(3)]
if __name__ == "__main__":
    with cf.ProcessPoolExecutor(6) as ex: got = dict(ex.map(one, [(y, i, j) for y in HS for i, j in P.HALF]))
    import determinant_law as DL
    mp = DL.mp; mp.mp.dps = 130; M = lambda T: mp.matrix([[mp.mpc(*v) for v in r] for r in T]); z = lambda k: mp.exp(2j*mp.pi*(k % 5)/5); prev = None; out = []
    for y in HS:
        A = M(got[y, 0, 0]); F = mp.zeros(3, 3)
        for i, j in P.HALF[1:]: F += 2*z(-i*j)*M(got[y, i, j])
        q = {}
        for n, Y in (("weight 0", F), ("weight -3/2", -mp.mpf(3)/2*A + F/6), ("up", A)):
            s = sorted(mp.svd_c(Y, compute_uv=False)); q[n] = s[0]/s[1]
        if prev:
            pw = {n: float(mp.log(prev[1][n]/q[n])/(2*mp.pi*(y-prev[0]))) for n in q}; k = {n: (pw[n]-.5)*2*math.pi*(y-prev[0])/math.log(y/prev[0]) for n in q}; out.append([prev[0], y, pw, k])
            print("heights %g to %g: powers %s | if the rest is height^-k, k = %s" % (prev[0], y, {n: round(v, 4) for n, v in pw.items()}, {n: round(v, 2) for n, v in k.items()}), flush=True)
        prev = (y, q)
    (P.HERE / "higher.json").write_text(json.dumps(out, indent=1) + "\n")
