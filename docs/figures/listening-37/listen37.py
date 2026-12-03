"""Listening 37 (main, 2026-12-03; data-free): the full spectrum of B2015's six-move sum W on every orbit of B2017's
census at mod 27 and mod 81 with at most 1200 points.

The instrument is taken unchanged from the committed scripts, each function's source read by ast:
- `all_orbits` from B2025's census81.py;
- `six` from B2015's rate_law.py.

Per orbit, it writes:
- the size, the leaf k and a representative point, and whether the orbit holds (3, 3, 3). The orbit's points come
  from a breadth-first search under six()'s six moves from the census's representative, and their count is checked
  against the census's size (C0);
- W's symmetry and 6-regularity, and the multiplicity of 6;
- the largest eigenvalue below 6, with theta from 2 sqrt(5 + 4 cos theta) and its best rational multiple of pi with
  denominator dividing 2N;
- the smallest eigenvalue and the count at -6, and the largest non-trivial |eigenvalue| against 2 sqrt 5;
- a hash of the whole spectrum rounded to 1e-8, as the key for isospectral classes.
Writes listen37_run.json.
    python3 -B listen37.py"""
import ast, collections, hashlib, json, math, pathlib, time
from fractions import Fraction as Fr
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "frontier").is_dir() and (q / "GENESIS.md").is_file())


def function_from(glob, name):
    path = next(ROOT.glob(glob))
    tree = ast.parse(path.read_text())
    node = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == name)
    ns = {"np": np, "collections": collections}
    exec(compile(ast.Module(body=[node], type_ignores=[]), str(path), "exec"), ns)
    return ns[name], str(path.relative_to(ROOT))


all_orbits, SRC_CENSUS = function_from("frontier/B2025_*/verification/census81.py", "all_orbits")
six, SRC_SIX = function_from("frontier/B2015_*/verification/rate_law.py", "six")
RAM = 2 * math.sqrt(5)


def orbit_points(N, v):
    """the orbit of v under the six moves of B2015's six(), by breadth-first search; six() itself then checks closure"""
    mv = [lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N),
          lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]), lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0]),
          lambda v: (v[1], (v[1] * v[2] - v[0]) % N, v[2]), lambda v: ((v[0] * v[2] - v[1]) % N, v[0], v[2])]
    seen = {v}; todo = [v]
    while todo:
        nxt = []
        for u in todo:
            for m in mv:
                w = m(u)
                if w not in seen:
                    seen.add(w); nxt.append(w)
        todo = nxt
    return sorted(seen)
C2_TARGET = {27: 2 * math.sqrt(7), 81: 2 * math.sqrt(5 + 4 * math.cos(math.pi / 9))}


def main():
    out = {"note": "Listening 37: the full spectrum of the six-move sum on every census orbit at mod 27 and 81; data-free",
           "sources": [SRC_CENSUS, SRC_SIX], "cut": 1200, "levels": []}
    t0 = time.time()
    for N in (27, 81):
        orbs = all_orbits(N)          # sorted (size, leaf, representative) per orbit
        rows = []
        for size, k, v in orbs:
            if size > 1200:
                rows.append({"size": size, "left_out": True})
                continue
            pts = orbit_points(N, v)
            W, _ = six(N, pts)
            sym = bool((W == W.T).all()); reg = bool((W.sum(axis=0) == 6).all())
            ev = np.linalg.eigvalsh(W.astype(float))
            m6 = int(np.sum(np.abs(ev - 6) < 1e-8))
            below = ev[ev < 6 - 1e-8]
            l2 = float(below.max()) if len(below) else None
            theta = frac = fits = None
            if l2 is not None and l2 >= 2 - 1e-12:
                th = math.acos(max(-1.0, min(1.0, (l2 * l2 / 4 - 5) / 4))) / math.pi
                f = Fr(th).limit_denominator(2 * N)
                fits = bool(abs(float(f) - th) < 1e-9 and (2 * N) % f.denominator == 0)
                theta, frac = th, str(f)
            nontriv = np.abs(ev[np.abs(ev - 6) >= 1e-8])
            v0 = v
            key = hashlib.sha256(",".join("%.8f" % (round(float(x), 8) + 0.0) for x in ev).encode()).hexdigest()[:16]
            rows.append({"size": size, "bfs_size": len(pts), "leaf": k,
                         "point": list(v0), "holds_333": (3, 3, 3) in set(pts), "symmetric": sym, "six_regular": reg,
                         "mult_6": m6, "lambda2": l2, "theta_over_pi": theta, "theta_fraction": frac,
                         "theta_fits_2N": fits, "lambda_min": float(ev.min()),
                         "mult_minus6": int(np.sum(np.abs(ev + 6) < 1e-8)),
                         "max_nontrivial_abs": float(nontriv.max()) if len(nontriv) else None,
                         "ramanujan": bool(nontriv.max() <= RAM + 1e-9) if len(nontriv) else None,
                         "spectrum_key": key})
        c2 = [r for r in rows if r.get("holds_333")]
        lev = {"N": N, "orbits": len(orbs), "rows": rows,
               "C2": {"lambda2_333": c2[0]["lambda2"] if c2 else None, "target": C2_TARGET[N],
                      "difference": abs(c2[0]["lambda2"] - C2_TARGET[N]) if c2 else None}}
        out["levels"].append(lev)
        print("N", N, "orbits", len(orbs), "read", sum(1 for r in rows if not r.get("left_out")), "C2", lev["C2"],
              round(time.time() - t0), "s", flush=True)
    out["seconds"] = round(time.time() - t0)
    json.dump(out, open(HERE / "listen37_run.json", "w"), indent=1)
    print("written", out["seconds"], "s")


if __name__ == "__main__":
    main()
