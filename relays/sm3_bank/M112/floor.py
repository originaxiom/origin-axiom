"""M112: the floor under R, from my own waves (EXPECT_M112).
python3 floor.py DIRECTORY RUN [RUN ...] [--control]     DIRECTORY as for M74 (make.py there)
p = step, step, bending without the sign (the heavy row);  C = step with a bending of each kind;  R(c) = |C p^| / |c^ across . C p^ across|
Whatever the corner c is, R is at least |C p^| / |C p^ across|.  The control claims a floor a tenth higher: exit 1."""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
M74 = os.path.join(HERE, os.pardir, "M74")
src = open(os.path.join(M74, "waves.py")).read()
src = src.replace("os.path.dirname(os.path.abspath(__file__))", repr(M74)).replace('CONTROL = "--control" in sys.argv', "CONTROL = False")
src = src.replace("        rows.append((nm, q, (s_ - n_) * n_ / d_))", "        rows.append((nm, q, (s_ - n_) * n_ / d_)); KEEP.append((nm, q, v.copy(), T.copy()))")
src = src.replace('print("run, kept sign', 'KEEP = []\nprint("run, kept sign').replace("sys.exit(0 if ok else 1)", "")
exec(src)
CONTROL = "--control" in sys.argv
name = {(0, 1): "b", (1, 0): "a", (1, 1): "ab"}
good = True
print()
for (nm, q, v, T) in KEEP:
    p = v / np.linalg.norm(v)
    x = np.array([-p[1], p[0]])
    a, b = T @ p, T @ x
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    ang = np.degrees(np.arccos(abs(a @ b) / na / nb))
    rng = np.random.default_rng(1)
    c = rng.normal(size=(200000, 2)) + 1j * rng.normal(size=(200000, 2))
    c /= np.linalg.norm(c, axis=1)[:, None]
    R = na / abs(-c[:, 1] * b[0] + c[:, 0] * b[1])
    fl = na / nb * (1.1 if CONTROL else 1)
    good &= bool(R.min() >= fl * (1 - 1e-12))
    print("%-9s %-2s  |p| %.4f  |C p^| %.4f  |C p^ across| %.4f  angle between %6.2f  FLOOR %.4f   200,000 corners: least %.4f, middle %.4f" % (nm, name[q], np.linalg.norm(v), na, nb, ang, fl, R.min(), np.median(R)))
print("no corner goes under the floor:", good)
sys.exit(0 if ok and good else 1)
