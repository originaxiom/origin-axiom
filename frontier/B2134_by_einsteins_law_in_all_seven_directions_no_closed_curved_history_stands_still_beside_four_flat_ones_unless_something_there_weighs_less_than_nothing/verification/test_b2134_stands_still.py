"""B2134: the formula for the ray at one place again, from the metric; the powers by hand; the kept run; and what the page says."""
import pathlib, sys
import sympy as S
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8"); sys.path.insert(0, str(HERE))
import stands_still as T


def test_what_the_ray_sees():
    seen, formula, own = T.ray(T.x * T.z / 5 + T.y ** 2 / 7, S.diag(1, 1, 1) / T.z ** 2, (1, -2, 1)); assert abs(seen - formula) < 1e-9 and abs(own + 2) < 1e-12 and seen < 0


def test_a_ball_would_do():
    """the control: a history curved above nothing, a round one, is seen above nothing, so the program does not say no to all"""
    r2 = T.x ** 2 + T.y ** 2 + T.z ** 2; seen, _, own = T.ray(S.Integer(0), S.diag(1, 1, 1) * 4 / (1 + r2) ** 2, (1, 1, 0)); assert abs(own - 2) < 1e-9 and seen > 0


def test_the_powers_by_hand():
    """at rest beside four flat: a + l + sum c = 0 and a + 3 l - sum p c = 0; the second change is 6 l + sum p (p + 1) c = sum (p + 1)(p + 3) c"""
    a, p, q, c1, c2 = S.symbols("a p q c1 c2"); l = -a - c1 - c2; rest = S.solve(a + 3 * l - p * c1 - q * c2, a)[0]; l = l.subs(a, rest)
    assert S.simplify(6 * l + p * (p + 1) * c1 + q * (q + 1) * c2 - (p + 1) * (p + 3) * c1 - (q + 1) * (q + 3) * c2) == 0 and S.simplify(rest + ((p + 3) * c1 + (q + 3) * c2) / 2) == 0


def test_the_kept_run_is_what_the_program_says_now():
    """Review 104, R104-8: some twenty seconds; until then only the kept file was read"""
    import re, subprocess
    o = subprocess.run([sys.executable, "-B", "stands_still.py"], cwd=HERE, capture_output=True, text=True, timeout=600); assert o.returncode == 0, o.stderr[-300:]
    num = re.compile(r"[-+]?\d+\.?\d*(?:[eE][-+]?\d+)?"); kept = (HERE / "stands_still_out.txt").read_text(encoding="utf-8"); x, y = [list(map(float, num.findall(t))) for t in (o.stdout, kept)]
    assert num.sub("#", o.stdout) == num.sub("#", kept) and len(x) == len(y) and all(abs(p - q) <= 1e-6 + 2e-3 * abs(p) for p, q in zip(x, y))


def test_the_kept_run():
    L = (HERE / "stands_still_out.txt").read_text(encoding="utf-8").splitlines(); assert len(L) == 6 and all("the ray sees -" in l for l in L[:4]) and "so a top for every p above -1" in L[4]


def test_the_page():
    for s in ("What this ends, and what not", "It is a wall and not an end", "What is not asked here", "0 of 19"): assert s in PAGE, s
