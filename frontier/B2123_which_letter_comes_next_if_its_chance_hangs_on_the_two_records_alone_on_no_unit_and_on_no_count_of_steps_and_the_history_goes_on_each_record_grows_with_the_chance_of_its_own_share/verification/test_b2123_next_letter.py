"""B2123: the program against its output, the theorem's three cases, and the page."""
import pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import next_letter as nl
PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8"); OUT = (HERE / "next_letter_out.txt").read_text(encoding="utf-8")


def test_the_output():
    r = subprocess.run([sys.executable, "-B", str(HERE / "next_letter.py")], capture_output=True, text=True, timeout=300); assert r.returncode == 0, r.stderr[-400:]; assert r.stdout == OUT


def test_the_share_and_the_coin():
    """the share gives itself away whole, exactly; and the coin's weight jumps from one pair of records to the next"""
    f = lambda p, q: nl.Q(1, p * q); assert all(f(p, q) == f(p + q, q) + f(p, p + q) for p in range(1, 40) for q in range(1, 40))
    def steps(p, q):                                                # how many steps from 1, 1
        n = 0
        while p != q: p, q, n = (p - q, q, n + 1) if p > q else (p, q - p, n + 1)
        return n
    assert steps(1000, 999) == 999 and steps(987, 610) == 14 and abs(1000 / 999 - 1001 / 1000) < 1e-5 and steps(1001, 1000) == 1000


def test_the_likeliest_that_will_do():
    x = [r for r in nl.small(12) if r[1] == "all three"]; assert [(r[0], len(r[2])) for r in x] == [(4, 3), (8, 5), (12, 7)] and x[0][2] == "FFF" and "e to the minus 2.89" in PAGE


def test_three_shares():
    r = subprocess.run([sys.executable, "-B", str(HERE / "three_shares.py")], capture_output=True, text=True, timeout=300); assert r.returncode == 0, r.stderr[-400:]; assert r.stdout == (HERE / "three_shares_out.txt").read_text(encoding="utf-8")
    assert "43129 cases, 18568 with three shares, 0 against the rule" in r.stdout and "[1, 2, 4] out of 9" in r.stdout and "43,129 cases" in PAGE


def test_the_page():
    for x in ("**each record grows with the chance of its own share", "**That is wrong.**", "shall what is written say by itself how likely it was?", "0 of 19", "| **1/6** | 0.164 | 0.1667 |", "**No unit is flat.**"): assert x in PAGE
    t = nl.rings(300); s = sum(t); assert [round(x / s, 3) for x in t] == [.164, .501, .335]



def test_the_two_rules():
    r = subprocess.run([sys.executable, "-B", str(HERE / "two_rules.py")], capture_output=True, text=True, timeout=300); assert r.returncode == 0, r.stderr[-400:]; assert r.stdout == (HERE / "two_rules_out.txt").read_text(encoding="utf-8")
    assert "exactly: True" in r.stdout and "ticks in the mean 0.772" in r.stdout and "0.77 ticks in the mean" in PAGE and "after a dozen steps: True" in r.stdout


def test_a_coin_needs_nobody_who_counts():
    """agy-002, M181: a chance that hangs on the ratio alone, without a count, that no weight stands behind: the ring's chance is no power of its size with one and the same s"""
    import math
    def s_of(rule, ring, big):                                          # minus the logarithm of the chance of one more round, over the size, after many rounds
        p, q = 1.0, 1.0
        for _ in range(60 * len(ring)): x = ring[_ % len(ring)]; p, q = (p + q, q) if x == "l" else (p, p + q)
        c = 0.0
        for x in ring: c -= math.log(rule(p / q) if x == "l" else 1 - rule(p / q)); p, q = (p + q, q) if x == "l" else (p, p + q)
        return c / (2 * math.log(big))
    big = {"lr": (3 + 5**.5) / 2, "llr": 2 + 3**.5, "lllr": (5 + 21**.5) / 2}
    share, coin, root = lambda r: r / (1 + r), lambda r: .5, lambda r: r**.5 / (1 + r**.5)
    assert all(abs(s_of(share, w, b) - 1) < 1e-9 for w, b in big.items())
    for rule in (coin, root): v = [s_of(rule, w, b) for w, b in big.items()]; assert max(v) - min(v) > .05


def test_one_question():
    r = subprocess.run([sys.executable, "-B", str(HERE / "one_question.py")], capture_output=True, text=True, timeout=600); assert r.returncode == 0, r.stderr[-400:]; assert r.stdout == (HERE / "one_question_out.txt").read_text(encoding="utf-8") and r.stdout.count("True") == 5


def test_space_for_each_unit_of_size():
    out = subprocess.run([sys.executable, "-B", str(HERE / "space_per_size.py"), "sum", str(HERE / "space_per_size_runs.txt")], capture_output=True, text=True, timeout=300).stdout; assert out == (HERE / "space_per_size_out.txt").read_text(encoding="utf-8") and "0.780 +- 0.007" in out and "0.780, give or take 0.007" in PAGE


def test_the_plate():
    import importlib.util                                      # by its own name, and the picture is what the program draws
    s = importlib.util.spec_from_file_location("b2123_plate", HERE / "plate_once_more_as_long.py"); q = importlib.util.module_from_spec(s); s.loader.exec_module(q)
    assert (HERE.parent / "figures" / "once-more-as-long.svg").read_text(encoding="utf-8") == q.svg() + "\n" and "figures/once-more-as-long.svg" in PAGE
    assert all(float(nl.chance((k + 1, 1), "l" * k)[0]) == q.by_the_share(k, 1) and q.by_the_share(k, 0) == .5 for k in (1, 2, 5, 20)) and q.by_the_share(1, 1) == 2 / 3 and q.by_the_rule(8, 1) > .999


def test_the_table_of_the_signs():
    """R104-9: the last column had no kept run; and the shares by hand: of the six tables by two one keeps all three signs, three keep one, two keep none"""
    import itertools
    o = subprocess.run([sys.executable, "-B", str(HERE / "signs_by_size.py"), "4500"], capture_output=True, text=True, timeout=300); assert o.returncode == 0 and o.stdout == (HERE / "signs_by_size_out.txt").read_text(encoding="utf-8")
    assert "0.1639, one 0.5014, none 0.3347" in o.stdout and "0.1667, one 0.4998, none 0.3335" in o.stdout
    T = [m for m in itertools.product((0, 1), repeat=4) if (m[0] * m[3] - m[1] * m[2]) % 2]; kept = [sum(((m[0] * x + m[1] * y - x) % 2, (m[2] * x + m[3] * y - y) % 2) == (0, 0) for x, y in ((0, 1), (1, 0), (1, 1))) for m in T]
    assert sorted(kept) == [0, 0, 1, 1, 1, 3]
