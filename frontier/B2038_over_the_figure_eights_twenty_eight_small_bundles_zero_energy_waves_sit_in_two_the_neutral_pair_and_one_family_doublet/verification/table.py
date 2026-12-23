"""B2038: where does the figure-eight let a zero-energy spinor wave sit? The Dirac operator with values in each irreducible flat bundle through D_5 x 2T, the reductions of its
holonomy at the primes 2 and sqrt(-3) of Z[w] (28 irreducibles; both spin structures are included, since the sign of the meridian factors through D_5). Collocation from B2035's
dirac.py: a zero mode shows as a singular value of 1e-6 or less that falls when the cut grows; everything else stays of order one. No data, no choice of bundle.
Run: python3 table.py  (writes table.json)"""
import glob, json, os, sys
import numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(glob.glob(os.path.join(HERE, "..", "..", "B2035_*"))[0], "verification"))
from dirac import A_, B_, _inv, _mm, smallest, value                    # noqa: E402
W = np.exp(2j*np.pi/3); ONE = {"a": np.eye(1, dtype=complex), "b": np.eye(1, dtype=complex)}


def relators(L=6):                                                       # pairs of words with equal matrices: every representation used must respect them
    one = ((1, 0), (0, 0), (0, 0), (1, 0)); S, Fr, out = {one: ""}, [one], []
    for _ in range(L):
        N = []
        for g in Fr:
            for h, c in ((A_, "a"), (_inv(A_), "A"), (B_, "b"), (_inv(B_), "B")):
                if S[g] and S[g][-1] == c.swapcase(): continue
                k, w = _mm(g, h), S[g]+c
                if k in S: out += [(S[k], w)] if S[k] != w else []
                else: S[k] = w; N.append(k)
        Fr = N
    return out


REL = relators()


def holds(R): R = {**R, "A": np.linalg.inv(R["a"]), "B": np.linalg.inv(R["b"])}; return all(np.allclose(value(x, R), value(y, R)) for x, y in REL)


def dihedral(k): z = np.exp(2j*np.pi*k/5); return {"a": np.array([[0, 1], [1, 0]], complex), "b": np.array([[0, z], [1/z, 0]])}


def tetrahedral():                                                       # 2T in SU(2): the pair of order-3 elements that satisfies the group's relations
    q = lambda a, b, c, d: np.array([[a+1j*b, c+1j*d], [-c+1j*d, a-1j*b]]); el = [q(x, y, z, t) for x in (.5, -.5) for y in (.5, -.5) for z in (.5, -.5) for t in (.5, -.5)]; three = [e for e in el if abs(np.trace(e)+1) < 1e-9]
    return next({"a": three[0], "b": e} for e in three if not np.allclose(e, three[0]) and holds({"a": three[0], "b": e}))


def scale(R, c): return {k: c*v for k, v in R.items()}


def times(R, S): return {k: np.kron(R[k], S[k]) for k in ("a", "b")}


def adjoint(R):
    s = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]; return {k: np.array([[np.trace(p@M@q@np.linalg.inv(M))/2 for q in s] for p in s]) for k, M in R.items()}


T2 = tetrahedral(); FAM = {"1": ONE, "1'": scale(ONE, W), "1''": scale(ONE, W*W), "2": T2, "2'": scale(T2, W), "2''": scale(T2, W*W), "3": adjoint(T2)}; FIV = {"1": ONE, "sign": scale(ONE, -1), "2a": dihedral(1), "2b": dihedral(2)}


def job(x): f, g, cut, Y, nx, ny = x; return f, g, cut, Y, [float(s) for s in smallest(times(FAM[f], FIV[g]), 0., cut, Y, nx, ny)]


if __name__ == "__main__":
    assert all(holds(times(FAM[f], FIV[g])) for f in FAM for g in FIV); dim = lambda f, g: len(FAM[f]["a"])*len(FIV[g]["a"])
    with Pool(6) as p:
        A = p.map(job, [(f, g, {1: 18., 2: 16., 3: 14., 4: 13., 6: 11.}[dim(f, g)], .74, 12, 40) for f in FAM for g in FIV], chunksize=1); hits = [(f, g) for f, g, c, Y, s in A if s[0] < 1e-3]
        C = p.map(job, [(f, g, 24., Y, 16, 56) for f, g in hits for Y in (.70, .78)], chunksize=1)
    out = {"relations checked": len(REL), "bundles": [{"family side (2T)": f, "five side (D_5)": g, "rank": dim(f, g), "cut": c, "smallest singular values": s, "zero modes": int(sum(x < 1e-3 for x in s))} for f, g, c, Y, s in A],
           "again, finer": [{"family side (2T)": f, "five side (D_5)": g, "cut": c, "height": Y, "smallest singular values": s} for f, g, c, Y, s in C]}
    for r in out["bundles"]: print("%-4s x %-4s rank %d | %s%s" % (r["family side (2T)"], r["five side (D_5)"], r["rank"], " ".join("%.1e" % x for x in r["smallest singular values"]), "  <- %d" % r["zero modes"] if r["zero modes"] else ""))
    for r in out["again, finer"]: print("finer: %-4s x %-4s height %.2f | %s" % (r["family side (2T)"], r["five side (D_5)"], r["height"], " ".join("%.1e" % x for x in r["smallest singular values"])))
    s, ks, x = smallest(scale(T2, -1), 0., 26., .72, 18, 62, 3, vector=True); i, L = 0, []
    for j, k in enumerate(ks):
        c = x[i:i+len(k)]*np.exp(np.abs(k)*.72); i += len(k); L += [(round(float(abs(a)/(np.pi/3)), 6), j, a/(np.pi/3), abs(b)) for a, b in zip(k, c)]
    L.sort(key=lambda r: r[:2]); c1 = L[0][3]; out["the second wave's coefficients"] = [{"norm of k / (pi/3)": round(r[0]**2, 4), "k / (pi/3)": [round(float(r[2].real), 4), round(float(r[2].imag), 4)], "size squared over the first": round(float((r[3]/c1)**2), 5)} for r in L if r[0] < 7.2 and r[1] == 0]
    print("the second wave, first component:", [(r["norm of k / (pi/3)"], r["size squared over the first"]) for r in out["the second wave's coefficients"]]); json.dump(out, open(os.path.join(HERE, "table.json"), "w"), indent=1)
