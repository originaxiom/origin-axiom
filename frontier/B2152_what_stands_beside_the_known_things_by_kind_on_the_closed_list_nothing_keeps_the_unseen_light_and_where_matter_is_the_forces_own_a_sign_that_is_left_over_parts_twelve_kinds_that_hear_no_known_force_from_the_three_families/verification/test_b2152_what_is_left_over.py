"""B2152: the table of the 248 kinds and its plant; the page says what it does not know."""
import pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")
run = lambda *a: subprocess.run([sys.executable, "-B", "what_is_left_over.py", *a], cwd=HERE, capture_output=True, text=True, timeout=120)


def test_the_table_and_its_plant():
    o = run(); assert o.returncode == 0 and o.stdout == (HERE / "what_is_left_over_out.txt").read_text(encoding="utf-8"); p = run("plant"); assert p.returncode == 1 and "is plus: False" in p.stdout


def test_the_sums_of_the_page():
    minus = sum(int(l.split("kinds")[0].split()[-1]) for l in run().stdout.splitlines() if "sign -1" in l); assert minus == 112 and "Which* of the 112" in PAGE


def test_the_page_says_what_it_is_not():
    for s in ("it makes no silent thing", "never a silent one alone", "none of it read", "The thought came after the wish", "That dark matter is this.", "Nothing of ours, neither then nor now"): assert s in PAGE, s
