"""P-894: the hand that comes with the swap, put on the exterior algebra of the level-5 Weil space. Every class of closed runs, none picked. No data.

The older road: C^5 = functions on F_5, the moves by the Weil representation (B1951: rho(T) = diag psi(2 x^2), S the Fourier transform), the centre -1 the
parity P, +1 on a 3 and -1 on a 2; 6Y = -2 on the 3, 3 on the 2. The new one: at the common point a run acts by U in the binary octahedral group,
eigenvalues e(+-b), and on a state where T is e(theta) the net hand is -S/2, S = sgn sin 2 pi (theta + b) + sgn sin 2 pi (theta - b).
    python3 two_roads.py"""
import itertools
from fractions import Fraction as Fr
import numpy as np
E = lambda x: np.exp(2j * np.pi * np.asarray(x))
PIECES = {"nu": (0, 0), "e": (0, 2), "u": (2, 0), "d": (2, 2), "Q": (1, 1), "L": (3, 1)}           # how many of the 3, how many of the 2
SIXY = {k: -2 * a + 3 * b for k, (a, b) in PIECES.items()}
FIVE = ("Q", "u", "d", "e", "L")
def weil(p, c):
    """rho(L), rho(R) on functions on F_p, character psi(c x^2); R = S^-1 L^-1 S, so that the moves braid: L R^-1 L = R^-1 L R^-1"""
    x = np.arange(p); L = np.diag(E(c * x * x / p)); S = E(2 * c * np.outer(x, x) / p) / np.sqrt(p); R = np.linalg.inv(S) @ np.linalg.inv(L) @ S; Ri = np.linalg.inv(R)
    assert np.abs(L @ Ri @ L - Ri @ L @ Ri).max() < 1e-9; return L, R
def swaps(L, R, tol=1e-9):
    """a basis of the matrices V with V L = R V and V R = L V: what the swap may be"""
    n = len(L); I = np.eye(n); M = np.vstack([np.kron(I, b) - np.kron(a.T, I) for a, b in ((L, R), (R, L))]); _, s, vh = np.linalg.svd(M)
    return [v.conj().reshape(n, n, order="F") for v, t in zip(vh, s) if t < tol]
qi, qj = np.diag([1j, -1j]), np.array([[0, 1], [-1, 0]], complex); uL, uP = (np.eye(2) + qi) / np.sqrt(2), (qi + qj) / np.sqrt(2)      # the moves at the common point
def S(theta, b):                                      # nan on a wall
    s = np.sin(2 * np.pi * (np.asarray(theta)[..., None] + np.array([b, -b]))); r = np.sign(s).sum(-1); return np.where(np.abs(s).min(-1) < 1e-9, np.nan, r)
def turn(U): return np.arccos(np.clip(np.trace(U).real / 2, -1, 1)) / 2 / np.pi
def close(gens, one, key):
    seen = {key(one): one}; fr = [one]
    while fr:
        nx = []
        for m in fr:
            for g in gens:
                n = tuple(x @ y if hasattr(x, "shape") else (x + y) % 2 for x, y in zip(m, g)); k = key(n)
                if k not in seen: seen[k] = n; nx.append(n)
        fr = nx
    return list(seen.values())
key = lambda m: tuple(np.round(np.concatenate([np.r_[x.real.ravel(), x.imag.ravel()] for x in m[:-1]]), 5) + 0.0) + (m[-1],)
def the_swap_on_the_five():
    """the two parts of V, each with V V = 1 on its part, the 3's sign set by determinant one"""
    L, R = weil(5, 2); P = np.eye(5)[(-np.arange(5)) % 5]; Q = {3: (np.eye(5) + P) / 2, 2: (np.eye(5) - P) / 2}; V = swaps(L, R); rng = np.random.default_rng(1); W = {}
    assert len(V) == 2 and all(np.abs(q @ v - v @ q).max() < 1e-9 for q in Q.values() for v in V)
    for d, q in Q.items():
        w = q @ sum(rng.normal() * v for v in V) @ q; z = np.trace(w @ w) / d; W[d] = w / np.sqrt(z + 0j); assert np.abs(W[d] @ W[d] - q).max() < 1e-9
    ev = {d: np.sort(np.linalg.eigvals(W[d]).real) for d in W}; det = {d: np.prod([z for z in np.linalg.eigvals(W[d]) if abs(z) > 1e-6]).real for d in W}
    return L, R, Q, W, ev, det
def part(X, q): return [float(np.angle(z) / 2 / np.pi) for z in np.linalg.eigvals(q @ X @ q) if abs(z) > 1e-6]      # the angles of X on the image of q
def states(piece, t3, t2): a, b = PIECES[piece]; return [sum(x) + sum(y) for x in itertools.combinations(t3, a) for y in itertools.combinations(t2, b)]
def ranges(b):
    """the ranges of phi, exactly, on which Q, u, d, e and L all have one hand; b a fraction"""
    walls = sorted({(Fr(j, 2) + s * b) / abs(v) % 1 for v in SIXY.values() if v for j in range(2 * abs(v)) for s in (1, -1)}); out = []
    for lo, hi in zip(walls, walls[1:] + [walls[0] + 1]):
        m = float((lo + hi) / 2); h = {k: float(S(m * y, float(b))) for k, y in SIXY.items()}
        if len({h[k] for k in FIVE}) == 1 and h["Q"]:
            if out and out[-1][1] == lo and out[-1][2] == h["Q"]: out[-1] = (out[-1][0], hi, h["Q"], h["nu"])
            else: out.append((lo, hi, h["Q"], h["nu"]))
    return out
TURNS = (("by nothing", Fr(0)), ("by a quarter", Fr(1, 8)), ("by a third", Fr(1, 6)), ("by a half", Fr(1, 4)))
word = lambda s: "a wall" if s != s else "%+d" % s if s else "none"
def main():
    print("1. Does the swap act on the functions on F_p as the moves do?")
    for p in (3, 5, 7, 11, 13, 17): print("   p = %2d: -1 %s a square; independent solutions: %d" % (p, "is" if pow(p - 1, (p - 1) // 2, p) == 1 else "is not", len(swaps(*weil(p, 2 if p == 5 else 1)))))
    L, R, Q, W, ev, det = the_swap_on_the_five()
    for d in (3, 2): print("   on the %d, with V V = 1: eigenvalues %s, up to one sign; determinant %+.0f" % (d, [int(round(z)) for z in ev[d] if abs(z) > 1e-6], det[d]))
    b = np.array([0, 1 / 8, 1 / 6, 1 / 4]); th = (np.arange(5000) + 0.37) / 5000
    print("2. S(-theta) = -S(theta) for the four turns of the cube at 5000 angles: fails %d times. A state and its conjugate have opposite hands." % sum(int((S(-th, x) != -S(th, x)).sum()) for x in b))
    e3 = -np.sign(det[3]); t = (np.arange(720) + 0.41) / 720; total = {}
    for e2 in (1, -1):
        X = e3 * W[3] + e2 * W[2]; assert abs(np.linalg.det(X) - 1) < 1e-9 and np.abs(X @ X - np.eye(5)).max() < 1e-9 and np.abs(X @ L - R @ X).max() < 1e-9
        G = close([(uL, L, 0), (uP, X, 1)], (np.eye(2, dtype=complex), np.eye(5, dtype=complex), 0), key); C = {}
        for U, X5, odd in G:
            if odd: a3, a2 = part(X5, Q[3]), part(X5, Q[2]); q = (round(turn(U), 4),) + tuple(tuple(sorted(round(z, 4) % 1 for z in a)) for a in (a3, a2)); C.setdefault(q, [turn(U), a3, a2, 0])[3] += 1
        n = full = some = cen = 0
        for bb, a3, a2, m in C.values():
            H = {k: np.stack([S(t + x, bb) for x in states(k, a3, a2)]) for k in PIECES}; net = {k: h.sum(0) for k, h in H.items()}; assert (net["e"] == -net["nu"]).all() and (net["d"] == -net["u"]).all()
            A = np.concatenate([H[k] for k in FIVE]); full += int(((A == A[0]).all(0) & (A[0] != 0)).sum()); some += int((A != 0).any(0).sum()); n += len(t); cen += m * (np.ptp(np.exp(2j * np.pi * np.array(a3)).real) < 1e-6 and np.ptp(np.exp(2j * np.pi * np.array(a2)).imag) < 1e-6)
        print("3. The moves' own action, sign %+d on the 2: a group of %d pairs, %d with an odd number of swaps, %d classes; one common phase at %d values each. d = -u and e = -nu at all %d; one hand for Q, u, d, e, L at %d; a hand somewhere at %d; pairs that act on the five by its centre: %d" % (e2, len(G), sum(g[2] for g in G), len(C), len(t), n, full, some, cen))
        zero = {k: 0 for k in PIECES}; got = {"L": 0, "Q": 0}; same = walls = tot = 0
        for bb, a3, a2, m in C.values():                                                    # no phase at all: determinant one on both factors
            H = {k: S(np.array(states(k, a3, a2)), bb) for k in PIECES}; tot += m
            for k in ("nu", "e", "u", "d"): f = H[k][~np.isnan(H[k])]; zero[k] += m * (f.sum() == 0)
            walls += m * any(np.isnan(H[k]).any() for k in PIECES); f = H["L"]; same += m * (np.isnan(f).any() or f[0] == f[1])
            for k in got: got[k] += m * (np.nansum(H[k]) != 0)
        print("   and with no phase put in at all (determinant one on both factors), over the %d pairs: the net hand of nu, e, u, d is 0 on %s of them; the two members of L have one hand, or none, on %d; L has a net hand on %d, Q on %d; a wall somewhere on %d" % (tot, "/".join(str(zero[k]) for k in ("nu", "e", "u", "d")), same, got["L"], got["Q"], walls))
    print("4. V = exp(2 pi i phi 6Y), in the centre of the gauge group: where Q, u, d, e and L all have one hand")
    for name, bb in TURNS:
        r = ranges(bb); print("   the cube turned %-12s: %s; share of the circle %s" % (name, "; ".join("%s < phi < %s (S = %+d; nu: %s)" % (lo, hi, s, word(nu)) for lo, hi, s, nu in r) or "nowhere", sum((hi - lo for lo, hi, _, _ in r), Fr(0))))
    sq = [f for f in (Fr(j, 120) for j in range(120)) if (-4 * f) % 1 == 0 and (6 * f) % 1 == Fr(1, 2)]; print("5. T T = P asks for phi = %s:" % " or ".join(map(str, sq)))
    for f in sq:
        for name, bb in TURNS[:3]: print("   phi = %s, the cube turned %-12s: %s" % (f, name, ", ".join("%s %s" % (k, word(float(S(float(f * y), float(bb))))) for k, y in SIXY.items())))
    print("   beside it, SU(5)'s own centre, the cube turned by nothing: " + "; ".join("phi = %d/5: %s" % (j, ", ".join("%s %s" % (k, word(float(S(float(Fr(j, 5) * y), 0.0)))) for k, y in SIXY.items())) for j in (1, 2, 3, 4)))
if __name__ == "__main__":
    main()
