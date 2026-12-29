"""B2126, section 3: agy-002 (M192) has it that a weight of matter's own at the two special points, unlike for the ten and the five-bar, takes the long relation away; the SM seat (row 2525) that it does no harm unless it turns the label.
Main: tables of the form that the page gives. Rows: Q and L, the closed step and two bendings that carry the sign; columns: d and e, the size and two bendings that do not. Without the term d and e differ by one number rho on the heavy row only (B2126, sections 1 and 2).
At a point the step has an odd spin, a bending an even one, the size none: a weight that does not hear the label by itself joins no step with a bending and no size with a bending. d has z10 on its rows and z5 on its columns, e the other way about.   python3 a_term_at_a_point.py"""
import numpy as np
rng = np.random.default_rng(192)
def root(H): w, V = np.linalg.eigh(H); return V @ np.diag(w**-.5) @ V.T
def weight(z, one, B): K = np.eye(3); K[0, 0] += z * one; K[1:, 1:] += z * B; return root(K)
def gram(): A = rng.normal(size=(2, 2)); return A @ A.T / 2
def draw(light):
    """a table with a heavy row and a light block, singular values light and 30 x light of the block"""
    Q1, _ = np.linalg.qr(rng.normal(size=(2, 2))); Q2, _ = np.linalg.qr(rng.normal(size=(2, 2))); Y = np.zeros((3, 3)); Y[0] = rng.normal(size=3); Y[1:, 1:] = Q1 @ np.diag([light, 30 * light]) @ Q2; return Y
def pair(eps, light, blocks=True):
    Y = draw(light); a, b = abs(rng.normal(size=2)); Ht, Hu = gram(), gram(); zt, zf = 3.6 * eps, 2.4 * eps
    if blocks: d = weight(zt, a, Ht) @ Y @ weight(zf, b, Hu); e = weight(zf, a, Ht) @ Y @ weight(zt, b, Hu)
    else:
        A, B = rng.normal(size=(3, 3)), rng.normal(size=(3, 3)); A, B = A @ A.T / 3, B @ B.T / 3; k = lambda z, H: root(np.eye(3) + z * H); d, e = k(zt, A) @ Y @ k(zf, B), k(zf, A) @ Y @ k(zt, B)
    return np.linalg.svd(d, compute_uv=False), np.linalg.svd(e, compute_uv=False)
if __name__ == "__main__":
    print("how far the lightest d-kind and the lightest e-kind come apart, as a share of themselves (middle of 400 draws); the term's size beside matter's own weight, and how light the lightest is beside the heavy row")
    for blocks in (True, False):
        print("a weight that joins only like with like at the point" if blocks else "any weight at all")
        for eps in (1e-1, 1e-2, 1e-3): print("   term %.0e:" % eps, "  ".join("lightest %.0e: %.1e" % (light, np.median([abs(np.log(a[2] / b[2])) for a, b in (pair(eps, light, blocks) for _ in range(400))])) for light in (1e-2, 1e-3, 1e-4, 1e-5)))
