"""A control that must fail: with the phase a half in place of the quarter (X = -U) the turn has order 3, not 12, so the statement
'the order of the turn on the state equals lcm(3, 4, 6)' is false there. Exits 1 if the planted phase is detected as it must be."""
import sys, importlib.util, pathlib, io, contextlib
spec = importlib.util.spec_from_file_location("k6_decisive", pathlib.Path(__file__).resolve().parent / "decisive.py")
m = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(m)
planted = m.order(tuple(-x for x in m.U))          # the planted error: the phase a half
if planted != 12:
    print("control: with the phase a half the turn has order %d, not 12: the check can fail" % planted); sys.exit(1)
print("control did not fail: the check cannot tell the two phases apart"); sys.exit(0)
