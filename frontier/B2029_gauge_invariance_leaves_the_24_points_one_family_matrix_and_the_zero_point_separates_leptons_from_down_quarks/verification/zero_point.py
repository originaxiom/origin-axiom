"""B2029 (data-free). The gauge-invariant part of B1953's operator, and the coupling at the zero point. See EXPECTATIONS_HASHED.md.
W = C^5 = 3 + 2 under the parity P; G = S(U(3) x U(2)) its centraliser in SU(5) (B1951). For any O = sum_w y(w) (x) D(w) over the
24 points, tr_3 D(w) = 1/2 and tr_2 D(w) = -1/2, so the G-average of O is (F/6) (x) P3 - (F/4) (x) P2 with F = sum y(w).
Run: python3 zero_point.py          (six frames in four processes, about four minutes; writes zero_point.json)"""
import concurrent.futures as cf, json, math, pathlib, sys
from fractions import Fraction as Fr
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "B1953_frame_cs_down_coupling_is_the_symbol_of_one_covariant_operator_on_families_times_the_weil_space" / "verification"))
import weyl_operator as W
RD = ("S", "St")
P3, P2 = W.VE @ W.VE.conj().T, W.VO @ W.VO.conj().T
ptr = lambda O, Q: np.einsum("ixjy,yx->ij", O.reshape(3, 5, 3, 5), Q)
nrm = np.linalg.norm
rat = lambda M: (lambda s: s / s[0])(np.linalg.svd(M, compute_uv=False))


def image(job):
    """the 24 couplings and the exact zero-point coupling at tau, tau + 1 or -1/tau (the end carried by its law, B1927)"""
    k, g = job; tx, ty = W.BASES[k]; mp = W.mp; end = None; X, Y = tx, ty
    if g == "T": X = mp.nstr(mp.mpf(tx) + 1, 30)
    if g == "S":
        s = -1 / mp.mpc(mp.mpf(tx), ty); tf = complex(float(tx), ty)
        X, Y, end = mp.nstr(s.real, 40), float(s.imag), W.CR.canon(tf)["L_2"] + math.log(abs(tf))
    fr = W.frame(X, Y, "down", end=end); tab = W.CR.canon
    if end is not None: W.CR.canon = lambda z, e=end: {"L_2": e}
    try: z = W.DL.parts(X, Y, Fr(0), Fr(0), "down")[2]
    finally: W.CR.canon = tab
    return job, fr, {r: W.qn(z[r]) for r in RD}


def blocks(fr, z, r, weight):
    F = sum(W.psi(-a * b) * fr[r][a, b] for a, b in W.PTS)
    return weight * z[r] + F / 6, weight * z[r] - F / 4


def main():
    jobs = [(k, g) for k in range(len(W.BASES)) for g in "tTS"]
    with cf.ProcessPoolExecutor(4) as ex: got = {j: (f, z) for j, f, z in ex.map(image, jobs)}
    out = {"X1": [], "X2": [], "X3": [], "X4": [], "X5": [], "ratios": []}
    for k, (tx, ty) in enumerate(W.BASES):
        f0, z0 = got[k, "t"]; lab = "%s + %si" % (tx, ty)
        for r in RD:
            O = W.O(f0[r]); Y3, Y2 = ptr(O, P3) / 3, ptr(O, P2) / 2
            share = nrm(np.kron(Y3, P3) + np.kron(Y2, P2)) ** 2 / nrm(O) ** 2
            out["X1"].append([lab, r, float(nrm(Y2 + 1.5 * Y3) / nrm(Y3)), float(share)])
            for g in "TS":
                f1, z1 = got[k, g]; w = W.law(f0[r], f1[r], g)
                Z = w["UL"] @ z0[r] @ w["UR"].conj().T; c = np.vdot(Z, z1[r]) / np.vdot(Z, Z)
                out["X2"].append([lab, r, g, float(nrm(z1[r] - c * Z) / nrm(z1[r])), float(abs(c) / w["modulus"][0] - 1)])
                ref = w["phi"][(0, 1)] / (W.psi(0) if g == "T" else W.psi(0))        # the table's constant: zeta^(-a^2), zeta^(2ab) are 1 at (0, 1)
                out["X4"].append([lab, r, g, float(abs(c / abs(c) / ref - 1))])
            for name, weight in (("X3", 1), ("X5", 2)):
                B = {g: blocks(*got[k, g], r, weight) for g in "tTS"}
                dev = max(float(abs(rat(B[g][i]) - rat(B["t"][i])).max()) for g in "TS" for i in (0, 1))
                out[name].append([lab, r, dev, float(abs(rat(B["t"][0]) - rat(B["t"][1])).max())])
            B = blocks(f0, z0, r, 1); out["ratios"].append([lab, r, *[[float(x) for x in rat(M)] for M in (B[0], B[1], z0[r])]])
    worst = {"X1": max(x[2] for x in out["X1"]), "X2": max(x[3] for x in out["X2"]), "X2 modulus": max(abs(x[4]) for x in out["X2"]),
             "X3": max(x[2] for x in out["X3"]), "X3 blocks differ by at least": min(x[3] for x in out["X3"]),
             "X4": max(x[3] for x in out["X4"]), "X5": max(x[2] for x in out["X5"])}
    out["worst"] = worst; (HERE / "zero_point.json").write_text(json.dumps(out, indent=1) + "\n")
    for k, v in worst.items(): print(k, "%.2e" % v)
    print("invariant share of |O|^2:", [round(x[3], 4) for x in out["X1"]])
    for x in out["ratios"]: print(x[0], x[1], "| the 3:", np.round(x[2], 6).tolist(), "| the 2:", np.round(x[3], 6).tolist(), "| zero point:", np.round(x[4], 6).tolist())


if __name__ == "__main__": main()
