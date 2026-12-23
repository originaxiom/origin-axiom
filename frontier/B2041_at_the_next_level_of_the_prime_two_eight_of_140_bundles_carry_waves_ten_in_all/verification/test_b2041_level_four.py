"""B2041's lock: the group recomputed; the census, the second setting and the kinds read from the committed runs."""
import importlib.util, json, math, pathlib, re
from fractions import Fraction as Fr
HERE = pathlib.Path(__file__).resolve().parent


def _level4():
    s = importlib.util.spec_from_file_location("b2041_level4", HERE / "level4.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


def test_the_group_and_its_twenty_representations():
    n, irr = _level4().irreps(); dims = sorted(len(e["a"]) for e, _ in irr)
    assert n == 320 and dims == [1]*4+[2]*4+[5]*12 and sum(d*d for d in dims) == 320


def test_the_census():
    o = json.loads((HERE / "level4.json").read_text()); hit = {(x["family"], x["irrep"]): x["zero modes"] for x in o if x["zero modes"]}
    assert len(o) == 140 and hit == {("1", 1): 2, ("2", 0): 1, ("2\'\'", 2): 1, ("2\'", 3): 1, ("2", 9): 1, ("2\'\'", 15): 1, ("2\'", 18): 1, ("3", 13): 2}
    assert max(min(x["s"]) for x in o if x["zero modes"]) < 1e-4 and min(min(x["s"]) for x in o if not x["zero modes"]) > .3


def test_the_second_setting():
    w = c = 0
    for l in (HERE / "confirm_run.txt").read_text().splitlines():
        m = re.match(r"(wave|control) .*first setting smallest ([0-9.e+-]+) \| second .*?: ([0-9.e+-]+)", l)
        if not m: continue
        a, b = float(m[2]), float(m[3])
        if m[1] == "wave": w += 1; assert b < 5e-5 and b < a
        else: c += 1; assert b > .25
    assert (w, c) == (8, 4)


def _lattice(f, i, top=260):
    """the norms of the frequencies a bundle's cusp admits: a zero is read only where the lattice has a point"""
    import numpy as np
    L = _level4(); import dirac as D, table as T
    _, irr = L.irreps(); R = {k: np.kron(T.FAM[f][k], irr[i][0][k]).astype(complex) for k in ("a", "b")}; R["A"], R["B"] = np.linalg.inv(R["a"]), np.linalg.inv(R["b"])
    Lm = D.value(D.LONG, R); sy = int(np.sign(D.LSH.imag)); _, V = np.linalg.eig(R["a"]+.314159*Lm); Vi = np.linalg.inv(V)
    tm, tl = (np.angle(np.diag(Vi@X@V))/(2*np.pi) for X in (R["a"], Lm)); out = set()
    for j in range(len(tm)):
        for m in range(-12, 13):
            for n in range(-12, 13):
                x, y = 6*(m+tm[j]), n+.5+sy*tl[j]; N = Fr(round(4*(x*x+3*y*y)), 4)
                if 0 < N <= top: out.add(N)
    return out


def _weights(name):
    d = json.loads((HERE / name).read_text()); out = {}
    for r in d["rows"]:
        v = r["c"][0]**2+r["c"][1]**2
        if r["differs"] < 1e-3*max(1., v**.5): out.setdefault(Fr(r["norm"]), []).append((r["part"], v))      # the two heights agree, relative to the size
    return out


def test_the_rank_two_pair_sits_on_squares():
    W = _weights("digits_2pp_2.json"); ratio = {}
    for n, rows in W.items():
        for part, v in rows:
            if v < 1e-6 or n > Fr(1849, 4): continue
            m = 4*n; assert m.denominator == 1 and math.isqrt(m.numerator)**2 == m.numerator, n
            ratio.setdefault(part, []).append(v/float(m))
    assert len(ratio) == 2 and all(len(r) >= 5 and max(r)-min(r) < 1e-4*min(r) for r in ratio.values())


def test_one_rank_ten_wave_has_the_twelfth_roots_pattern():
    W = _weights("digits_2_9.json"); tot = {n: sum(v for _, v in rows) for n, rows in W.items()}
    has = sorted(int(n) for n, v in tot.items() if v > 1e-6 and n < 200)
    assert has == [1, 13, 25, 37, 49, 61, 73, 97, 109, 157, 169, 181, 193]
    S = _lattice("2", 9); assert all(Fr(p) in S and tot.get(Fr(p), 0) < 1e-6 for p in (7, 19, 31, 43, 67, 79))


def test_another_rank_ten_wave_has_the_opposite_pattern():
    W = _weights("digits_2pp_15.json"); tot = {n: sum(v for _, v in rows) for n, rows in W.items()}
    seven = [7, 19, 31, 43, 67, 79, 103, 127, 139, 151, 163, 199, 211, 223]; one = [13, 109, 181, 193]
    S = _lattice("2\'\'", 15); assert all(tot.get(Fr(p, 4), 0) > .5 for p in seven) and all(Fr(p, 4) in S and tot.get(Fr(p, 4), 0) < 1e-6 for p in one)
    assert all(abs(tot[Fr(p, 4)]-tot[Fr(7, 4)]) < 1e-3*tot[Fr(7, 4)] for p in (31, 79, 103, 151, 199))
