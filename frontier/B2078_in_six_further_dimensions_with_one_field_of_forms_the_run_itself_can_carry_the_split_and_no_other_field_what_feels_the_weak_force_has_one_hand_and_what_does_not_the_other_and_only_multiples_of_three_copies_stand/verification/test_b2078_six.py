"""B2078's lock: the exact script gives its kept output, and the output says what the page says; the formula for one copy once more, by numbers; the hands."""
import itertools, pathlib, subprocess, sys
from fractions import Fraction as Q
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")


def test_the_table_and_the_threes():
    r = subprocess.run([sys.executable, "-B", str(HERE / "in_six_dimensions.py")], capture_output=True, text=True, timeout=600); assert r.returncode == 0, r.stderr[-500:]; o = r.stdout; assert o == (HERE / "six_out.txt").read_text(encoding="utf-8")
    row = {int(l.split("=")[1].split()[0]): l for l in o.splitlines() if l.startswith("  D =")}; assert "none: no product | 3 + 2: a product of 2 invariants | 4 + 1: no product" in row[6] and "none: free | 3 + 2: no product" in row[4] and "4 + 1: free" in row[2]
    assert "p1/2]: True ; net number of hands: 0" in o and o.count("[3, 6, 9, 12]") == 2 and "13 things, two of them turned: copies a multiple of 3" in o and "hands: Q -1 , L -1 | u 1 , d 1 , e 1 , the neutral one 1" in o


def test_one_copy_by_numbers():
    """another way than the script's: whole charges put in, and the p1 part apart"""
    even = [c for k in (0, 2, 4) for c in itertools.combinations(range(5), k)]; n = 0
    for y in itertools.product(range(-3, 4), repeat=4):
        z = y + (-sum(y),); hand = lambda c: (-1)**len(set(c) & {3, 4}); s = lambda m: sum(hand(c)*sum(z[i] for i in c)**m for c in even)
        e2, e3, c1 = z[3]*z[4], z[0]*z[1] + z[0]*z[2] + z[1]*z[2], z[3] + z[4]
        assert s(0) == 0 and Q(s(4), 24) == Q(e2*(2*c1**2 - 3*e3 - e2), 3) and -Q(s(2), 48) == -Q(e2, 6); n += 1
    assert n == 7**4


def test_what_the_page_says_of_an_axis():
    """six dimensions, an axis of order three: 13 of the 42 fields have an anomaly that is a product with the mixed part as a factor"""
    import sympy as sp
    x = sp.symbols("x1:5"); X = list(x) + [-sum(x)]; even = [c for k in (0, 2, 4) for c in itertools.combinations(range(5), k)]; good = tot = 0
    for e in itertools.combinations_with_replacement(range(6), 5):
        if sum(e) % 6: continue
        tot += 1; h = [1 if k == 0 else -1 if k == 3 else 0 for k in (sum(e[i] for i in c) % 6 for c in even)]
        if sum(h) or not any(h[1:]): continue
        P = lambda m: sp.Poly(sum(a*sum(X[i] for i in c)**m for a, c in zip(h, even) if a and c), *x); two, four = P(2), P(4)
        good += (not two.is_zero) and sp.rem(four, two).is_zero
    assert (good, tot) == (13, 42) and "thirteen of forty-two" in PAGE


def test_the_page_says_what_is_known_and_what_it_costs():
    assert "known since 2001" in PAGE and "**It is no shorter.**" in PAGE and "None" not in PAGE.split("## 1.")[0]


def test_a_phase_on_the_records_lets_the_sign_on_four_stand():
    """the web seat, M158: with the sign on four of the five the anomaly in six dimensions is x2 x3 x4 x5; with the four parted into two and two by a phase it is a product of two second classes, one copy and no factor of three"""
    import sympy as sp
    x = sp.symbols("x1:5"); X = list(x) + [-sum(x)]; even = [c for k in (0, 2, 4) for c in itertools.combinations(range(5), k)]
    part = lambda K, m: sp.expand(sum((-1)**len(set(c) & K)*sum(X[i] for i in c)**m for c in even))
    four = part({1, 2, 3, 4}, 4)/24; assert sp.expand(four - X[1]*X[2]*X[3]*X[4]) == 0 and part({1, 2, 3, 4}, 2) == 0 == part({1, 2, 3, 4}, 0)
    none = part(set(), 4)/24; e = lambda k: sum(sp.prod(c) for c in itertools.combinations(X, k)); assert sp.expand(none - (e(2)**2 + e(4))/3) == 0                # no field: (c2^2 + c4)/3
    assert "**Without \"nothing on the two records\" it fails**" in PAGE and "(c2^2 + c4)/3" in PAGE
