import json, subprocess, sys, time
import numpy as np
from prep import triple, dot
T = int(sys.argv[1]); rng = np.random.default_rng(900); AA = [np.pi / 4, 3 * np.pi / 4, np.pi / 3, np.pi / 2, 2 * np.pi / 3, .4 * np.pi, .8 * np.pi]
c1, c2, c3, d = np.array([1, 1, 1]), np.array([1, 0, -1]), np.array([0, 1, 0]), np.array([1, 1, 0]); assert (c1 + c2 + c3 == 2 * d).all()
out = []
for A in AA:
    a, b, c = triple(A); u = -dot(b) @ dot(a); assert abs(np.trace(u) / 2 - np.cos(A)) < 1e-12; out.append("%.17g %s" % (A, " ".join("%.17g %.17g" % (x.real, x.imag) for x in u.ravel())))
P = dot(triple(np.pi / 4)[2]); out.append(" ".join("%.17g %.17g" % (x.real, x.imag) for x in P.ravel())); phases = []
r = lambda x: x - np.round(x)
while len(phases) < 10:
    x = rng.uniform(-.5, .5, 3); w = x.sum() / 2 + (len(phases) % 2) / 2                                                    # x_i = the phase at end i, w = the phase of the odd loop d, 2 w = the sum
    if abs(x).max() > .33 or (len(phases) < 6 and abs(x).max() < .1): continue
    th = np.linalg.solve(np.array([c1, c3, d], float), np.array([x[0], x[2], w])); assert abs(r(th @ c2 - x[1])) < 1e-9; phases.append((x, w, th)); out.append(" ".join("%.17g" % t for t in th))
open("input.txt", "w").write("\n".join(out)); t0 = time.time(); print(subprocess.run(["./runs", str(T)], capture_output=True, text=True).stdout, end=""); print("%.0f s" % (time.time() - t0))
om = [2 * np.arccos((.5 - np.cos(A)) / np.sqrt(1 - np.cos(A))) / (2 * np.pi) for A in AA]; print("B2055's area:", " ".join("%8.5f" % x for x in om))
print("which of the two cubes (my prediction: the sign):", [len(phases[i][0]) and i % 2 for i in range(10)]); print("largest phase at an end:", [round(float(abs(p[0]).max()), 2) for p in phases])
