"""B2033 (data-free). The powers of the mass ratios and angles from the charges of tau -> tau + 1. See EXPECTATIONS_HASHED.md.
Run: python3 powers.py     (75 couplings in five processes, about two minutes; writes powers.json)"""
import cmath, concurrent.futures as cf, json, math, pathlib, sys
from fractions import Fraction as Fr
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "GENESIS.md").is_file())
for a in ("B1945_*", "B1953_*"): sys.path.insert(0, str(next((ROOT / "frontier").glob(a)) / "verification"))
HALF = [(0, 0)] + [(i, j) for i in range(5) for j in range(5) if (i, j) > ((-i) % 5, (-j) % 5)]        # Y(w) = Y(-w), B1953
COL, HS, RD = "0.31", (12.0, 16.0), ("S", "St")


def one(job):
    import determinant_law as DL
    x, y, i, j = job; Y = DL.parts(x, y, Fr(i, 5), Fr(j, 5), "down")[2]; mp = DL.mp; mp.mp.dps = 75
    return job, {r: [[(mp.nstr(mp.re(Y[r][m, n]), 65), mp.nstr(mp.im(Y[r][m, n]), 65)) for n in range(3)] for m in range(3)] for r in RD}


def charges(got):
    """eigenphases of U_L and U_R of B1953's law for T, in turns over the state that is heavy at height 1.7, folded to [0, 1/2]"""
    import weyl_operator as W
    out = {}
    for r in RD:
        Y = [np.zeros((5, 5, 3, 3), complex) for _ in range(2)]
        for k, x in enumerate((COL, "1.31")):
            for i, j in HALF[1:]:
                v = np.array([[complex(float(a), float(b)) for a, b in row] for row in got[x, 1.7, i, j][r]]); Y[k][i, j] = v; Y[k][-i % 5, -j % 5] = v
        L = W.law(Y[0], Y[1], "T"); u, s, vh = np.linalg.svd(np.array([[complex(float(a), float(b)) for a, b in row] for row in got[COL, 1.7, 0, 0][r]])); out[r] = dict(residual=float(L["residual"]))
        for side, heavy in (("UL", u[:, 0]), ("UR", vh[0].conj())):
            e, V = np.linalg.eig(L[side]); k = int(np.argmax(abs(V.conj().T @ heavy))); t = [(cmath.phase(x / e[k]) / (2 * math.pi)) % 1 for x in e]
            out[r][side] = sorted(min(v, 1 - v) for v in t)
    return out


def main():
    jobs = [(COL, y, i, j) for y in HS for i, j in HALF] + [(x, 1.7, i, j) for x in (COL, "1.31") for i, j in HALF]
    with cf.ProcessPoolExecutor(5) as ex: got = dict(ex.map(one, jobs))
    import determinant_law as DL, cusp_mixing as CM
    mp = DL.mp; mp.mp.dps = 65; M = lambda T: mp.matrix([[mp.mpc(*v) for v in row] for row in T]); z = lambda k: mp.exp(2j * mp.pi * (k % 5) / 5)
    sv = lambda Y: sorted(mp.svd_c(Y, compute_uv=False)); out = dict(charges=charges(got), powers={})
    for r in RD:
        val = {}
        for y in HS:
            A = M(got[COL, y, 0, 0][r]); F = mp.zeros(3, 3)
            for i, j in HALF[1:]: F += 2 * z(-i * j) * M(got[COL, y, i, j][r])
            q = {}
            for name, Y in [("up", A), ("the 2, -3/2", -mp.mpf(3) / 2 * A - F / 4)] + [("the 3, %s" % n, k * A + F / 6) for n, k in (("-3/2", -mp.mpf(3) / 2), ("0", 0), ("1", 1))]:
                s = sv(Y); q[name + ": 2/3"], q[name + ": 1/2"] = s[1] / s[2], s[0] / s[1]
                if name.startswith("the 3"):
                    V = CM.U_of(A).H * CM.U_of(Y); q[name + ": V23"], q[name + ": V12"], q[name + ": V13"] = abs(V[1, 2]), abs(V[0, 1]), abs(V[0, 2])
            val[y] = q
        out["powers"][r] = {k: [float(mp.log(val[HS[0]][k] / val[HS[1]][k]) / (2 * mp.pi * (HS[1] - HS[0]))), float(val[HS[1]][k])] for k in val[HS[0]]}
    (HERE / "powers.json").write_text(json.dumps(out, indent=1) + "\n")
    for r in RD:
        c = out["charges"][r]; print(r, "law residual %.0e | charges left %s right %s" % (c["residual"], *[[round(v, 9) for v in c[s]] for s in ("UL", "UR")]))
        for k, (p, v) in out["powers"][r].items(): print("   %-18s power %.4f   (value at height 16: %.2e)" % (k, p, v))


if __name__ == "__main__": main()
