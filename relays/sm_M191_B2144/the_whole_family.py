"""M191, 1: main's theorem (B2144, section 4) for rows 1, 1, m - 1, tried another way and for every phase that the run keeps, signs and all.
By hand: the run gives a -> b a^m b a^(m-1), b -> a b a^(m-1). Once along the line is a^m, and b turns the line over; so on the surface a^m and c^m are nothing, with c = a^-1 b b, and the turn takes a to b b a^-1 and b to a b a^-1.
Changes of shape: what a and b do to the surface's three small motions is free (6), less the empty choices (3), less one for each of the points of a and of c at which some small motion stands still with the phase.
python3 the_whole_family.py [greatest m]      --control: a and c turn against each other"""
import sys
import numpy as np
import light_with_a_direction as M
BAD = "--control" in sys.argv
def tried(m):
    run = "L" * (m - 2) + "FFF"; assert M.words(run) == ("b" + "a" * m + "b" + "a" * (m - 1), "ab" + "a" * (m - 1))                                   # what is said by hand of the run
    s2, c2 = np.sin(np.pi / m) ** 2, np.cos(np.pi / m) ** 2; h = np.arccosh((2 + 2.5 + 2 * c2) / (2 * s2)) / 2; rot = lambda p, w: np.diag([np.exp(p / 2), np.exp(-p / 2)]) @ np.array([[np.cos(w), -np.sin(w)], [np.sin(w), np.cos(w)]]) @ np.diag([np.exp(-p / 2), np.exp(p / 2)])      # a and c turn by an m-th of a round about two points, the same way
    a, c = rot(-h, np.pi / m), rot(h, (-1 if BAD else 1) * np.pi / m); G = (1 if BAD else -1) * a @ c; y = np.sqrt(np.trace(G) - 2); b = (G - np.eye(2)) / y; inv = np.linalg.inv; Sh = (inv(G) + np.eye(2)) / np.sqrt(np.trace(G) + 2); T = a @ Sh; ad = M.small
    err = lambda x, z: min(np.abs(x - e * z).max() for e in (1, -1)) / np.abs(z).max(); t, ph = M.phases(run); out = {}
    ok = max(err(b @ b, a @ c), err(T @ a @ inv(T), b @ b @ inv(a)), err(T @ b @ inv(T), a @ b @ inv(a)), err(T @ T, np.eye(2))) < 1e-8 and np.linalg.det(b) < -.99 and abs(np.trace(T)) < 1e-8 and np.linalg.det(T) > .99
    near = {"a": ad(rot(0, np.pi / m)), "c": ad(rot(0, (-1 if BAD else 1) * np.pi / m))}; home = {"a": ad(rot(-h, 0) @ np.diag([np.exp(-h / 2), np.exp(h / 2)])), "c": ad(np.diag([np.exp(h / 2), np.exp(-h / 2)]))}                    # each point seen from itself, so that no number grows
    act = {"a": ad(a).astype(complex), "b": ad(b).astype(complex)}
    for p, q in ph:
        ch = {"a": np.exp(2j * np.pi * p / t), "b": np.exp(2j * np.pi * q / t)}; cc = ch["b"] ** 2 / ch["a"]; k = p * m // t; k2 = round((np.angle(cc) / (2 * np.pi) * m)) % m; ok &= p * m % t == 0 and abs(cc - np.exp(2j * np.pi * k2 / m)) < 1e-9
        P = {g: sum(np.linalg.matrix_power(near[g] * f, j) for j in range(m)) / m for g, f in (("a", ch["a"]), ("c", cc))}; Ai = inv(act["a"]) / ch["a"]                                                                       # what stands still at the point, with the phase
        uc = np.hstack([-Ai, Ai @ (np.eye(3) + act["b"] * ch["b"])]); R = np.vstack([P["a"] @ inv(home["a"]) @ np.hstack([np.eye(3), np.zeros((3, 3))]), P["c"] @ inv(home["c"]) @ uc]); R = R / np.maximum(np.abs(R).max(), 1e-9) if np.abs(R).max() > 1e-6 else 0 * R
        d = np.linalg.svd(R)[1]; r = int((d > 1e-9).sum()); n = 6 - 3 - r; still = sum(kk % m in (0, 1, m - 1) for kk in (k, k2)); ok &= n == 3 - still; out.setdefault(n, []).append(k)
    return ok, len(ph), out
if __name__ == "__main__":
    top = next((int(x) for x in sys.argv[1:] if x.isdigit()), 24); good = True
    for m in range(3, top + 1):
        ok, n, out = tried(m); good &= ok; says = {q: sorted(set(k)) for q, k in out.items()}; good &= says.get(1) == sorted({0, 1, m - 1}) and set(says) <= {1, 3}
        print("m = %-2d rows 1, 1, %-2d: %2d phases | one change of shape, so three light things and none: a carries %s of %d parts | three, so four and one: %s" % (m, m - 1, n, ", ".join(map(str, says.get(1, []))), m, "none" if 3 not in says else "all others (%d)" % len(says[3])))
    print("a pair for every phase but nothing and one part:", "yes" if good else "NO"); sys.exit(0 if good else 1)
