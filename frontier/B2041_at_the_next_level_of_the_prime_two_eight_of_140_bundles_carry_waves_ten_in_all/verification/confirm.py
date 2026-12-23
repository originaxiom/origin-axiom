"""B2041: the level-4 waves at a second setting (higher, finer, more modes), with four bundles that carried none as controls."""
import json, os, sys, numpy as np
from multiprocessing import Pool
import level4 as L
def job(x):
    from dirac import smallest
    f, i, F, E, Y, cut = x; Rr = {k: np.kron(F[k], E[k]) for k in ("a", "b")}; s = smallest(Rr, 0., cut, Y, 13, 42, 5); return f, i, len(Rr["a"]), Y, cut, [float(v) for v in s]
if __name__ == "__main__":
    import table as T
    n, irr = L.irreps(); o = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "level4.json")))
    hit = [(x["family"], x["irrep"]) for x in o if x["zero modes"]]; ctl = [(x["family"], x["irrep"]) for x in sorted(o, key=lambda x: min(x["s"])) if not x["zero modes"]][:2] + [("3", 19), ("2", 8)]
    cut0 = {1: 16., 2: 15., 10: 11., 15: 11.}; J = []
    for f, i in hit + ctl:
        d = len(T.FAM[f]["a"])*len(irr[i][0]["a"]); J.append((f, i, T.FAM[f], irr[i][0], .69, cut0.get(d, 11.)+1.5))
    with Pool(4) as p:
        for f, i, d, Y, cut, s in p.imap(job, J, chunksize=1):
            old = next(min(x["s"]) for x in o if (x["family"], x["irrep"]) == (f, i)); tag = "wave" if (f, i) in hit else "control"
            print("%-7s family %-3s x no. %2d rank %2d | first setting smallest %.1e | second (Y %.2f, cut %.1f): %s" % (tag, f, i, d, old, Y, cut, " ".join("%.1e" % v for v in s)), flush=True)
