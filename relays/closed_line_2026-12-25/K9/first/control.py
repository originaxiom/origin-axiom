"""A control that must fail: the number of the state's hand is planted wrong, -1 counted as the one hand and not as the other (as if both kinds of wave had
one hand). Then five things no longer leave exactly one field in four dimensions. Exits 1 when that is seen."""
import importlib.util, pathlib, sys
s = importlib.util.spec_from_file_location("k9_first", pathlib.Path(__file__).resolve().parent / "decisive.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
true = [k for k in (0, 2, 4) if m.stands([1] * k + [0] * (5 - k), 2, 4, m.setup(2))]
old = m.form
def planted(exps, order, top, p, w, x):                 # every state has the hand 1: the same as no field at all
    return old([0] * len(exps), order, top, p, w, x)
m.form = planted
wrong = [k for k in (0, 2, 4) if m.stands([1] * k + [0] * (5 - k), 2, 4, m.setup(2))]
if true == [0] and wrong != [0]: print("control: with the hand planted wrong the fields that stand for five things are %s and not %s: the check can fail" % (wrong, true)); sys.exit(1)
print("control did not fail"); sys.exit(0)
