"""B2032, after the run (post hoc: expectation W5 failed). Where do the two blocks' second-to-heaviest ratios settle? Column Re tau = 0.13,
heights 8, 12, 16, 20, high precision throughout; weight -3/2, with 0 and 1 beside it. Run: python3 tail.py (about two minutes, five processes)."""
import concurrent.futures as cf, json, pathlib, sys
from fractions import Fraction as Fr
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(next(HERE.parents[1].glob("B1945_*")) / "verification")); HS = (8.0, 12.0, 16.0, 20.0)


def one(job):
    import determinant_law as DL
    y, i, j = job; Y = DL.parts("0.13", y, Fr(i, 5), Fr(j, 5), "down")[2]; mp = DL.mp; mp.mp.dps = 75
    return job, {r: [[(mp.nstr(mp.re(Y[r][m, n]), 70), mp.nstr(mp.im(Y[r][m, n]), 70)) for n in range(3)] for m in range(3)] for r in ("S", "St")}


if __name__ == "__main__":
    # Y(w) = Y(-w) (B1953), so 12 points and the zero point suffice
    half = [(0, 0)] + [(i, j) for i in range(5) for j in range(5) if (i, j) > ((-i) % 5, (-j) % 5)]
    with cf.ProcessPoolExecutor(5) as ex: got = dict(ex.map(one, [(y, i, j) for y in HS for i, j in half]))
    import determinant_law as DL
    mp = DL.mp; mp.mp.dps = 70; M = lambda T: mp.matrix([[mp.mpc(*v) for v in row] for row in T]); z = lambda k: mp.exp(2j * mp.pi * (k % 5) / 5); out = []
    sv = lambda Y: sorted(mp.svd_c(Y, compute_uv=False), reverse=True)
    for r in ("S", "St"):
        for y in HS:
            A = M(got[y, 0, 0][r]); F = mp.zeros(3, 3)
            for i, j in half[1:]: F += 2 * z(-i * j) * M(got[y, i, j][r])
            line = dict(reading=r, y=y)
            for k in ("-3/2", "0", "1"):
                kap = mp.mpf(-3) / 2 if k == "-3/2" else mp.mpf(k); a, b = sv(kap * A + F / 6), sv(kap * A - F / 4)
                line[k] = [float(b[g] / a[g]) for g in range(3)]
            line["up"] = [mp.nstr(v / sv(A)[0], 5) for v in sv(A)[1:]]; out.append(line)
            print("%-2s y = %4.1f | the 2 over the 3, heaviest to lightest: weight -3/2 %s | 0 %s | 1 %s" % (r, y, *[["%.4g" % v for v in line[k]] for k in ("-3/2", "0", "1")]), flush=True)
    (HERE / "tail.json").write_text(json.dumps(out, indent=1) + "\n")
