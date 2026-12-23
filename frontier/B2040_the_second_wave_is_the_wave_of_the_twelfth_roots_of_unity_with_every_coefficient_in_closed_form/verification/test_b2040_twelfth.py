"""B2040's lock: the law at primes recomputed from the closed form; the comparisons read from the committed run."""
import importlib.util, json, math, pathlib
HERE = pathlib.Path(__file__).resolve().parent; S = importlib.util.spec_from_file_location("b2040_twelfth", HERE / "twelfth.py"); M = importlib.util.module_from_spec(S); S.loader.exec_module(M); D = json.loads((HERE / "twelfth.json").read_text())


def test_the_law_at_primes():
    c1 = abs(M.coefficient(-1, 0)); assert c1 > .9
    for x, y, p in ((-1, 2, 13), (5, 2, 37), (-7, 2, 61), (5, 4, 73), (-7, 4, 97), (-1, 6, 109)): assert abs((abs(M.coefficient(x, y))/c1)**2-(2*math.sqrt(p)+2*M.primary(p))) < 1e-9
    assert abs((abs(M.coefficient(5, 0))/c1)**2-18) < 1e-9 and abs((abs(M.coefficient(-1, 4))/c1)**2-7) < 1e-9 and abs(M.coefficient(-7, 0)) < 1e-9


def test_against_the_solver_and_by_itself():
    assert D["coefficients compared"] >= 70 and D["of them not zero"] >= 30 and D["worst difference, phases included"] < 1e-6 and D["the series by itself under the second generator, worst relative difference"] < 1e-9
