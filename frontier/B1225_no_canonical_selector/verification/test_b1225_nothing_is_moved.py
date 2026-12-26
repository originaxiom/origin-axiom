"""B1225 (P-602): no value made of the seventeen atoms is moved, a planted odd atom is seen, and the exchange of roots is no symmetry of the kind that is meant."""
import pathlib, sys
import pytest
pytest.importorskip("mpmath"); HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import nothing_is_moved as n
def test_the_atoms_and_the_step():
    A = n.atoms(); assert len(A) == 17 and all(x.imag == 0 and x.real > 0 for x in A.values()) and n.moved(A, n.conj) == []
def test_the_planted_cases_move():
    A = n.atoms(); m = n.moved(dict(A, odd=n.mp.mpc(0, 1)/3), n.conj); assert m and all("odd" in k for k in m) and n.moved(A, n.other_root)
