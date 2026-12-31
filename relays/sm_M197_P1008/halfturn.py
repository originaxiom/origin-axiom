"""Why at a sign N alone decides: the history's half-turn J, a to a^-1 and b to b^-1, made to leave the rim C = a b a^-1 b^-1 as it is (by b a before and behind). It goes with the run
done twice exactly. In the room it is a plain shift along the line of C, half as far as C, and does nothing to the two directions across that line.
What must come out on every room: J J = 1; the trace of J on space and time 0, and on the eight 0 at no phase and at every sign. So it is 0 on the four that are not empty.
What is seen at the rim is a displacement across the line of C (two numbers), and what can stand in the way of a pair, beside N, is one too. J treats them alike, by one sign; and since its
trace on the four is 0, it gives the two that are left the other sign. So what stands in the way would have to be its own minus: it is nought, and N alone is left.
Then: at the phases where N is nought and that are no signs, is it so for every closing angle, or for the whole round only?"""
import json, os, sys, warnings
for f in ("sm_M191_B2144", "sm_M196_P1007"): sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", f))
import numpy as np
warnings.simplefilter("ignore")
import one_alone as O
rooms = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "shapes65.json"))); inv = np.linalg.inv; I = np.eye(2); far = [0.] * 5
for o in rooms:
    A, B = O.pair(np.array([complex(*v) for v in o["X"]])); M = np.vstack([np.kron(inv(A), I) - np.kron(I, A.T), np.kron(inv(B), I) - np.kron(I, B.T)]); u, d, v = np.linalg.svd(M); J = v[-1].conj().reshape(2, 2); J = J / np.sqrt(np.linalg.det(J) + 0j)
    LJ, LA, LB = O.lorentz(J), O.lorentz(A), O.lorentz(B); C = LA @ LB @ inv(LA) @ inv(LB); K = LB @ LA @ LJ; w, V = np.linalg.eig(C); across = V[:, np.abs(w - 1) < 1e-6]; assert across.shape[1] == 2
    f = [d[-1], np.abs(LJ @ LJ - np.eye(4)).max(), abs(np.trace(LJ)), min(np.abs(K @ K - C).max(), np.abs(K @ K - inv(C)).max()) / np.abs(C).max(), np.abs(K @ across - across).max()]
    for x, y in ((0, 0), (0, 1), (1, 0), (1, 1)): f[2] = max(f[2], abs(np.trace(-LJ @ inv((-1.) ** x * LA)) + np.trace(-LJ @ inv((-1.) ** y * LB))))
    far = [max(p, q) for p, q in zip(far, f)]
print("on all %d rooms: J is found to %.0e; J J = 1 to %.0e; its traces are nought to %.0e; made to keep the rim it is, done twice, the rim or its way back, to %.0e; and across the line it does nothing, to %.0e" % (len(rooms), *far)); ok = max(far) < 1e-7
def N_at(run, v, sg, x, y, t):
    G, A, B, _, _ = O.turn(run, v, sg); T = O.lorentz(G) @ O.CONJ; M, N = np.exp(2j * np.pi * x / t) * O.lorentz(A), np.exp(2j * np.pi * y / t) * O.lorentz(B); DA, DB = np.hstack([np.eye(4), np.zeros((4, 4))]), np.hstack([np.zeros((4, 4)), np.eye(4)])
    for m in run:
        DC, C = DB + N @ DA, N @ M; M, N, DA, DB = (M, C, DA, DC) if m == "L" else (C, M, DC, DA)
    return np.trace(np.vstack([T @ DA, T @ DB]))
import shapes65 as H
from shapes import letters, solve
for r, (x, y), t in (((1, 1, 1, 2, 2), (0, 6), 24), ((1, 1, 1, 1, 2), (8, 4), 16)):
    run = letters(r); v, sg = next(H.open_shape(r)); k = -2.; out = []
    for goal in (-2.5, -3., -3.5, -4.):
        while abs(k - goal) > 1e-9: k = max(goal, k - .05); v, res = solve(run, v, sg, k)
        out.append(N_at(run, v, sg, x, y, t))
    print("rows %s at %s of %d, N on the way to the whole round: %s, and there 0" % (",".join(map(str, r)), (x, y), t, "  ".join("%+.1f%+.1fi" % (n.real, n.imag) for n in out))); ok &= min(abs(n) for n in out) > 1
print("AS SAID" if ok else "NOT AS SAID"); sys.exit(0 if ok else 1)
