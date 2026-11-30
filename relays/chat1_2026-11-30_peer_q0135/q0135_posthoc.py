"""Post hoc, after q0135_check.py's run 1 (written after its output was read): the least sigma_2 / sigma_3 found by
P5's own search, and the floor f(r), at every r of P5's grid, to say where the floor is close to the least found.
Same seeds and search as P5, so the same values; not a condition, nothing here is decisive."""
import importlib.util
import pathlib
import sys

here = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("q0135_check", here / "q0135_check.py")
sys.argv = ["q0135_check.py"]
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
rep = {}
C.p5(None, rep)
for (r, m, fr) in sorted(rep["P5 margins"]):
    print("r %.6f  least found %.6f  floor %.6f  least - floor %.6f" % (r, m, fr, m - fr))
pos = [(r, m, fr) for (r, m, fr) in rep["P5 margins"] if fr > 0]
print("where the floor is positive (%d values): the least ratio of least found to floor %.4f, at r %.6f"
      % (len(pos), min(m / fr for (r, m, fr) in pos), min(pos, key=lambda t: t[1] / t[2])[0]))
