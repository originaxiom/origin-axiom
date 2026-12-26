"""P-864: the table of the canonical end and its lower edge (2026-12-26; data-free).

    python3 the_table_and_its_edge.py

(a) the table refuses a point below the unit circle or beside the strip.
(b) every point (a key "tau" with two numbers) that a kept JSON of the arcs from B1927 on holds: how many lie below the circle.
(c) the table beside B1667's instrument at points near the circle that are not in it."""
import json, math, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import canon_readout as CR
ROOT = CR.ROOT


def refuses(t):
    try: CR.canon(t)
    except ValueError: return True
    return False


def points(o):
    if isinstance(o, dict):
        v = o.get("tau")
        if isinstance(v, list) and len(v) == 2 and all(isinstance(q, (int, float)) for q in v): yield tuple(v)
        o = list(o.values())
    if isinstance(o, list):
        for q in o: yield from points(q)


def sweep():
    n, files, below, least = 0, 0, [], 9.0
    for d in sorted((ROOT / "frontier").glob("B*_*")):
        num = d.name[1:].split("_")[0]
        if not num.isdigit() or int(num) < 1927: continue
        for f in sorted(d.rglob("*.json")):
            try: P = list(points(json.loads(f.read_text())))
            except (ValueError, UnicodeDecodeError): continue
            if not P: continue
            files += 1; n += len(P); least = min(least, min(math.hypot(*q) for q in P))
            below += [(d.name.split("_")[0], q) for q in P if math.hypot(*q) < 1 - 1e-9]
    return n, files, below, least


NEAR = [(0.0, 1.01), (0.05, 1.005), (0.1, 1.0), (0.2, 0.985), (0.25, 0.98), (0.3, 0.96), (0.4, 0.925), (0.45, 0.9)]


def near(step=0.05):
    import importlib.util; sp = importlib.util.spec_from_file_location("b1927_grid", HERE / "grid.py"); G = importlib.util.module_from_spec(sp); sp.loader.exec_module(G)   # by its own name: other arcs have a grid.py
    B = json.loads((HERE / "grid.json").read_text())["grid"]; out = []
    for x, y in NEAR:
        s = min((p for p in B if "c" in p), key=lambda p: math.hypot(p["tau"][0] - x, p["tau"][1] - y))
        c, res = G.CC.newton_walk(complex(*s["tau"]), complex(*s["c"]), complex(x, y))
        lm, l2 = G.ends(complex(x, y), c); T = CR.canon(complex(x, y))
        out.append((x, y, T["L_max"] - lm, T["L_2"] - l2)); print("  %.2f + %.3f i: the table less the instrument %+.1e (maximal) %+.1e (length two)" % out[-1], flush=True)
    return out


if __name__ == "__main__":
    P = [0.9j, 0.3 + 0.953j, -1 / (0.13 + 1.7j), 0.7 + 1.2j]
    print("(a) refused:", [refuses(t) for t in P], "; taken: ", [not refuses(t) for t in (1j, 0.5 + 0.8660254037844387j, 0.13 + 1.7j)])
    n, files, below, least = sweep()
    print("(b) %d points in %d files of the arcs from B1927 on; below the unit circle: %d; the least modulus %.6f" % (n, files, len(below), least))
    print("(c) near the circle:"); o = near()
    print("    greatest difference: %.1e (maximal), %.1e (length two)" % (max(abs(q[2]) for q in o), max(abs(q[3]) for q in o)))
