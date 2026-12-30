"""B2143: an odd run keeps a sign or has an odd trace; an odd number of phases has none of even order; five letters part as three and two alone; the controls; the kept output; the page."""
import itertools, math, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8"); sys.path.insert(0, str(HERE))
import all_that_is_allowed as E


def test_a_ring_keeps_no_even_root():
    R = E.rings(15); assert len(R) == 11
    for t, A in R.values():
        ph = E.phases(A); assert A[0][0] * A[1][1] - A[0][1] * A[1][0] == -1 and t % 2 == 1 == len(ph) % 2 and len(ph) == t and all(math.lcm(p.denominator, q.denominator) % 2 == 1 for p, q in ph)
    assert len(E.phases(((0, 1), (1, 2)))) == 2                                                             # control: an even trace keeps a sign


def test_five_letters_by_hand_and_by_count():
    two = lambda N, n: {k for k in range(1, N) for p in range(1, n) if k * p % n == 0}                       # k letters carry p, N - k carry none
    assert all(two(5, n) <= {3} for n in range(3, 100, 2)) and two(5, 9) == two(5, 3) == {3} and two(5, 7) == set()
    assert two(5, 2) == {2, 4} and two(5, 4) == {2, 4} and two(5, 6) == {2, 3, 4}                            # controls: with even roots four and one is there as well
    assert two(4, 3) == {3} and two(6, 15) == {3, 5} and two(7, 15) == {3, 5, 6}                             # other numbers of letters part too
    for n in (3, 5, 9, 15): assert {g for (g, q), v in E.partings(5, n).items() if q and len(g) == 2} == ({(3, 2)} if n % 3 == 0 else set())


def test_it_is_one_of_many_if_nothing_stands_alone():
    P = E.partings(5, 3); assert sum(P.values()) == 81 and sum(v for (g, q), v in P.items() if g == (3, 2)) == 20 and sum(v for (g, q), v in P.items() if g == (2, 2, 1)) == 30


def test_the_kept_output():
    out = subprocess.run([sys.executable, "-B", "all_that_is_allowed.py"], cwd=HERE, capture_output=True, text=True, timeout=300); assert out.returncode == 0 and out.stdout == (HERE / "all_that_is_allowed_out.txt").read_text(encoding="utf-8")


def test_without_two_groups_there_are_other_ways():
    """sm3's hostile reading (row 2711)"""
    import more_than_two_groups as M
    A = {o: M.ways(o) for o in range(3, 26, 2)}; assert A[3] == {(2, (3,)): 20, (3, (1, 1)): 20, (1, (2, 2)): 30} and (2, (2, 1)) in A[5]
    assert all(((2, (3,)) in w) == (o % 3 == 0) and {k for k in w if len(k[1]) == 1} <= {(2, (3,))} and (4, (1,)) not in w for o, w in A.items())
    assert E.partings(5, 3)[((4, 1), 0)] == 10                                                                    # control: if nobody has to hear nothing, four and one is there
    out = subprocess.run([sys.executable, "-B", "more_than_two_groups.py"], cwd=HERE, capture_output=True, text=True, timeout=120); assert out.returncode == 0 and out.stdout == (HERE / "more_than_two_groups_out.txt").read_text(encoding="utf-8")


def test_the_page():
    for s in ("The ring keeps no phase of even order", "That there are just two groups is a wish of its own.", "**The run does not.**", "**The five does not.**", "easy arithmetic meets small numbers often", "0 of 19"): assert s in PAGE, s
