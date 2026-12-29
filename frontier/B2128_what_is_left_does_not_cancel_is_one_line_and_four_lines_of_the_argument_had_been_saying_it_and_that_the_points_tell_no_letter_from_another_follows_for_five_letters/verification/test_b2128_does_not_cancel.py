"""B2128: the kept run made again; the theorem by another way, the first powers of the products of sinh and cosh; and what the page says."""
import importlib.util, itertools, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8"); OUT = (HERE / "does_not_cancel_out.txt").read_text(encoding="utf-8")


def test_the_kept_run():
    r = subprocess.run([sys.executable, "-B", str(HERE / "does_not_cancel.py")], capture_output=True, text=True, timeout=300); assert r.returncode == 0 and r.stdout == OUT
    assert "vanish: [0, 5]" in OUT and "vanish: [0, 2, 5, 7]" in OUT and "[(0, 0), (2, 0), (4, 0), (5, 32)]" in OUT


def power_sum(N, k, p, x):
    return sum((-1)**len(set(s) & set(range(k))) * sum((1 if i in s else -1) * x[i] for i in range(N))**p for n in range(0, N + 1, 2) for s in itertools.combinations(range(N), n))


def test_the_first_powers():
    """the first power that does not vanish is the least of k and N - k, and where it is odd and at most three the sums of four dimensions are broken; the letters add up to nothing"""
    for N in (5, 7):
        x = [1, 2, -4, 3, 5, -11, 4][:N]; x[-1] -= sum(x); assert sum(x) == 0 and 0 not in x
        good = [k for k in range(N + 1) if power_sum(N, k, 1, x) == 0 == power_sum(N, k, 3, x)]; assert good == ([0, 5] if N == 5 else [0, 2, 5, 7]), (N, good)


def test_the_page():
    assert "The distance is three where it was five." in PAGE and "It is main's count of main's own list" in PAGE and "0 of 19" in PAGE and "| **together** | **13** | **10** |" in PAGE and "The web seat has broken it within hours" in PAGE


def test_line_twelve_has_a_job():
    """the web seat's case by hand: charges -4, 1, 1, 1, 1 with the first letter told apart: eight states of either hand, and the same squares"""
    hand = {1: [], -1: []}
    for n in (0, 2, 4):
        for s in itertools.combinations(range(5), n): hand[-1 if 0 in s else 1].append(sum((-4, 1, 1, 1, 1)[i] for i in s))
    assert len(hand[1]) == len(hand[-1]) == 8 and sum(q * q for q in hand[1]) == sum(q * q for q in hand[-1]) == 40 and sorted(hand[-1]) != sorted(hand[1])
    r = subprocess.run([sys.executable, "-B", str(HERE / "two_dimensions.py")], capture_output=True, text=True, timeout=120); assert r.returncode == 0 and r.stdout == (HERE / "two_dimensions_out.txt").read_text(encoding="utf-8") and "2: [1, 4]" in r.stdout
