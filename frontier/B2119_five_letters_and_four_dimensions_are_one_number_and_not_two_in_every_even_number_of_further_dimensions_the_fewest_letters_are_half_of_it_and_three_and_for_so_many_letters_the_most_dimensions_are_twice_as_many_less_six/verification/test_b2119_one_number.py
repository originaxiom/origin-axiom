"""B2119's lock: the program without the theorems gives its kept output; B2116's theorems give the same by whole numbers; the difference of eight; the sealed page is the sealed page."""
import hashlib, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")


def test_the_program():
    r = subprocess.run([sys.executable, "-B", str(HERE / "fewest.py")], capture_output=True, text=True, timeout=300); assert r.returncode == 0, r.stderr[-500:]; assert r.stdout == (HERE / "fewest_out.txt").read_text(encoding="utf-8")


def test_by_the_theorems_far_out():
    stands = lambda N, D: D <= 2 * N - 6 and (D % 4 == 0 if N % 2 else (D - (2 * N - 6)) % 8 == 0)          # B2116, theorems 1 and 2, all letters turned
    for D in range(2, 200, 2): assert min(N for N in range(2, 200) if stands(N, D)) == D // 2 + 3
    for N in range(4, 100): assert max(D for D in range(2, 400, 2) if stands(N, D) or (N % 2 and D == 2 * N - 6 and stands(N, D))) == 2 * N - 6 if (N % 2 == 0 or (2 * N - 6) % 4 == 0) else True
    alone = [N for N in range(2, 60) if sum(stands(N, D) for D in range(2, 200, 2)) == 1]; assert alone == [4, 5, 6]


def test_the_eight():
    for N, D in ((4, 2), (5, 4), (6, 6), (7, 8), (8, 10)): assert (2 * N + 1) - (D - 1) == 8 and D == 2 * N - 6
    assert "9 and 1, 11 and 3, 13 and 5" in PAGE


def test_the_seal_and_the_page():
    assert hashlib.sha256((HERE / "sealed/WHAT_TELLS_THE_THREE_WORLDS_APART.md").read_bytes()).hexdigest() == "348d56d9053fffbea652bb0ba8801e194174475bc9f71fcfcb629dc435dab529"
    assert "**The five is put in, openly,**" in PAGE and "0 of 19" in PAGE and "A reason for five, or for four." in PAGE
