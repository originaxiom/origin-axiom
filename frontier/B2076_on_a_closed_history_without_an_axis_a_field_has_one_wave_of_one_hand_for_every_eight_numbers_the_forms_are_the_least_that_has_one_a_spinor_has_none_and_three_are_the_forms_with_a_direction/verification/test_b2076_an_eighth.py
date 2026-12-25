"""B2076's lock: the runs are the kept ones; the eighth counted again from tensors written out; a spinor's quarter in closed form; the waves with a direction on three ticks counted another way; the plate is drawn from its script."""
import itertools, math, pathlib, subprocess, sys
from fractions import Fraction as Q
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8"); sys.path.insert(0, str(HERE))
def run(n): r = subprocess.run([sys.executable, "-B", str(HERE / n)], capture_output=True, text=True, cwd=HERE, timeout=600); assert r.returncode == 0, r.stderr[-400:]; return r.stdout


def test_the_runs_are_the_kept_ones():
    for n in ("hand_and_size", "one_spinor", "with_an_axis"): assert run(n + ".py") == (HERE / (n + "_out.txt")).read_text(encoding="utf-8"), n


def test_the_eighth_from_tensors_written_out():
    """forms with k directions: on each written-out tensor x -> -x is (-1)^(degree + k); left on even degree, right on odd; two points, each half of the difference of the traces over det 2"""
    for k in range(4):
        left = right = numbers = 0
        for r in range(4):
            for _ in itertools.product(itertools.combinations(range(3), r), itertools.product(range(3), repeat=k)):
                numbers += 1; s = (-1)**(r + k); left, right = (left + s, right) if r % 2 == 0 else (left, right + s)
        hand = 2*Q(left - right, 2*8); assert numbers == 8*3**k and abs(hand) == Q(numbers, 8) and hand == (-3)**k


def test_no_other_size_has_a_law_and_the_forms_are_the_only_one_of_eight():
    from hand_and_size import has_law, kinds
    K = {d: kinds(d) for d in range(1, 13)}; assert {d for d in K if K[d]} == {4, 8, 12} and K[4] == [(0, 1)] and len(K[8]) == 2 and sorted(K[12]) == [(0, 0, 0, 1, 1, 1), (0, 1, 1, 2), (2, 3)]
    assert not has_law((0,)) and not has_law((1,)) and not has_law((0, 0, 1)) and not has_law((1, 4)) and not has_law((0, 5)) and has_law((3, 4))          # it can fail


def test_a_spinors_quarter_in_closed_form():
    """the sum over odd k of sin((2j+1) x)/sin(x), x = pi k/(2n), is n for j < n and -n from there on"""
    for n in range(1, 16):
        for j in range(2*n):
            s = sum(math.sin((2*j + 1)*math.pi*k/(2*n))/math.sin(math.pi*k/(2*n)) for k in range(1, 2*n, 2)); assert abs(s - (n if j < n else -n)) < 1e-9


def test_three_edges_on_three_ticks_and_one_on_the_tick():
    """a constant tensor stands if the mean over the group is not zero: count by characters, with matrices of the crystal's turns written out"""
    turn = lambda *d: tuple(tuple(d[i] if i == j else 0 for j in range(3)) for i in range(3)); mul = lambda A, B: tuple(tuple(sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)) for i in range(3))
    def group(gen):
        G = {turn(1, 1, 1)}; new = set(G)
        while new: new = {mul(g, s) for g in new for s in gen} - G; G |= new
        return G
    ring = ((0, 0, -1), (-1, 0, 0), (0, -1, 0)); a, b, minus = turn(1, -1, -1), turn(-1, 1, -1), turn(-1, -1, -1); out = []
    for G in (group([a, b, minus]), group([a, b, ring])):
        even = odd = Q(0)
        for g in G:
            t = sum(g[i][i] for i in range(3)); d = g[0][0]*(g[1][1]*g[2][2] - g[1][2]*g[2][1]) - g[0][1]*(g[1][0]*g[2][2] - g[1][2]*g[2][0]) + g[0][2]*(g[1][0]*g[2][1] - g[1][1]*g[2][0]); m2 = Q(t*t - sum(mul(g, g)[i][i] for i in range(3)), 2)
            even += Q(t)*(1 + m2); odd += Q(t)*(t + d)
        out.append((len(G), even/len(G), odd/len(G)))
    assert out == [(8, 0, 3), (24, 0, 1)]


def test_the_plate_and_the_page():
    assert run("plate_eighth.py") == (HERE.parent / "figures" / "an-eighth.svg").read_text(encoding="utf-8")
    assert "That is a trade:" in PAGE and "*There is no half of a wave.*" in PAGE and "has a hand of one and not three" not in PAGE.split("## 9.")[0]
