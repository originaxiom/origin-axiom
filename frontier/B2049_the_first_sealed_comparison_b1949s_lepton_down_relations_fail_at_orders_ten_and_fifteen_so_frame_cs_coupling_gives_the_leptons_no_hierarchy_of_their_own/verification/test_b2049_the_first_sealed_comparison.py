"""B2049's checks: the sealed rule is the one published, sm3's look is the copy hashed, and main's recomputation gives the
verdicts the record states. Each can fail: a changed byte, a changed number, a relation that would pass."""
import hashlib
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SEAL = "ad47f180715cd4c133f8d4e8b94611077743c0d4dde93a34b55efbf10aaad0d2"


def test_the_rule_is_the_one_sealed_before_the_look():
    assert hashlib.sha256((ROOT / "relays" / "THE_COMPARISON_RULE_B1949_2026-12-23.md").read_bytes()).hexdigest() == SEAL


def test_the_look_copied_is_the_one_hashed():
    for line in (HERE / "sm3_look" / "SHA256SUMS").read_text().splitlines():
        h, name = line.split()
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == h, name


def test_main_recomputes_x_and_every_relation_fails():
    t = (HERE / "x_check_out.txt").read_text()
    lo, hi = map(float, re.search(r"X from ([0-9.]+) to ([0-9.]+)", t).groups())
    assert 0.08 < lo < hi < 0.11
    verdicts = re.findall(r"^(order [^ ]+[^\n]*?)\s+prediction.*?(PASSES|FAILS)", t, re.M)
    assert len(verdicts) == 4 and all(v == "FAILS" for _, v in verdicts), verdicts
    gaps = [float(g) for g in re.findall(r"by a factor ([0-9.]+) beyond", t)]
    assert min(gaps) > 2.5                                                   # nothing turns on reading the range


def test_the_two_routes_agree():
    look = (HERE / "sm3_look" / "LOOK_B1949_2026-12-23.md").read_text()
    assert "X = 0.082 to 0.106" in look and "FAILS, by a factor 7.3" in look and "FAILS, by a factor 2.9" in look
