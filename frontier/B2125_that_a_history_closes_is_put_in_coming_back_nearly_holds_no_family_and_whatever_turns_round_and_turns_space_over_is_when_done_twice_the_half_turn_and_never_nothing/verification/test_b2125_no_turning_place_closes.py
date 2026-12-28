"""B2125: a turning round that turns the space over is, done twice, the half turn; of the four places that it leaves a sign by itself is heard on two; what the turn makes of them is in `folded`."""
import importlib.util
import pathlib
from itertools import product

p = pathlib.Path(__file__).resolve().parent / "no_turning_place_closes.py"
s = importlib.util.spec_from_file_location(p.stem, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)


def test_done_twice_it_is_the_half_turn():
    seen, over, kept, bad = m.run(6, 7)
    assert seen > 40 and over > 5 and kept > 20 and bad == []


def test_it_really_carries_the_history_into_itself_backwards():
    """and the control: the exchange alone does not, on one add"""
    w = m.matrix("lr", 0); found = m.reversers(w, 5); assert found
    for n in found: assert m.mul(m.mul(n, w), m.inv(n)) == m.inv(w)
    one = m.matrix("llr", 0); assert m.mul(m.mul(m.P, one), m.inv(m.P)) != m.inv(one)


def test_two_of_four_lines_hear_any_sign_but_none():
    for sign in product((1, -1), repeat=2): assert len(m.lines_that_hear(sign)) == (0 if sign == (1, 1) else 2)


def test_folded_there_are_three_lines_and_the_two_ends_hear_the_sign():
    """sm3's mend of section 3; and the control: the exchange, which is no such turn, keeps its places otherwise"""
    turns = m.quarter_turns(25); assert len(turns) > 100
    for n in turns: assert m.mul(n, n) == m.OPP and m.folded(n) == (1, 2, [0, 0], [1, 1], 1)
    assert m.folded(m.P)[4] != 1
