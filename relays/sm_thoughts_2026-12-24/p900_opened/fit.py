import re, numpy as np
from math import erfc, erf
from scipy.optimize import least_squares
tau, rows = [], []
for l in open("far.txt"):
    if l.startswith("tau"): n = [float(x) for x in re.findall(r"-?\d+\.\d+", l)]; tau.append(n[0]); rows.append(n[8:])
tau, R = np.array(tau), np.array(rows)                             # columns: no phase, then the ten phases
print("the sum over runs = hand - sum over eigenvalues of sign * erfc(sqrt(tau) |lambda|); fitted with one lowest eigenvalue:")
for k in range(R.shape[1]):
    y = R[:, k]; s = np.sign(y[-1]); f = lambda p: p[0] - np.array([erfc(np.sqrt(t) * p[1]) for t in tau]) - s * y
    r = least_squares(f, [.5, .5]); print("  %-9s hand %+.4f, lowest eigenvalue %.3f, misfit %.1e" % ("no phase" if k == 0 else "phase %d" % k, s * r.x[0], r.x[1], abs(r.fun).max()))
