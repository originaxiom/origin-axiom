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
    for x in ("**each record grows with the chance of its own share", "nobody has attacked them", "0 of 19", "| **1/6** | 0.164 | 0.1667 |", "Whoever has the two records and does not count has the last one."): assert x in PAGE
    t = nl.rings(300); s = sum(t); assert [round(x / s, 3) for x in t] == [.164, .501, .335]



def test_the_two_rules():
    r = subprocess.run([sys.executable, "-B", str(HERE / "two_rules.py")], capture_output=True, text=True, timeout=300); assert r.returncode == 0, r.stderr[-400:]; assert r.stdout == (HERE / "two_rules_out.txt").read_text(encoding="utf-8")
    assert "exactly: True" in r.stdout and "ticks in the mean 0.772" in r.stdout and "0.77 ticks in the mean" in PAGE and "after a dozen steps: True" in r.stdout
