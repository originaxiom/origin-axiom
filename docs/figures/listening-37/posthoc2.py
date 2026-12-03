"""Listening 37, post hoc 2 (see POSTHOC2.md): the move-preserving bijections between orbits that share a spectrum
across leaves; are they coordinatewise, by one function f, and is f a unit on the units and the identity elsewhere?
Writes posthoc2_run.json.
    python3 -B posthoc2.py"""
import json, math, pathlib, collections
import listen37 as L37

HERE = pathlib.Path(__file__).resolve().parent
run = json.loads((HERE / "listen37_run.json").read_text())


def moves(N):
    return [lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N),
            lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]), lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0]),
            lambda v: (v[1], (v[1] * v[2] - v[0]) % N, v[2]), lambda v: ((v[0] * v[2] - v[1]) % N, v[0], v[2])]


def action(N, v):
    pts = L37.orbit_points(N, v); mv = moves(N)
    return pts, {u: [m(u) for m in mv] for u in pts}


def bijections(A, B):
    pa, fa = A; pb, fb = B
    a0 = pa[0]; out = []
    for b0 in pb:
        phi = {a0: b0}; todo = [a0]; ok = True
        while todo and ok:
            nxt = []
            for u in todo:
                for j, w in enumerate(fa[u]):
                    t = fb[phi[u]][j]
                    if w in phi:
                        if phi[w] != t:
                            ok = False; break
                    else:
                        phi[w] = t; nxt.append(w)
                if not ok:
                    break
            todo = nxt
        if ok and len(phi) == len(pa) and len(set(phi.values())) == len(pa):
            out.append(phi)
    return out


def coordinatewise(phi):
    f = {}
    for u, w in phi.items():
        for i in range(3):
            if f.setdefault(u[i], w[i]) != w[i]:
                return None
    return f


def unit_form(f, N):
    """the unit u if f(x) = u x on the units in f's domain and f(x) = x on the non-units; else None"""
    us = set()
    for x, y in f.items():
        if math.gcd(x, N) == 1:
            us.add(y * pow(x, -1, N) % N)
        elif y != x:
            return None
    return sorted(us)[0] if len(us) == 1 else (None if us else "no unit in domain")


out = {"note": "Listening 37 post hoc 2; data-free", "levels": []}
for lev in run["levels"]:
    N = lev["N"]
    cls = collections.defaultdict(list)
    for r in lev["rows"]:
        if not r.get("left_out"):
            cls[r["spectrum_key"]].append(r)
    rows = []
    for key, v in cls.items():
        if len({r["leaf"] for r in v}) < 2:
            continue
        A0 = action(N, tuple(v[0]["point"]))
        n_cw = n_unit = 0; units = collections.Counter(); examples = []
        for r in v[1:]:
            phis = bijections(A0, action(N, tuple(r["point"])))
            cws = [f for f in (coordinatewise(p) for p in phis) if f is not None]
            if cws:
                n_cw += 1
                forms = [unit_form(f, N) for f in cws]
                good = [u for u in forms if u is not None]
                if good:
                    n_unit += 1; units[str(good[0])] += 1
                elif len(examples) < 2:
                    f = cws[0]; examples.append({"leaf": r["leaf"], "f_sample": sorted(f.items())[:12]})
        rows.append({"size": v[0]["size"], "orbits": len(v), "leaves": sorted({r["leaf"] for r in v}),
                     "compared": len(v) - 1, "coordinatewise": n_cw, "unit_on_units_identity_else": n_unit,
                     "units": dict(units), "non_unit_form_examples": examples})
        print(N, {k: rows[-1][k] for k in ("size", "orbits", "compared", "coordinatewise", "unit_on_units_identity_else", "units")}, flush=True)
    out["levels"].append({"N": N, "classes": rows})
json.dump(out, open(HERE / "posthoc2_run.json", "w"), indent=1, default=str)
