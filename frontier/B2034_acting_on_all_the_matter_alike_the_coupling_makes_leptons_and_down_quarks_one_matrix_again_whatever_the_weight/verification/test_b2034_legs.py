"""B2034's lock: recomputed in exact fractions."""
import importlib.util, json, pathlib
from fractions import Fraction as Q
HERE = pathlib.Path(__file__).resolve().parent
S = importlib.util.spec_from_file_location("b2034_legs", HERE / "legs.py"); M = importlib.util.module_from_spec(S); S.loader.exec_module(M)


def test_only_unequal_weights_separate():
    for c in (Q(5, 2), Q(0), Q(7, 3)):
        assert M.table(c, (1, 1, 0))[0] == M.table(c, (1, 1, 0))[1]
        assert M.table(c, (0, 1, 0))[0] != M.table(c, (0, 1, 0))[1] and M.table(c, (1, 0, 0))[0] != M.table(c, (1, 0, 0))[1]
    (da, df), (la, lf) = M.table(Q(5, 2), (3, 11, 0)); assert da == la and lf-df == Q(5, 12)*8


def test_b2032s_case_is_the_five_bar_alone():
    (da, df), (la, lf) = M.table(Q(5, 2), (0, 1, 0)); assert (da/df*Q(1, 6), la/lf*Q(-1, 4)) == (Q(-3, 2), Q(-3, 2))      # -3/2 A + F/6 and -3/2 A - F/4, up to the sign
    assert (la+4*lf)/(da+4*df) == 3                                                                                        # the factor in the cusp, where F tends to 4 A


def test_the_file_says_the_same():
    d = json.loads((HERE / "legs.json").read_text()); assert all(v for k, v in d.items() if k != "table") and sum(r["one matrix"] for r in d["table"]) == 6
