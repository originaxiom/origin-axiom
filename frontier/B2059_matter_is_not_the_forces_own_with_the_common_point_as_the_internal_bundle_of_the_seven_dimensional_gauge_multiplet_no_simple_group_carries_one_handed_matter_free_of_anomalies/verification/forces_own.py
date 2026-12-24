"""P-897: could all matter be the fermions of the seven-dimensional gauge multiplet itself? No data; no run picked.

Those fermions are in the adjoint of the gauge group G and in a doublet of an internal SU(2). Let the common point be the flat bundle of that SU(2). On a run that leaves the cube unturned, with the turn of orientation acting on G by T = exp(2 pi i t), a root
alpha has the net hand S(alpha(t))/2: one sign for 0 < alpha(t) < 1/2 modulo 1, the other for 1/2 < alpha(t) < 1, none at 0 and 1/2 (B2053, b = 0). A root and its negative are one field. So the net matter is one left-handed copy of every root with
0 < alpha(t) < 1/2. The gauge fields of T's own torus are always there; free of anomalies means sum of eps alpha = 0 and sum of eps alpha alpha alpha = 0 over the positive roots, eps = +1, -1 or 0.
The signs depend only on the face of the alcove of 2t on which t lies: 2^rank alcoves and all their faces, up to symmetries of the group.
    python3 forces_own.py [GROUP ...]"""
import itertools, multiprocessing as mp, sys
import numpy as np
ALL = ["A%d" % n for n in range(1, 9)] + ["B%d" % n for n in range(2, 8)] + ["C%d" % n for n in range(3, 8)] + ["D%d" % n for n in range(4, 9)] + ["G2", "F4", "E6", "E7", "E8"]
def roots(name):
    n = int(name[1:]); k = name[0]; s = (1, -1); E = np.eye(n + 1 if k == "A" else 8 if k == "E" else n)
    long = lambda m: [a * E[i] + b * E[j] for i in range(m) for j in range(i) for a in s for b in s]; half = lambda m: [np.array(v) / 2 for v in itertools.product(s, repeat=m)]
    if k == "A": return np.array([E[i] - E[j] for i in range(n + 1) for j in range(n + 1) if i != j])
    if k == "G": a, b = np.array([1.0, 0]), np.array([-1.5, np.sqrt(3) / 2]); return np.array([x * v for x in s for v in (a, b, a + b, 2 * a + b, 3 * a + b, 3 * a + 2 * b)])
    if k == "B": return np.array(long(n) + [a * e for e in E for a in s])
    if k == "C": return np.array(long(n) + [2 * a * e for e in E for a in s])
    if k == "D": return np.array(long(n))
    if k == "F": return np.array(long(4) + [a * e for e in E for a in s] + half(4))
    R = long(8) + [v for v in half(8) if np.prod(np.sign(v)) > 0]; return np.array([r for r in R if all(abs(r[i] - r[7]) < 1e-9 for i in range(n - 1, 7))])      # E8, and in it E7 and E6
def positive(name):
    """the positive roots in the basis of the simple ones"""
    R = roots(name); P = R[R @ np.random.default_rng(0).normal(size=R.shape[1]) > 1e-9]; keys = {tuple(np.round(p, 6) + 0.0) for p in P}
    S = np.array([p for p in P if not any(tuple(np.round(p - q, 6) + 0.0) in keys for q in P)]); return np.round(np.linalg.lstsq(S.T, P.T, rcond=None)[0].T)
def free(eps, C): return bool(np.abs(eps @ C).max() < 1e-9 and np.abs(np.einsum("a,ai,aj,ak->ijk", eps.astype(float), C, C, C)).max() < 1e-9)
def study(name):
    C = positive(name); r = C.shape[1]; high = C[np.argmax(C.sum(1))]; V = np.vstack([np.zeros(r), np.eye(r) / high[:, None]])
    X = np.array([V[list(f)].mean(0) for k in range(1, r + 2) for f in itertools.combinations(range(r + 1), k)]); seen = hand = good = 0
    for l in itertools.product((0, 1), repeat=r):
        z = np.mod(((X + np.array(l)) @ C.T) / 2 + 1e-12, 1.0); e = np.where((np.abs(z) < 1e-9) | (np.abs(z - 0.5) < 1e-9), 0, np.where(z < 0.5, 1, -1)); h = e.any(1); seen += len(e); hand += int(h.sum())
        good += sum(free(e[i], C) for i in np.flatnonzero(h & (np.abs(e @ C).max(1) < 1e-9)))
    return name, 2 * len(C), seen, hand, good
def controls():
    """what the check must pass and must refuse"""
    s16 = np.array([v for v in itertools.product((1, -1), repeat=5) if np.prod(v) > 0]) / 2; E = np.eye(5) - 0.2; ten = np.array([E[i] + E[j] for i in range(5) for j in range(i)]); one = lambda W: np.ones(len(W))
    return {"the 16 of Spin(10)": free(one(s16), s16), "10 + 5bar of SU(5)": free(np.ones(15), np.vstack([ten, -E])), "10 + 5 of SU(5)": free(np.ones(15), np.vstack([ten, E])), "10 alone": free(one(ten), ten)}
def main():
    print("controls, free of anomalies: " + ", ".join("%s %s" % (k, "yes" if v else "no") for k, v in controls().items())); names = sys.argv[1:] or ALL
    with mp.get_context("spawn").Pool(4) as p:
        out = p.map(study, names, chunksize=1)
    for name, n, seen, hand, good in out: print("%-3s %3d roots: %6d positions of T, special ones included; %6d with a net hand; free of anomalies: %d" % (name, n, seen, hand, good))
    print("%d groups, %d positions, free of anomalies: %d" % (len(out), sum(o[2] for o in out), sum(o[4] for o in out)))
if __name__ == "__main__":
    main()
