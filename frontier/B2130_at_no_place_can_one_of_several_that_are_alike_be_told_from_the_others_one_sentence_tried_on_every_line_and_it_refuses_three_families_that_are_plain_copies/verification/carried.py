"""sm3's M105, by main: what turnings of the label alone go with everything that a way round does to it?  Numbers of free complex matrices that go with the group's turnings.   python3 carried.py"""
import numpy as np
rng = np.random.default_rng(105)
def free(gs): n = 3; M = np.vstack([np.kron(g, np.eye(n)) - np.kron(np.eye(n), g.T) for g in gs]) if gs else np.zeros((1, 9)); return 9 - np.linalg.matrix_rank(M, tol=1e-9)
def turn(a, x): a = np.array(a) / np.linalg.norm(a); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]]); return np.eye(3) + np.sin(x) * K + (1 - np.cos(x)) * K @ K
if __name__ == "__main__":
    half = [np.diag(d) for d in ((1, -1, -1), (-1, 1, -1), (-1, -1, 1))]
    for name, gs in (("nothing carries it: plain copies", []), ("three ticks: half turns about three axes", half), ("one tick with an axis: a third of a turn as well", [turn((1, 1, 1), 2 * np.pi / 3)]), ("the half turns and the third together", half + [turn((1, 1, 1), 2 * np.pi / 3)]), ("curved in one plane: every turn about one axis", [turn((0, 0, 1), .7)]), ("evenly curved: small squares in two planes", [turn((0, 0, 1), .01), turn((1, 0, 0), .01)])): print("%-52s %d free" % (name, free(gs)))
