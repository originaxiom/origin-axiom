"""The SM seat's T = R L, made again by main from the shape of the tables alone; made-up numbers, no history, nothing measured.
d-table: heavy row p on the two bendings, corner c, and count * C where the bendings meet.  By hand: T = count |C p^|/|p|, L = count |c_across C p_across|/|p|, so T/L = R has no count in it.
It holds to first order in the count and as long as the middle one is light beside the heaviest: the departure should go as (middle over heaviest) squared, and not with the count."""
import numpy as np
across = lambda v: np.array([-v[1], v[0]]) / np.hypot(*v)
def departure(m, eps, n=3000):
    rng = np.random.default_rng(2608); worst = 0.
    for _ in range(n):
        a, b = rng.uniform(0, 2 * np.pi, 2); p, c = np.array([np.cos(a), np.sin(a)]), m * np.array([np.cos(b), np.sin(b)]); C = rng.normal(size=(2, 2)); R = np.hypot(*(C @ p)) / abs(across(c) @ C @ across(p))
        if R > 20: continue
        Y = np.zeros((3, 3)); Y[0, 1:] = p; Y[1:, 0] = c; Y[1:, 1:] = eps * C; U, s, _ = np.linalg.svd(Y); worst = max(worst, abs(np.hypot(U[1, 0], U[2, 0]) / (s[2] / s[0]) / R - 1))
    return worst
if __name__ == "__main__":
    for m in (.3, .1, .03):
        print("middle over heaviest %.2f (squared %.1e): largest departure of T/L from R, count 1e-5: %.1e, count 1e-6: %.1e" % (m, m * m, departure(m, 1e-5), departure(m, 1e-6)))
    rng = np.random.default_rng(1); r = []
    for _ in range(20000):
        a, b = rng.uniform(0, 2 * np.pi, 2); p, c = np.array([np.cos(a), np.sin(a)]), np.array([np.cos(b), np.sin(b)]); C = rng.normal(size=(2, 2)); r.append(np.hypot(*(C @ p)) / abs(across(c) @ C @ across(p)))
    r = np.array(r); q = np.mean(r < .6); print("R at random: middle %.2f, one in twenty above %.0f, below 0.6 in %.3f, four in a row 1 in %.0f" % (np.median(r), np.quantile(r, .95), q, q ** -4))
