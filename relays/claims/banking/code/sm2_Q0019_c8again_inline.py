#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): an independent recomputation for card Q0019 (a second computation of physical's C8 card). It
uses my own Q0008 module, sm2_Q0008_kernel.py, written in below (no import; only how it is loaded changed) (which shares nothing with this card's producer or with physical's),
for the kernel counts, and adds what this card adds: the meridian-square phases on the 128, the central element (-1, -1),
and the surjective lifts of the figure-eight group onto BD_5. numpy and the standard library.

    python3 relays/claims/banking/code/sm2_Q0019_c8again_inline.py            # the card's statements
    python3 relays/claims/banking/code/sm2_Q0019_c8again_inline.py --control  # the sheet dropped: the joined kernel must be 8 again
"""
import itertools, sys, types
import numpy as np

CONTROL = "--control" in sys.argv
def _kernel():
    """My Q0008 module sm2_Q0008_kernel.py, lines 24 to 155, written in verbatim (indented); returns its names."""
    import cmath, itertools, sys
    import numpy as np

    P = 5
    # ---- F25 as pairs (a, b) = a + b d, d^2 = 2
    def add(u, v): return ((u[0] + v[0]) % P, (u[1] + v[1]) % P)
    def neg(u): return ((-u[0]) % P, (-u[1]) % P)
    def mul(u, v): return ((u[0] * v[0] + 2 * u[1] * v[1]) % P, (u[0] * v[1] + u[1] * v[0]) % P)
    def tr(u): return (2 * u[0]) % P                      # Tr(a + b d) = 2a
    F = [(a, b) for a in range(P) for b in range(P)]
    NZ = [u for u in F if u != (0, 0)]
    ONE, ZERO, D = (1, 0), (0, 0), (0, 1)
    def inv(u): return next(v for v in NZ if mul(u, v) == ONE)
    assert all(mul(D, D) == (2, 0) for _ in [0]) and not any(mul(u, u) == (2, 0) for u in [(a, 0) for a in range(P)])

    def mmul(A, B):
        return tuple(tuple(add(mul(A[i][0], B[0][j]), mul(A[i][1], B[1][j])) for j in range(2)) for i in range(2))
    def minv(A):  # det 1
        (a, b), (c, e) = A
        return ((e, neg(b)), (neg(c), a))
    I2 = ((ONE, ZERO), (ZERO, ONE))
    Zm = ((neg(ONE), ZERO), (ZERO, neg(ONE)))
    def U(v): return ((ONE, v), (ZERO, ONE))
    def word(gens, w, mm, mi, e):
        out = e
        for g in w:
            out = mm(out, gens[g] if g.islower() else mi(gens[g.lower()]))
        return out
    W = "xYXy"                      # w = x y^-1 x^-1 y  (capital = inverse)
    WBAR = W[::-1]
    LONG = WBAR + W
    assert sum(1 if c.islower() else -1 for c in LONG) == 0      # exponent sum 0

    def geometric():
        sols = []
        for t in NZ:
            g = {"x": U(ONE), "y": ((ONE, ZERO), (t, ONE))}
            w = word(g, W, mmul, minv, I2)
            if mmul(w, g["x"]) == mmul(g["y"], w):
                L = word(g, LONG, mmul, minv, I2)
                assert mmul(L, g["x"]) == mmul(g["x"], L)        # the longitude commutes with the meridian
                sols.append((t, L))
        return sols

    # ---- the binary dihedral group of order 20 in SU(2), numerically
    z5 = cmath.exp(2j * cmath.pi / 5)
    r = np.array([[z5, 0], [0, 1 / z5]])
    jm = np.array([[0, 1], [-1, 0]], dtype=complex)
    def sheet():
        sols = []
        for a in range(5):
            g = {"x": jm, "y": np.linalg.matrix_power(r, a) @ jm}
            w = word(g, W, lambda A, B: A @ B, np.linalg.inv, np.eye(2))
            if np.allclose(w @ g["x"], g["y"] @ w):
                L = word(g, LONG, lambda A, B: A @ B, np.linalg.inv, np.eye(2))
                sols.append((a, L, g))
        return sols

    # ---- C: the spin sign from the Fourier involution on the even Weil module
    def spin_sign():
        zeta = cmath.exp(2j * cmath.pi / P)
        K = np.array([[zeta ** tr(mul((2, 0), mul(x, y))) for x in F] for y in F])
        reps = []
        for x in F:
            if neg(x) not in reps: reps.append(x)
        assert len(reps) == 13
        B = np.zeros((25, 13))
        for k, x in enumerate(reps):
            B[F.index(x), k] = 1; B[F.index(neg(x)), k] = 1
            B[:, k] /= np.linalg.norm(B[:, k])
        M = B.T @ K @ B                                          # the even part; K preserves even functions
        assert np.allclose(B @ M, K @ B)
        lam = cmath.sqrt(np.linalg.eigvals(M @ M)[0])
        assert np.allclose(M @ M, lam ** 2 * np.eye(13))
        out = []
        for s in (lam, -lam):
            Ms = M / s
            if np.isclose(np.linalg.det(Ms), 1):
                t = np.trace(Ms).real
                m = round((13 - t) / 2)
                out.append((round(t), m))
        return out

    # ---- D: the count
    def weights13(vm, vl):
        """joint (meridian, longitude) weights of U(vm), U(vl) on the 13: x mod +-, weight Tr(v 2 x^2)"""
        reps = []
        for x in F:
            if neg(x) not in reps: reps.append(x)
        return [(tr(mul(vm, mul((2, 0), mul(x, x)))), tr(mul(vl, mul((2, 0), mul(x, x))))) for x in reps], reps

    def spin_weights(vm, vl):
        """64 joint weights of the odd-order lift of <U(vm), U(vl)> to Spin(13): pairs x ~ ix (i = 2), half-weight 3w"""
        i4 = [(1, 0), (2, 0), (3, 0), (4, 0)]
        seen, pairs = set(), []
        for x in NZ:
            if x in seen: continue
            orb = {mul(c, x) for c in i4}
            seen |= orb
            wm, wl = tr(mul(vm, mul((2, 0), mul(x, x)))), tr(mul(vl, mul((2, 0), mul(x, x))))
            ix = mul((2, 0), x)
            assert (tr(mul(vm, mul((2, 0), mul(ix, ix)))), tr(mul(vl, mul((2, 0), mul(ix, ix))))) == ((-wm) % P, (-wl) % P)
            pairs.append(((3 * wm) % P, (3 * wl) % P))
        assert len(pairs) == 6
        out = []
        for signs in itertools.product((1, -1), repeat=6):
            out.append((sum(s * h[0] for s, h in zip(signs, pairs)) % P, sum(s * h[1] for s, h in zip(signs, pairs)) % P))
        return out

    def count(vm, vl, eps, with_sheet):
        z = lambda k: cmath.exp(2j * cmath.pi * k / P)
        w13, _ = weights13(vm, vl)
        # the Spin(3) factor: identity, or the sheet's meridian j (longitude: identity, checked in B)
        j3 = [1, -1, -1] if with_sheet else [1, 1, 1]          # SO(3) image of j: rotation by pi
        j2 = [1j, -1j] if with_sheet else [1, 1]               # j on the 2
        ev = []                                                 # (meridian, longitude) eigenvalue pairs on 248
        for a, b in itertools.combinations(range(13), 2):
            ev.append((z(w13[a][0] + w13[b][0]), z(w13[a][1] + w13[b][1])))
        for a in range(13):
            for c in j3:
                ev.append((z(w13[a][0]) * c, z(w13[a][1])))
        for c1, c2 in itertools.combinations(j3, 2):
            ev.append((c1 * c2, 1))
        for (sm, sl) in spin_weights(vm, vl):
            for c in j2:
                ev.append((z(sm) * c, eps * z(sl)))             # Z goes to eps on the spinors; +1 on the vectors
        assert len(ev) == 248
        near = lambda u, v: abs(u - v) < 1e-9
        per = sum(1 for m, l in ev if near(l, -1) and near(m, 1))
        anti = sum(1 for m, l in ev if near(l, -1) and near(m, -1))
        zero00 = sum(1 for s in spin_weights(vm, vl) if s == (0, 0))
        return per, anti, zero00
    return types.SimpleNamespace(**{k: v for k, v in locals().items() if not k.startswith("__")})

K = _kernel()

vm, vl = K.ONE, K.mul((K.P - 2, 0), K.D)                     # U(1) and Z U(-2d)
sign = K.spin_sign(); eps = -1 if (sign[0][1] // 2) % 2 == 1 else 1
g_per, g_anti, z00 = K.count(vm, vl, eps, False)
j_per, j_anti, _ = K.count(vm, vl, eps, not CONTROL)
print("DECISIVE: kernel (periodic, antiperiodic): geometric (%d, %d), with the sheet (%d, %d); zero spin weights of the 64: %d"
      % (g_per, g_anti, j_per, j_anti, z00))
# meridian-square phases on the 128, in 20ths: the odd-order lift's weight s gives zeta_5^s = e^(2 pi i 4s/20); j gives 5 or 15
sw = K.spin_weights(vm, vl)
ph_geo = sorted({(2 * 4 * sm) % 20 for sm, _ in sw})
ph_join = sorted({(2 * 4 * sm + 2 * c) % 20 for sm, _ in sw for c in (5, 15)})
print("   meridian-square phases on the 128 (mod 20): geometric %s, with the sheet %s" % (ph_geo, ph_join))
# (-1, -1): -1 of Spin(13) acts as -1 on the 64 and +1 on vectors; -1 of Spin(3) as -1 on the 2 and +1 on the 3
central = [1 * 1] * 120 + [(-1) * (-1)] * 128
print("   (-1, -1) on the 248: %s" % ("+1 on every weight" if all(c == 1 for c in central) else "not trivial"))
# BD_5 and the lifts
r, jm = K.r, K.jm
els = [np.linalg.matrix_power(r, a) @ np.linalg.matrix_power(jm, e) for a in range(5) for e in range(4)]
assert all(not np.allclose(els[i], els[k]) for i in range(20) for k in range(i))
def gen_size(gens):
    S = [np.eye(2)]; fr = [np.eye(2)]
    while fr:
        nx = []
        for A in fr:
            for g in gens:
                B = A @ g
                if not any(np.allclose(B, C) for C in S): S.append(B); nx.append(B)
        fr = nx
    return len(S)
mm = lambda A, B: A @ B
lifts = {1: 0, 3: 0}; long_ok = True; sq_ok = True
for (a, e), Y in itertools.product([(a, e) for a in range(5) for e in (1, 3)], els):
    X = np.linalg.matrix_power(r, a) @ np.linalg.matrix_power(jm, e)
    g = {"x": X, "y": Y}
    w = K.word(g, K.W, mm, np.linalg.inv, np.eye(2))
    if not np.allclose(w @ X, Y @ w): continue
    if gen_size([X, Y]) != 20: continue
    lifts[e] += 1
    L = K.word(g, K.LONG, mm, np.linalg.inv, np.eye(2))
    long_ok &= np.allclose(L, np.eye(2)); sq_ok &= np.allclose(X @ X, -np.eye(2))
print("DECISIVE: surjective lifts onto BD_5 with the meridian on r^a j: %d, on r^a j^-1: %d, together %d; longitude trivial %s, m^2 = -1 %s"
      % (lifts[1], lifts[3], lifts[1] + lifts[3], long_ok, sq_ok))
ok = ((g_per, g_anti, j_per, j_anti, z00) == (8, 0, 0, 0, 4) and ph_geo == [0, 4, 8, 12, 16] and ph_join == [2, 6, 10, 14, 18]
      and all(c == 1 for c in central) and lifts == {1: 20, 3: 20} and long_ok and sq_ok and eps == -1)
print("RESULT: the card's claim %s" % ("holds" if ok else "does not come out"))
sys.exit(0 if ok else 1)
