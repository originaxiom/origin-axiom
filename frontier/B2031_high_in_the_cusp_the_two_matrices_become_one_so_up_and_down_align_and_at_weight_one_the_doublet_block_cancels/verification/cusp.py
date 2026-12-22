"""B2031 (data-free). The two family matrices of B2029 and B2030 high in the cusp. See EXPECTATIONS_HASHED.md.
Run: python3 cusp.py            (200 couplings in five processes, a few minutes; writes couplings.json and cusp.json)
     python3 cusp.py --read     (the statements again from couplings.json, seconds)"""
import concurrent.futures as cf, json, math, pathlib, sys
from fractions import Fraction as Fr
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(next(HERE.parents[1].glob("B1945_*")) / "verification"))
COLS, HS, RD = ("0.13", "0.31"), (1.7, 3.0, 5.0, 8.0), ("S", "St")


def one(job):
    import determinant_law as DL
    x, y, i, j = job; Y = DL.parts(x, y, Fr(i, 5), Fr(j, 5), "down")[2]; mp = DL.mp; mp.mp.dps = 45
    return "%s,%s,%d,%d" % job, {r: [[[mp.nstr(mp.re(Y[r][m, n]), 40), mp.nstr(mp.im(Y[r][m, n]), 40)] for n in range(3)] for m in range(3)] for r in RD}


def read(g):
    import determinant_law as DL, cusp_mixing as CM
    mp = DL.mp; mp.mp.dps = 40; z = lambda k: mp.exp(2j * mp.pi * (k % 5) / 5); f = lambda v: float(v); out = []
    M = lambda T: mp.matrix([[mp.mpc(*x) for x in row] for row in T]); n = mp.norm
    ratios = lambda Y: (lambda s: [f(s[1] / s[2]), f(s[0] / s[2])])(sorted(mp.svd_c(Y, compute_uv=False)))
    for x in COLS:
        for r in RD:
            for y in HS:
                P = {(i, j): M(g["%s,%s,%d,%d" % (x, y, i, j)][r]) for i in range(5) for j in range(5)}; A = P[0, 0]
                T = {k: z(-k[0] * k[1]) * v for k, v in P.items() if k != (0, 0)}; F = sum(T.values(), mp.zeros(3, 3))
                c = sum(mp.conj(A[a, b]) * F[a, b] for a in range(3) for b in range(3)) / n(A) ** 2
                row = max(n(P[0, j] - A) / n(A) for j in range(1, 5)); rest = sum((v for k, v in T.items() if k[0]), mp.zeros(3, 3))
                Y3 = {k: k * A + F / 6 for k in (0, 1, 2)}; Y2 = {k: k * A - F / 4 for k in (0, 1, 2)}
                V = {k: CM.U_of(A).H * CM.U_of(Y3[k]) for k in (0, 1)}; W2 = CM.U_of(A).H * CM.U_of(Y2[1])
                out.append(dict(x=x, reading=r, y=y, coefficient=[f(mp.re(c)), f(mp.im(c))], remainder=f(n(F - c * A) / n(F)), row0=f(row), others=f(n(rest) / n(F)),
                                diagonal={str(k): [f(abs(V[k][m, m])) for m in range(3)] for k in V}, off={str(k): [f(abs(V[k][0, 1])), f(abs(V[k][1, 2])), f(abs(V[k][0, 2]))] for k in V},
                                block2_over_block3={str(k): f(n(Y2[k]) / n(Y3[k])) for k in Y2}, up=ratios(A), three=ratios(Y3[1]), two=ratios(Y2[1]), up_against_two=[f(abs(W2[m, m])) for m in range(3)]))
    return out


if __name__ == "__main__":
    p = HERE / "couplings.json"
    if "--read" not in sys.argv:
        jobs = [(x, y, i, j) for x in COLS for y in HS for i in range(5) for j in range(5)]
        with cf.ProcessPoolExecutor(5) as ex: p.write_text(json.dumps(dict(ex.map(one, jobs, chunksize=2))) + "\n")
    R = read(json.loads(p.read_text())); (HERE / "cusp.json").write_text(json.dumps(R, indent=1) + "\n")
    for q in R:
        print("Re %s %-2s y = %.1f | F = %.5f%+.5fi of A, rest %.1e; row a = 0 from A %.1e, the other twenty %.1e | up-3 off-diagonals k=1 %s | least diagonal k=1 %.5f k=0 %.5f | 2 over 3: k=1 %.1e k=2 %.4f | ratios up %s 3 %s 2 %s" % (
            q["x"], q["reading"], q["y"], *q["coefficient"], q["remainder"], q["row0"], q["others"], ["%.1e" % v for v in q["off"]["1"]], min(q["diagonal"]["1"]), min(q["diagonal"]["0"]),
            q["block2_over_block3"]["1"], q["block2_over_block3"]["2"], *[["%.1e" % v for v in q[k]] for k in ("up", "three", "two")]))
