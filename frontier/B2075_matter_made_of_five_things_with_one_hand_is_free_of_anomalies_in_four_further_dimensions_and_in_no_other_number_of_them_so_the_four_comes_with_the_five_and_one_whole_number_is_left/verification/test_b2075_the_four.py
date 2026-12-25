"""B2075's lock: the dimensions for each number of things by the sum over all states, against the page's rule and against the product of sinh; what a further field could save; the plate is drawn from its script; the count is on the page."""
import itertools, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")
def run(n): r = subprocess.run([sys.executable, "-B", str(HERE / n)], capture_output=True, text=True, cwd=HERE, timeout=600); assert r.returncode == 0, r.stderr[-400:]; return r.stdout


def test_the_runs_are_the_kept_ones():
    for n in ("the_four", "shorter_proof", "further_fields"): assert run(n + ".py") == (HERE / (n + "_out.txt")).read_text(encoding="utf-8"), n


def test_the_rule_counted_again_another_way():
    """by the states themselves, for every N up to 9 and D up to 20, at two points of the torus; the rule of the page: D a multiple of 4, and N even or D <= 2 N - 6"""
    def free(N, D):
        m = D//2 + 1
        for seed in (3, 7):
            x = [(seed*i*i + 2*i + 1) % 11 - 5 for i in range(N - 1)]; x.append(-sum(x)); total = 0
            for bits in range(1 << N):
                if bin(bits).count("1") % 2 == 0: total += sum(x[i] for i in range(N) if bits >> i & 1)**m
            if total: return False
        return True
    got = {(N, D): free(N, D) for N in range(3, 10) for D in range(2, 21, 2)}
    assert got == {(N, D): D % 4 == 0 and (N % 2 == 0 or D <= 2*N - 6) for N, D in got}
    assert [D for D in range(2, 21, 2) if got[5, D]] == [4] and [N for N in range(3, 10, 2) if sum(got[N, D] for D in range(2, 21, 2)) == 1] == [5]


def test_one_charge_is_enough_for_the_five():
    Y = [1]*6 + [-4]*3 + [6] + [2]*3 + [-3]*2 + [0]; assert len(Y) == 16 and [m for m in range(2, 200) if sum(q**m for q in Y) == 0] == [3]


def test_with_the_parts_apart_eight_is_a_product_and_whole_it_is_not():
    a, b = (4, -7, 5), (3, -5); assert sum(a) + sum(b) == 0; x = a + b
    s = lambda x, m: sum((sum(x[i] for i in S))**m for k in (0, 2, 4) for S in itertools.combinations(range(5), k)); p = 1
    for v in x: p *= v
    assert s(x, 5) == -60*p and s(x, 3) == 0          # -5!/2 times x1...x5, that is the three's product times the two's
    # not a product of lower invariants for SU(5) whole: two charges with the same sums of squares and cubes and another product of all five would have to exist, and do
    pts = {}
    for y in itertools.product(range(-9, 10), repeat=4):
        z = y + (-sum(y),); key = (sum(v*v for v in z), sum(v**3 for v in z)); q = 1
        for v in z: q *= v
        if pts.setdefault(key, q) != q: break
    else: raise AssertionError("no such pair")


def test_the_plate_and_the_count():
    assert run("plate_four.py") == (HERE.parent / "figures" / "only-five-picks-one.svg").read_text(encoding="utf-8")
    assert "Fourteen choices are left, and one whole number, the three." in PAGE and "fifteen and one" in PAGE


def test_with_a_field_along_the_run_two_stands_beside_four():
    o = run("with_a_field.py"); assert o == (HERE / "with_a_field_out.txt").read_text(encoding="utf-8")
    l = o.splitlines(); assert [int(x.split(":")[1].split()[0]) for x in l[1:8]] == [5, 1, 0, 0, 0, 0, 0] and "all fifteen hands alike" in l[2]
    assert [x.split("fields: ")[1].split("   (")[0].split(" |")[0] for x in l[9:15]] == ["D = 2: %d; D = 4: 1" % k for k in (1, 3, 3, 5, 5, 7)] and "Theorem 1a" in (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")


def test_only_level_five_leaves_one_number_of_dimensions():
    o = run("which_level.py"); assert o == (HERE / "which_level_out.txt").read_text(encoding="utf-8")
    assert "levels that leave exactly one number: [5] ; the next level leaves 5" in o and "level   5: traces 1, 4, 6        1: 4" in o and "levels where it does so with one copy: [5]" in o and "## 4a. Which history" in PAGE
