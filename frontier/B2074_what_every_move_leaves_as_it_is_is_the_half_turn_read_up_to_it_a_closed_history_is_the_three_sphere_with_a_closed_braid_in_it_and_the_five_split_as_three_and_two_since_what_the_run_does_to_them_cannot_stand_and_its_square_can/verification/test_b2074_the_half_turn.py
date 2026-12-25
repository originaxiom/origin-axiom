"""B2074's lock: each script gives its kept output, the outputs say what the page says, the seal is the seal."""
import hashlib, pathlib, subprocess, sys
import pytest
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")
def same(n): r = subprocess.run([sys.executable, "-W", "ignore", "-B", str(HERE / (n + ".py"))], capture_output=True, text=True, timeout=600); assert r.returncode == 0, r.stderr[-500:]; assert r.stdout == (HERE / (n + "_out.txt")).read_text(encoding="utf-8"); return r.stdout.splitlines()


def test_the_half_turn():
    a = same("the_half_turn"); assert a[0].endswith("[(-1, 0, 0, -1), (1, 0, 0, 1)]") and "on all 16 cyclic classes" in a[2] and a[2].endswith("True") and a[-1].endswith("True") and "all 16 cyclic classes" in PAGE


def test_what_can_stand_in_several_versions():
    a = same("every_version"); one = [l for l in a if l.startswith("  axis")]; assert len(one) == 10 and all(" 1 of them with matter in one version" in l for l in one)
    n = [(int(l.split(":")[1].split()[0]), int(l.split(";")[1].split()[0])) for l in one]; assert n == [(3, 1), (14, 1), (42, 8), (99, 7), (201, 38), (364, 32), (14, 5), (99, 9), (364, 94), (969, 149)]          # the second numbers are agy-exp's too, blind (M107)
    assert "| 1 of 3 | 1 of 14 | 8 of 42 | 7 of 99 | 38 of 201 | 32 of 364 |" in PAGE and "| 5 of 14 | 9 of 99 | 94 of 364 | 149 of 969 |" in PAGE
    assert "5 can stand" in one[6] and "'3+2': 2, '4+1': 2, '5': 1" in one[6]                    # no axis, read up to h: three kinds, two of them twice (the special points exchanged)
    own = [l for l in a if l.startswith("  T as the run acts")]; assert len(own) == 5 and all(l.count("False") == 2 for l in own) and any(l.startswith("h alone") and "True" in l and l.endswith("3+2") for l in a)


def test_the_two_halves():
    a = same("the_two_halves"); assert "'SU(3)^3': '-2'" in a[0] and "'Y^3': '48'" in a[0] and "'Y^3': '-48'" in a[1] and "[(0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6)]" in a[3] and a[4].endswith("True") and "['doublet', 'doublet']" in a[-1]


def test_the_own_level_is_one_modulo_four():
    for t in range(1, 400):
        n = t*t + 4
        while n % 2 == 0: n //= 2
        assert n % 4 == 1


def test_the_braids():
    pytest.importorskip("snappy"); a = same("braids"); assert "the unknot" in a[0] and "L6a4" in a[3] and "4_1" in a[6]


def test_the_seal():
    assert hashlib.sha256((HERE / "sealed/WHAT_THE_RUN_DOES_TO_ITS_FIVE.md").read_bytes()).hexdigest() == "2d27dc60aa3464f3aa055682505d6c3f55115228010f5e0bba2722fc44404958" and "2d27dc60aa3464f3aa055682505d6c3f55115228010f5e0bba2722fc44404958" in PAGE
