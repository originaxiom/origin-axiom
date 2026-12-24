# the whole of the unturned runs with the quarter turn laid over them: the sum over the runs, damped, for the character the tick keeps (all three ends on the wall) and one it does not (one end)
import subprocess, sys, os
import numpy as np
sys.path.insert(0, "/tmp/claude-0/s/700799678628/scratchpad/w90"); from prep import triple, dot
c1, c2, c3, d = np.array([1, 1, 1]), np.array([1, 0, -1]), np.array([0, 1, 0]), np.array([1, 1, 0]); out = []
for A in [np.pi / 4] * 7:
    a, b, c = triple(A); u = -dot(b) @ dot(a); out.append("%.17g %s" % (A, " ".join("%.17g %.17g" % (x.real, x.imag) for x in u.ravel())))
P = dot(triple(np.pi / 4)[2]); out.append(" ".join("%.17g %.17g" % (x.real, x.imag) for x in P.ravel()))
cases = [("kept", (.5, .5, .5), .25), ("kept, other hand", (.5, .5, .5), .75), ("one end", (.5, 0, 0), .25), ("one end, other hand", (.5, 0, 0), .75), ("no phase", (0, 0, 0), 0.), ("no phase, other hand", (0, 0, 0), .5),
         ("just inside", (.48, .48, .48), .72), ("one crossed", (-.48, .48, .48), .24 + 0.), ("two crossed", (-.48, -.48, .48), -.24), ("all crossed", (-.48, -.48, -.48), -.72)]
for _, x, w in cases: assert abs((2 * w - sum(x)) % 1) < 1e-9 or abs((2 * w - sum(x)) % 1 - 1) < 1e-9; out.append(" ".join("%.17g" % t for t in np.linalg.solve(np.array([c1, c3, d], float), np.array([x[0], x[2], w]))))
os.makedirs("run2", exist_ok=True); open("run2/input.txt", "w").write("\n".join(out)); r = subprocess.run(["../runs", "6000"], cwd="run2", capture_output=True, text=True).stdout.splitlines()
print("tau:", [l.split("|")[0].split()[1] for l in r[1:]])
for k, (n, x, w) in enumerate(cases): print("%-22s" % n, " ".join("%8.4f" % float(l.split("phases")[1].split()[k]) for l in r[1:]))
