"""B2037's lock: the closed form recomputed; the two other routes and the traces read against it."""
import json, math, pathlib
HERE = pathlib.Path(__file__).resolve().parent; F = json.loads((HERE / "flow.json").read_text()); T = json.loads((HERE / "turn.json").read_text()); C = 3*math.gamma(1/3)**6/(8*2**(2/3)*math.pi**3)


def test_the_closed_form_and_the_direct_flux():
    p = math.gamma(1/3)**6/((2*math.pi)**2*4**(1/3)); g3 = math.gamma(1/3)**18/(2*math.pi)**6; assert abs(4*p**3-g3) < 1e-9*g3 and abs(3*p/(2*math.pi)-C) < 1e-12      # p(1/2) is the root of 4 p^3 = g3
    assert abs(F["flow x volume, direct"]-C) < 1e-9 and F["largest net flux out of a tetrahedron"] < 1e-12 and abs(F["norm, grid 36 x 124 and 72 x 248"][1]-F["norm, closed form"]) < 3e-5
    a = F["flux through the fibre, by hand"]; assert abs(a["1"]+a["-1"]) < 1e-12 and a["1"] > .7


def test_a_solver_without_theta_series_agrees():
    assert abs(T["extrapolated to zero"]-T["flow, closed form"]) < 1e-6; c = [r["eigenvalue"] for r in T["curve"]]; assert len(c) == 21 and c[0] == 0 and all(b > a for a, b in zip(c, c[1:])) and abs(c[-1]-3.927) < 1e-2


def test_the_charges_balance_on_each_half():
    doublets, singlets = {1: 6, -3: 2}, {-4: 3, 2: 3, 6: 1, 0: 1}; assert all(sum(k*n for k, n in h.items()) == 0 for h in (doublets, singlets))
    import glob as _g, json as _j       # 2026-12-23, Review 98: the halves above are typed in; check them against B2036's committed charges
    ch = _j.load(open(_g.glob(str(HERE.parents[1] / 'B2036_*' / 'verification' / 'sixteen.json'))[0]))['what is left of Spin(10)']['keep the wave and commute with the meridian']['charges on the sixteen, largest set to 6']
    assert sorted((int(round(q)), m) for q, m in ch) == sorted({**{k: v for k, v in doublets.items()}, **singlets}.items())
