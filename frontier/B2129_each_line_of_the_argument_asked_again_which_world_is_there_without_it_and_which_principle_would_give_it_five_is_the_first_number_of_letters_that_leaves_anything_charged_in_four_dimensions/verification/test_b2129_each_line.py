"""B2129: the kept run made again; five as the first number by another way, the cube of one charge alone; four states of one family by counting weights that add up to nothing; and what the page says."""
import itertools, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8"); OUT = (HERE / "each_line_out.txt").read_text(encoding="utf-8")


def test_two_checks():
    """the label's force by hand: 11 less two thirds of a half for each of 32 sets; and four and one: every pair without the strong charge has a charge"""
    r = subprocess.run([sys.executable, "-B", str(HERE / "two_checks.py")], capture_output=True, text=True, timeout=60); assert r.returncode == 0 and r.stdout == (HERE / "two_checks_out.txt").read_text(encoding="utf-8")
    assert 3 * 11 - 32 == 1 and 2 + 2 == 4 and -3 - 1 == -4 and "Its list is not whole" in PAGE


def test_the_kept_run():
    r = subprocess.run([sys.executable, "-B", str(HERE / "each_line.py")], capture_output=True, text=True, timeout=120); assert r.returncode == 0 and r.stdout == OUT


def test_five_is_the_first():
    """one hand needs an odd number of letters, since taking all letters to their opposites leads from an even number of them to N less it; and for three the cube of one charge, 1, 1, -2, does not vanish, for five no cube of a charge that adds up to nothing does"""
    for N in range(1, 8): assert (N % 2 == 1) == any((N - n) % 2 for n in range(0, N + 1, 2))
    cube = lambda x: sum(sum((1 if i in s else -1) * x[i] for i in range(len(x)))**3 for n in range(0, len(x) + 1, 2) for s in itertools.combinations(range(len(x)), n))
    assert cube((1, 1, -2)) != 0 and all(cube(x) == 0 for x in ((1, 1, 1, 1, -4), (2, 2, 2, -3, -3), (1, 0, 0, 0, -1), (5, -1, 3, -9, 2)))


def test_two_and_three_make_nothing_neutral():
    F = [tuple(1 if i in s else -1 for i in range(5)) for n in (0, 2, 4) for s in itertools.combinations(range(5), n)]; zero = lambda k: sum(not any(map(sum, zip(*c))) for c in itertools.product(F, repeat=k))
    assert zero(1) == zero(2) == zero(3) == 0 and zero(4) > 0 and "and into their opposites [0, 0, 0, 2]" in OUT


def test_the_page():
    assert "Below five there is nothing, or no sound theory." in PAGE and "It is no reason for four." in PAGE and "If they may go by fours, a whole family is nothing that has to stay." in PAGE and "No new count is made of this." in PAGE and "0 of 19" in PAGE
