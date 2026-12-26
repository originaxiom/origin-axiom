"""B2101: the program; which changes have an opposite that is a change, for four, five and six letters; the hand and the degree; none of the scalars is left alone by the known forces; the seal."""
import hashlib, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8')
import what_has_room as r
def test_the_program():
    p = subprocess.run([sys.executable, '-B', str(HERE/'what_has_room.py')], capture_output=True, text=True, timeout=600); assert p.returncode == 0 and p.stdout == (HERE/'what_has_room_out.txt').read_text(encoding='utf-8')
def test_only_a_letter_for_a_letter_has_an_opposite():
    for n in (3, 4, 5): assert all((b == a if k == 1 else b == 0) for k, (a, b) in r.opposite_is_a_change(n).items())
def test_the_list():
    for signed, force, no in ((False, 24, 40), (True, 12, 52)):
        R = r.room(signed); n = {x: sum(sum(W.values()) for (y, _, _), W in R.items() if y == x) for x in ('force', 'scalar', 'no room')}; assert n == {'force': force, 'scalar': 65, 'no room': no}
        assert all((k % 2 == 0) == (p % 2 == 1) for (_, k, p) in R) and {k for (x, k, p) in R if x == 'scalar'} == {0, 2, 4}                    # every letter turned: degree and letters are odd together
        assert not any(d == 1 and t == 1 and y == 0 for (x, _, _), W in R.items() if x == 'scalar' for (d, _, t, y) in r.ws.w.kinds(W))
def test_the_seal():
    (f,) = (HERE/'sealed').glob('*.md'); assert hashlib.sha256(f.read_bytes()).hexdigest() in PAGE
