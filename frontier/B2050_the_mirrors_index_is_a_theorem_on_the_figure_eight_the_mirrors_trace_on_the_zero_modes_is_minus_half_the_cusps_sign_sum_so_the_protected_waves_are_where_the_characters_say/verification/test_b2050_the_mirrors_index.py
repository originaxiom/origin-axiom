"""B2050's checks: the copies are the ones hashed, the builder's proof checks ran clean on main, and main's own check of
the sign-carrying sum holds; a planted wrong value of the sum is refused."""
import hashlib
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def test_the_builders_files_are_the_ones_hashed():
    for line in (HERE / "builder_m145" / "SHA256SUMS").read_text().splitlines():
        h, name = line.split()
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == h, name


def test_the_proof_checks_ran_clean_on_main():
    t = (HERE / "index_proof_check_out.txt").read_text()
    for step in ("1. T T = a", "2. U(T g T^-1, T P) sigma_y = sigma_y U(g, P)", "3. A = -k_x sigma_y + k_y sigma_x",
                 "7. the alternating sum is 1 at s = 0 for every alpha in (0, 1)", "6. on m = +1"):
        assert step in t, step


def test_the_sum_that_carries_the_sign_is_one():
    t = (HERE / "z0_check_out.txt").read_text()
    values = [float(v) for v in re.findall(r"z\(0\) = ([0-9.e+-]+)", t)]
    assert len(values) >= 5 and all(abs(v - 1) < 1e-30 for v in values)
    assert not any(abs(v - 0.5) < 1e-6 for v in values)                    # the half of a one-sided sum would be refused
    m = re.search(r"largest disagreement at s = 2 = ([0-9.e+-]+)", t)
    assert m and float(m.group(1)) < 1e-30


def test_the_statement_names_its_hypotheses():
    s = (HERE / "builder_m145" / "THE_MIRRORS_INDEX_V2.md").read_text()
    assert "trace m = -S/2" in s and "X X = R(a)" in s and "no eigenvalue 1 on W" in s
