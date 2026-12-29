"""M168, the reason for R below one, on the waves.  1. how much of the closed step taken twice (its part of spin two) is the light bending that the row picks out; 2. that a bending of Q does not see the step crossed with itself, at any place; 3. so that C p is what the rest makes: C p = - (rest)/p.
python3 why_below_one.py RUN chi nq nr top"""
import sys
import numpy as np
run, chi, nq, nr, top = sys.argv[1:6]; src = open("letter_by_time.py").read(); src = src[:src.index("def full(c1, c2")]; sys.argv = ["x", run, chi, nq, nr, top, "1.0"]; exec(src)
step = {1: M.step.astype(complex)}; twice = yuk(1.5, .5, step, H)[2]                                                              # the step met by what gives mass, label 3/2, spin 2: the step taken twice
B = [P.bend[:, i] for i in (0, 1)]; A = [M.bend[:, i] for i in (0, 1)]; dot = lambda x, y: (w[:, None] * x.conj() * y).sum(); p = np.array([dot(b, twice) for b in B]); norm = dot(twice, twice).real; pn = np.linalg.norm(p); Bp = sum(q * b for q, b in zip(p, B)) / pn; rest = twice - pn * Bp
joined = lambda f: yuk(1.5, 1.5, {2: f}, H)[2]; whole_ = np.array([dot(a, joined(twice)) for a in A]); place = np.abs(joined(twice)).max() / np.abs(joined(Bp) * pn).max(); Cp = np.array([dot(a, joined(Bp)) for a in A]); left = np.array([dot(a, joined(rest)) for a in A])
print("%-9s %s | of the step taken twice the light bending is %.2f | the step taken twice, crossed with the step: %.0e at any place (beside its light part alone), summed with a bending of Q %.0e | C p %s, by the rest %s | |C p|/p = %.3f" % (run, chi, pn ** 2 / norm, place, np.abs(whole_).max(), np.round(np.abs(Cp), 4).tolist(), np.round(np.abs(left) / pn, 4).tolist(), np.linalg.norm(Cp) / pn))
