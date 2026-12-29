"""B2130: the kept run made again; the third powers by hand; and what the page says."""
import itertools, math, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8"); OUT = (HERE / "alike_out.txt").read_text(encoding="utf-8")


def test_the_kept_run():
    r = subprocess.run([sys.executable, "-B", str(HERE / "alike.py")], capture_output=True, text=True, timeout=120); assert r.returncode == 0 and r.stdout == OUT


def test_the_force_that_counts_by_hand():
    """1, 10 and 5 states with none, two and four letters; and five, ten and one with one, three and five"""
    for many in ({0: 1, 2: 10, 4: 5}, {1: 5, 3: 10, 5: 1}): assert (sum(m * t for t, m in many.items()), sum(m * t**3 for t, m in many.items())) == (40, 400)
    assert [sum(m * (2 * t - 5)**p for t, m in {0: 1, 2: 10, 4: 5}.items()) for p in (1, 3)] == [0, 0]


def test_copies_by_hand():
    assert 16 * (1 + 1 - 8) == -96 and 16 * (1 - 1) == 0 and 16 * (1 + 0 - 1) == 0
    assert "third power not nothing" in OUT and "2 families that are plain copies, all turnings among them as a force: third power nothing" in OUT


def test_against_what_five_had_lost():
    r = subprocess.run([sys.executable, "-B", str(HERE / "among_sound_worlds.py")], capture_output=True, text=True, timeout=60); assert r.returncode == 0 and r.stdout == (HERE / "among_sound_worlds_out.txt").read_text(encoding="utf-8")
    cost = lambda c, n: c * 2**(n - 1) - (n * n - 1); assert cost(3, 2) < cost(3, 5) < cost(3, 7) < cost(3, 9) and cost(.5, 5) == cost(.5, 7) and "on three histories of eight it is not so" in PAGE


def test_blocks_that_may_turn_opposite_ways():
    r = subprocess.run([sys.executable, "-B", str(HERE / "copies.py")], capture_output=True, text=True, timeout=60); assert r.returncode == 0 and r.stdout == (HERE / "copies_out.txt").read_text(encoding="utf-8")
    assert min(abs(10 + a * 5 + b) for a in (1, -1) for b in (1, -1)) == 4 and 6 - 3 - 3 + 2 - 1 - 1 == 0 and "It is the one force that does it." in PAGE


def test_the_first_pair_by_the_rule():
    """B2116: with one half of the products an odd number of letters, dimensions a multiple of four, at most twice the letters less six"""
    good = [(n, d) for n in range(1, 10) for d in range(2, 13, 2) if n % 2 == 1 and d % 4 == 0 and d <= 2 * n - 6]; assert str(good) in OUT and good[0] == min(good, key=lambda p: p[::-1]) == (5, 4)


def test_what_carries_the_label():
    r = subprocess.run([sys.executable, "-B", str(HERE / "carried.py")], capture_output=True, text=True, timeout=60); assert r.returncode == 0 and [int(l.split()[-2]) for l in r.stdout.splitlines()] == [9, 3, 3, 1, 3, 1]


def test_one_layer():
    """one spinor of one hand of fourteen directions has 64 states, own spin of either hand beside sixteen products; a full turn puts a minus on just two of a direction and a spin"""
    r = subprocess.run([sys.executable, "-B", str(HERE / "one_layer.py")], capture_output=True, text=True, timeout=60); assert r.returncode == 0 and r.stdout == (HERE / "one_layer_out.txt").read_text(encoding="utf-8") and 2 * 32 == 2**7 // 2


def test_after_the_attacks():
    """the common phase by hand; and what the mirror of an even history keeps light"""
    r = subprocess.run([sys.executable, "-B", str(HERE / "after_the_attacks.py")], capture_output=True, text=True, timeout=60); assert r.returncode == 0 and r.stdout == (HERE / "after_the_attacks_out.txt").read_text(encoding="utf-8")
    assert [16 * c + 40 for c in (0, -2.5)] == [40, 0] and 16 * (-2.5)**3 + 120 * 2.5**2 - 360 * 2.5 + 400 == 0


def test_the_page():
    for s in ("**40 and 400: it does not add up**", "It does not give three.", "ATTACKED WITHIN HOURS, AND ITS MIDDLE HAS FALLEN", "**Struck** (sm3)", "No new count is made", "0 of 19", "**five and four;** seven with four or eight; nine with four, eight or twelve."): assert s in PAGE, s
