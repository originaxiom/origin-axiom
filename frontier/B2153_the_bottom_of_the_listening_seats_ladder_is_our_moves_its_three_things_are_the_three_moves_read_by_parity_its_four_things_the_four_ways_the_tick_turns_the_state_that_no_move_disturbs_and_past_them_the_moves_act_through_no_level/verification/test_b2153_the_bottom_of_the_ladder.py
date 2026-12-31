"""B2153: the three tables and their plants; the page carries the numbers that the programs print, and says what it does not say."""
import pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")
NAMES = ("the_three_things_are_the_moves_by_parity", "the_tick_at_the_state_no_move_disturbs", "through_a_level_or_through_none")
run = lambda n, *a: subprocess.run([sys.executable, "-B", n + ".py", *a], cwd=HERE, capture_output=True, text=True, timeout=300)


def test_each_table_and_its_plant():
    for n in NAMES:
        o = run(n); assert o.returncode == 0 and o.stdout == (HERE / (n + "_out.txt")).read_text(encoding="utf-8"), n
        p = run(n, "plant"); assert p.returncode == 1 and p.stdout != o.stdout, n


def test_the_page_has_the_numbers_of_the_third_table():
    out = (HERE / "through_a_level_or_through_none_out.txt").read_text(encoding="utf-8")
    for pairs, size, row in ((3, 6, "| the group of six (three things) | 3 | 6 | **level 2** |"), (8, 24, "| the group of twelve (four things) | 8 | 24 | **level 3** |"), (9, 648, "| the 24 turns of a cube | 9 | 648 | **none**")):
        assert "%d pairs; the moves make a group of %d on them" % (pairs, size) in out and row in PAGE, row
    assert "0 of 8 pairs stay where they are; that is what the matrix minus one does: True" in out and "**no pair stays;** it is the matrix minus one" in PAGE


def test_the_page_says_which_carrier_it_does_not_know():
    out = (HERE / "the_tick_at_the_state_no_move_disturbs_out.txt").read_text(encoding="utf-8")
    assert "order 6, real part 1/2, its cube is -1" in out and "order 3, real part -1/2, its cube is 1" in out
    for s in ("**which of the two carriers is the tick.**", "a convention of continuity and not a finding", "**Not said here:**", "That was wrong, and it was found by sweeping under the older names."): assert s in PAGE, s
