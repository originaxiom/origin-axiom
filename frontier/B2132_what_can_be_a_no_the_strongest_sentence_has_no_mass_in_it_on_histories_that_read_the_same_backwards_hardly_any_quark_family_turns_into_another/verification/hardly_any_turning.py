"""B2132, section 1: sm3's sentence (M107, row 2602) by tables of main's own.  Rows: Q's step and two bendings that carry the sign; columns: the size and two bendings that do not; labels 1/2, 3/2, 3/2.
The charge: 1/2 meets 3/2 freely, like labels only by a small number eps.  The reversal, where a history is its own reverse: the lone bendings meet each other only.  What the force puts once round, X c, stands where the bendings meet the size.
How much of one u-family is in another d-family: the left turnings of the one against the other. Kept: what is there at once is the heavier, for u and for d alike (else the first and the second change places).   python3 hardly_any_turning.py"""
import numpy as np
rng = np.random.default_rng(2602)
def table(eps, X, own, point):
    size = lambda: rng.uniform(.5, 1.5) * (lambda v: v / np.hypot(*v))(rng.normal(size=2)); p, c = size(), size(); like = rng.normal(size=(3, 3)); Y = np.zeros((3, 3))
    if own: p, c = np.array([rng.uniform(.5, 1.5), 0]), np.array([rng.uniform(.5, 1.5), 0]); like[1, 2] = like[2, 1] = like[0, 2] = like[2, 0] = 0
    Y[0, 1:], Y[1:, 0] = p, X * c; Y[0, 0] += eps * like[0, 0]; Y[1:, 1:] += eps * like[1:, 1:]
    return Y
def left(Y): w, U = np.linalg.eigh(Y @ Y.T); return U[:, ::-1], np.sqrt(np.abs(w[::-1]))
def weight(point):
    """a weight at the points on Q alone, the same for u and d but not for their partners: it joins the two bendings"""
    H = np.eye(3); a = rng.normal(size=(2, 2)); H[1:, 1:] += point * (a + a.T) / 2; w, V = np.linalg.eigh(H); return V @ np.diag(w**-.5) @ V.T
def turning(eps, X, own, point=0., n=4000):
    out = []
    for _ in range(n):
        K = weight(point); ks = [weight(point) for _ in range(2)]; U, u = left(K @ table(eps, X, own, point) @ ks[0]); D, d = left(K @ table(eps, X, own, point) @ ks[1]); V = np.abs(U.T @ D)
        out.append([V[0, 1], V[0, 2], V[1, 2], d[2] / d[0]])
    return np.median(out, axis=0), np.quantile(out, .9, axis=0)
if __name__ == "__main__":
    print("X = 0.1.  middle of 4,000 draws (nine in ten below): heaviest with second, heaviest with third, second with third by weight; the lightest d over the heaviest")
    for name, eps, own, pt in (("its own reverse, no like labels at all", 0., True, 0.), ("its own reverse, eps 0.001", 1e-3, True, 0.), ("its own reverse, eps 0.01", 1e-2, True, 0.), ("the same as the second, a weight of 0.01 at the points", 1e-3, True, .01), ("the same, a weight of 0.1", 1e-3, True, .1), ("not its own reverse, eps 0.001", 1e-3, False, 0.)):
        m, q = turning(eps, .1, own, pt); print("   %-54s %s" % (name, "  ".join("%.1e (%.1e)" % z for z in zip(m, q))))
