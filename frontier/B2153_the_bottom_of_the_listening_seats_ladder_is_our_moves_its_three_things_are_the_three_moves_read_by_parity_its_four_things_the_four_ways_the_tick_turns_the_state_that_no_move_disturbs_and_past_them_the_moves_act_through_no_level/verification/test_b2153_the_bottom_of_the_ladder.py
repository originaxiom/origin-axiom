"""B2153: the three tables and their plants; the page carries the numbers that the programs print, and says what it does not say."""
import pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")
NAMES = ("the_three_things_are_the_moves_by_parity", "the_tick_at_the_state_no_move_disturbs", "through_a_level_or_through_none", "six_finite_steps", "four_digits_reach_every_remainder", "no_whole_number_pair_near_the_undisturbed_state", "three_settings_for_arrow_and_opposite", "an_odd_run_twice_never_carries_the_sign", "the_drift_ends_in_a_hand_by_another_road")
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
    for s in ("**which of the two carriers is the tick.**", "Attacked by sm3 within the hour", "a convention of continuity and not a finding", "**Not said here:**", "That was wrong, and it was found by sweeping under the older names."): assert s in PAGE, s


def test_the_page_names_who_had_the_sign_first():
    for s in ("**The hidden sign is the half-turn.**", "It had not swept for it under the older names.", "B2074 (25 December)", "A202 (the web seat, 30 December)", "And six plays no part:**", "this page had made a strand of it."): assert s in PAGE, s
    out = (HERE / "six_finite_steps_out.txt").read_text(encoding="utf-8"); assert "products of 4 digits modulo 6: 144 different matrices; the matrices of determinant one: 144; all of them are met: True" in out and "[0, 0, 1, 1, 1, 3]" in out


def test_the_page_carries_what_its_hostile_reader_broke():
    out = (HERE / "through_a_level_or_through_none_out.txt").read_text(encoding="utf-8")
    for pairs, size, name, row in ((6, 6, "the quaternions, 8", "| *the quaternions, 8* | 6 | 6 | **level 2** |"), (12, 48, "five things, 20", "| *five things, 20* | 12 | 48 | **level 4** |"), (16, 24, "seven things, 21", "| *seven things, 21* | 16 | 24 | **level 3** |")):
        assert any(l.startswith(name) and "%d pairs; the moves make a group of %d on them" % (pairs, size) in l for l in out.splitlines()) and row in PAGE, name
    for s in ("the last clause of the title is false.", "**The tables stand.", "*It is no statement about the tick:*", "**If a minus one is to be told, it is that one.**", "**The sign is what one sees from inside the twelve and not from outside.]**", "That is the hidden sign, exactly."): assert s in PAGE, s


def test_the_page_says_what_the_web_seat_says_of_its_eight_pairs():
    assert "**It says of this page's eight pairs that they have nothing to do with the two kinds:**" in PAGE and "pairs with all three traces divisible by 4: 0" in (HERE / "no_whole_number_pair_near_the_undisturbed_state_out.txt").read_text(encoding="utf-8")


def test_the_page_says_that_the_fork_was_not_one():
    out = (HERE / "three_settings_for_arrow_and_opposite_out.txt").read_text(encoding="utf-8")
    for s in ("products of up to 9: 1534 (three times two to the 9, less two: True); it is there: True; every product of one sign: True; those whose undoing is among them: [(-1, 0, 0, -1), (1, 0, 0, 1)]", "it is first made by 6 moves", "the first eleven are the web seat's: True", "they rise throughout: True", "ever back, at least: 0.3530", "within 26: 0.5455", "ever back within 60 steps: 0.3018"): assert s in out, s
    for s in ("## 7. The sign in October, and a fork that was not one", "It named B1482 and B1662 as its ground and had not opened them again.", "| **to add, and to negate both** | **there at one step, as one move more** | **no add can be undone** |", "**The chance ever to be back is at least 0.353,**", "should read *at least about.*", "**That a walk gets away does not by itself show that order matters.**", "*No page of December names B1481.*", "and nothing here touches that ruling.*"): assert s in PAGE, s


def test_the_page_lays_the_two_hands_side_by_side_and_says_who_tried_the_joint():
    out = (HERE / "an_odd_run_twice_never_carries_the_sign_out.txt").read_text(encoding="utf-8"); assert "all 1023 runs of up to ten moves, taken twice, are histories without the opposite, each its own mirror image; and the run and its opposite give the same one" in out and "the tick taken twice is the word LR" in out
    out = (HERE / "the_drift_ends_in_a_hand_by_another_road_out.txt").read_text(encoding="utf-8"); assert out.count("the web seat's row: True") == 4 and "1 closed history, the same as L R: True" in out and "not when read backwards: 0" in out
    for s in ("## 8. The two hands side by side: by reading, with one small count, and attacked by nobody", "| does it carry the opposite? | yes | **never** |", "It does not try the joint.*", "**Against it, main's own.**", "is taken here from the words of the two pages and is not checked.", "**sm3 was asked to break this section (M146; in, row 2807): section 10.**", "## 9. The joint tried on the drift", "In the seat's words the joint is real and thin.*", "**And no lasting hand can be read from the state alone,**", "the rows for 2, 6, 8 and 10 steps are the seat's in every digit.*", "It is not the hand of a particle."): assert s in PAGE, s


def test_the_page_carries_what_its_second_hostile_reader_broke():
    for s in ("The table's rows stand, but for two that say too much; the sentence drawn from them is false.**", "*[FALSE: section 10.]*", "## 10. sm3's hostile reading of section 8 (M146, row 2807): the rows stand, the sentence drawn from them does not", "| so the two hands never sit on one history | **false, twice over** |", "*Tried on the smallest cases: L L R R", "*So the two hands are two, and neither gives the other.*", "*The wave equation has not been solved by main by another road.*", "This section was not told to the author as a result.", "Neither the web seat's page nor this one had named them.]*", "B2074 says of the SM seat's rule that it is B1951's in space.]*"): assert s in PAGE, s


def test_the_page_names_the_listening_seats_as_the_first():
    for s in ("the count of this section was a theorem of the listening seats' since 2 December", "Main had read that page by its summary.]*", "five kinds under the two mirrors, the exchange and reading backwards", "through all eight ways of putting spin on L L R R"): assert s in PAGE, s
