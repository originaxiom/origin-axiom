"""B2030 (data-free). For which placement of the Higgs's zero, c q_H w, does a sector close at level 5? See EXPECTATIONS_HASHED.md.
The coupling in the unitary frame of the Higgs's flat twist is frame C's at charges q' = q - c q_H / 2 (B1962). For each case: the
pointwise law under T and S (B1953's solver), the phase of T^5 by row (it does not depend on phases put on the points), and
whether any phases t(w) on the 24 points make sum t(w) Y(w) (x) D(w) covariant (a coboundary test).
Run: python3 placement.py       (54 frames in five processes, a few minutes; writes placement.json)"""
import cmath, concurrent.futures as cf, json, math, pathlib, sys
from fractions import Fraction as Fr
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(next(HERE.parents[1].glob("B1953_*")) / "verification"))
import weyl_operator as W
Q = {"up": (1, -4, 3), "down": (1, 2, -3), "lep": (-3, 6, -3)}
CASES = [(s, c) for s in Q for c in (0, 2, 4)]
shifted = lambda s, c: (Q[s][0] - c * Q[s][2] // 2, Q[s][1] - c * Q[s][2] // 2)
Eprime = lambda s, c: sum(q * q for q in shifted(s, c)) % 5
tau0 = lambda k: complex(float(W.BASES[k][0]), W.BASES[k][1])


def image(job):
    s, c, k, g = job; B = W.DL.FM.B; mp = W.mp; tx, ty = W.BASES[k]; end = None; X, Y = tx, ty
    B.SIXY["qL"], B.SIXY["qR"] = shifted(s, c); B.SECTORS["case"] = ("qL", "qR")
    if g == "T": X = mp.nstr(mp.mpf(tx) + 1, 30)
    if g == "S":
        z = -1 / mp.mpc(mp.mpf(tx), ty); X, Y, end = mp.nstr(z.real, 40), float(z.imag), W.CR.canon(tau0(k))["L_2"] + math.log(abs(tau0(k)))
    return job, W.frame(X, Y, "case", end=end)


def law(Y0, Y1, g):
    w = W.law(Y0, Y1, g)
    def dev(f):
        Z = {p: w["UL"] @ Y0[f(*p)] @ w["UR"].conj().T for p in W.PTS}
        return max(np.abs(Y1[p] - np.vdot(Z[p], Y1[p]) / np.vdot(Z[p], Z[p]) * Z[p]).max() / np.abs(Y1[p]).max() for p in W.PTS)
    return w["phi"], min(W.TRANS[g], key=dev), w["residual"]


turns = lambda x: abs(cmath.phase(x)) / (2 * math.pi)


def table_error(phi):
    """least worst error, in turns, of phi(g, w) = k_g t(w) / t(w g) over all phases t on the points and constants k"""
    (pT, tT), (pS, tS) = phi["T"], phi["S"]; fix = [w for w in W.PTS if tT(*w) == w]; kT = pT[fix[0]]; flat = max(turns(pT[w] / kT) for w in fix)
    w, loop, best = (0, 1), 1, 9.0
    for _ in range(4): loop *= pS[w]; w = tS(*w)
    for m in range(4):
        kS = cmath.exp(1j * (cmath.phase(loop) + 2 * math.pi * m) / 4); t = {(0, 1): 1}; todo = [(0, 1)]
        while todo:
            w = todo.pop()
            for p, k, tr in ((pT, kT, tT), (pS, kS, tS)):
                v = tr(*w)
                if v not in t: t[v] = k * t[w] / p[w]; todo.append(v)
        best = min(best, max(turns(p[w] * t[tr(*w)] / (k * t[w])) for w in W.PTS for p, k, tr in ((pT, kT, tT), (pS, kS, tS))))
    return max(flat, best)


def t5_rows(phi):
    """the phase of T^5 at each row, in fifths of a turn over the row a = 0"""
    p, tr = phi["T"]; out = {}
    for w0 in W.PTS:
        x, w = 1, w0
        for _ in range(5): x *= p[w]; w = tr(*w)
        out.setdefault(w0[0], []).append(x)
    ref = out[0][0]; k = {a: [5 * cmath.phase(x / ref) / (2 * math.pi) for x in v] for a, v in out.items()}
    return [int(round(k[a][0])) % 5 for a in range(5)], max(abs(x - round(x)) for v in k.values() for x in v), all(len({int(round(x)) % 5 for x in v}) == 1 for v in k.values())


def main():
    jobs = [(s, c, k, g) for s, c in CASES for k in range(2) for g in "tTS"]
    with cf.ProcessPoolExecutor(5) as ex: got = dict(ex.map(image, jobs))
    zero = {k: W.DL.parts(*W.BASES[k], Fr(0), Fr(0), "up")[2] for k in range(2)}; rows = []
    for s, c in CASES:
        for k in range(2):
            for r in ("S", "St"):
                phi, res = {}, 0.0
                for g in "TS":
                    p, tr, e = law(got[s, c, k, "t"][r], got[s, c, k, g][r], g); phi[g] = (p, tr); res = max(res, e)
                t5, off, one = t5_rows(phi); A = W.qn(zero[k][r]); d = 0.0
                for w in W.PTS:
                    Y = got[s, c, k, "t"][r][w]; x = np.vdot(A, Y) / np.vdot(A, A); d = max(d, float(np.linalg.norm(Y - x * A) / np.linalg.norm(Y)), abs(abs(x) - 1))
                rows.append(dict(sector=s, c=c, base=k, reading=r, charges=shifted(s, c), E=Eprime(s, c), law_residual=float(res), t5=t5, t5_off=float(off), t5_one_per_row=one,
                                 table_error=float(table_error(phi)), distance_to_the_zero_point=float(d)))
    (HERE / "placement.json").write_text(json.dumps(rows, indent=1) + "\n")
    for s, c in CASES:
        R = [x for x in rows if (x["sector"], x["c"]) == (s, c)]
        print("%-4s c = %d charges %-9s E' = %d | T^5 by row %s (E'(5a)^2: %s) | law %.0e | phase table error %.1e to %.1e turns | distance to the zero point %.1e to %.1e" % (
            s, c, shifted(s, c), Eprime(s, c), sorted({tuple(x["t5"]) for x in R}), [Eprime(s, c) * a * a % 5 for a in range(5)], max(x["law_residual"] for x in R),
            min(x["table_error"] for x in R), max(x["table_error"] for x in R), min(x["distance_to_the_zero_point"] for x in R), max(x["distance_to_the_zero_point"] for x in R)))


if __name__ == "__main__": main()
