"""M173: the share y11/y33 of the two like breaks if they are one turning, in the measure of the tables (LAB of going_round.py); and which sign the second break has in the turning of the heaviest, if nothing has a phase of its own.
python3 the_share.py light_block.json"""
import sys, json
import numpy as np
fz = sys.argv[1]; sys.argv = ["x"]
import going_round as R, corner as C, final as Fi
from moved import whole, SET
def J(j):
    m = np.arange(j, -j - 1, -1); p = np.diag(np.sqrt(j * (j + 1) - m[1:] * (m[1:] + 1)), 1); return [(p + p.T) / 2, (p - p.T) / 2j, np.diag(m).astype(complex)]
own, way = [np.kron(x, np.eye(3)) for x in J(.5)], [np.kron(np.eye(2), x) for x in J(1)]; tot = [a + b for a, b in zip(own, way)]; w, U = np.linalg.eigh(sum(x @ x for x in tot)); P = {.5: U[:, w < 2], 1.5: U[:, w > 2]}
unit = {j: (np.einsum("aij,aij->", np.conj(R.LAB[j, j]), R.LAB[j, j]).real / sum((np.abs(x) ** 2).sum() for x in J(j))) ** .5 for j in (.5, 1.5)}                       # the tables' like pairs, beside the label's own turning
def number(K, j): return (sum(np.trace(P[j].conj().T @ a @ P[j] @ P[j].conj().T @ b @ P[j]) for a, b in zip(K, tot)) / sum(np.trace(P[j].conj().T @ b @ b @ P[j]) for b in tot)).real / unit[j]
def rest(K, j): return max(np.abs(P[j].conj().T @ (a - number(K, j) * unit[j] * b) @ P[j]).max() for a, b in zip(K, tot))
for nm, K in (("the whole label's turning", tot), ("the own spin's alone", own), ("the direction's alone", way), ("own spin less half the direction", [a - b / 2 for a, b in zip(own, way)])): print("%-34s 1/2 with 1/2 %+.3f, 3/2 with 3/2 %+.3f; share %s (rest %.0e)" % (nm, number(K, .5), number(K, 1.5), "%+.3f" % (number(K, .5) / number(K, 1.5)) if abs(number(K, 1.5)) > 1e-9 else "without end", max(rest(K, j) for j in (.5, 1.5))))
# is LAB along the turning or against it: through the product of three, which knows the sign
trip = lambda M: sum(s * np.trace(M[a] @ M[b] @ M[c]) for a, b, c, s in ((0, 1, 2, 1), (1, 2, 0, 1), (2, 0, 1, 1), (0, 2, 1, -1), (2, 1, 0, -1), (1, 0, 2, -1))); sg = {j: np.sign((trip(R.LAB[j, j]) / trip(J(j))).real) for j in (.5, 1.5)}; print("the tables' like pairs beside the turning, sign for 1/2 %+d, for 3/2 %+d; handedness of the three %.0e" % (sg[.5], sg[1.5], max(abs((trip(R.LAB[j, j]) / trip(J(j))).imag) for j in sg)))
run, chi = "LFLFLFFF", "01"; tag, l0, l1, _ = C.CASES[run, chi]; Zb = json.load(open(fz))["%s %s" % (run, chi)]; real = lambda v: (lambda u: u.real / np.linalg.norm(u.real))(v / (lambda t: t / abs(t))(v[np.abs(v).argmax()])); a_, b_ = (np.array([real(np.array([complex(*x) for x in Zb[k]]).reshape(2, 2)[:, i]) for i in (0, 1)]) for k in ("VA", "VB"))
z = Fi.load("T_%s/time_%s_%s_d.pkl" % (run, chi, tag), "T_%s/time_%s_%s_e.pkl" % (run, chi, tag)); T = np.array(z["Ts"]); td, md, hd = Fi.split(z, "d"); c = np.array([whole(T, md[:, 0, 1 + j].imag, hd[:, 0, 1 + j].imag, 0., 0., l0, l1, .15, **dict(SET, hi=.41, n=3))[0] for j in (0, 1)])
C0 = a_ @ td[1:, 1:].T.imag @ b_.T; p = b_ @ td[1:, 0].real; ce = a_ @ c; k = td[0, 0].real * ce[0] / (C0[0, 0] * p[0]); print("the corner along the other entry %.2f X, along the lone one %.2f X (over the row); size with step %.4f, other entry %.4f" % (ce[0] / abs(p[0]), ce[1] / abs(p[0]), td[0, 0].real, C0[0, 0]))
print("the second break beside the first in the heaviest one's turning: %+.1f X times (y31 y11*)/(y33 y13*), all in the tables' measure" % k)
