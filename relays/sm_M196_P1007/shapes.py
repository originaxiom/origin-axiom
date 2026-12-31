"""The even shape of a closed run, as the three traces of a, b, ab: from the open shape (the opening a cusp) by letting the angle about the closing way
grow until the run done twice is nothing.  Own solver; a program of others only gives the open shape's tetrahedra to begin with.   python3 shapes.py 1,1,2,2,3"""
import sys, itertools, warnings
import numpy as np
warnings.simplefilter("ignore")
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sm_M191_B2144"))
import one_alone as O
def letters(r): return "".join("L" * (n - 1) + "F" for n in r)
def go(run, v):
    x, y, z = v
    for m in run: x, y, z = (x, z, x * z - y) if m == "L" else (z, x, x * z - y)       # a, b -> a, b a   or   b a, a
    return np.array([x, y, z])
def jac(run, v):
    x, y, z = v; J = np.eye(3, dtype=complex)
    for m in run:
        if m == "L": M = np.array([[1, 0, 0], [0, 0, 1], [z, -1, x]]); x, y, z = x, z, x * z - y
        else: M = np.array([[0, 0, 1], [1, 0, 0], [z, -1, x]]); x, y, z = z, x, x * z - y
        J = M @ J
    return J
kappa = lambda v: v[0] ** 2 + v[1] ** 2 + v[2] ** 2 - v[0] * v[1] * v[2] - 2
def solve(run, v, sg, k0, steps=60):
    s = np.array([sg[0], sg[1], sg[0] * sg[1]])
    for _ in range(steps):
        f = go(run, v) - s * v.conj(); J = jac(run, v); g = kappa(v) - k0; dk = np.array([2 * v[0] - v[1] * v[2], 2 * v[1] - v[0] * v[2], 2 * v[2] - v[0] * v[1]])
        F = np.concatenate([f.real, f.imag, [g.real, g.imag]]); A = np.block([[J.real - np.diag(s), -J.imag], [J.imag, J.real + np.diag(s)], [dk.real[None], -dk.imag[None]], [dk.imag[None], dk.real[None]]])
        d = np.linalg.lstsq(A, -F, rcond=None)[0]; big = np.abs(d).max(); v = v + (d[:3] + 1j * d[3:]) * min(1, .3 / big if big else 1)
        if big < 1e-13: break
    return v, np.abs(F).max()
def one_way(run, v):
    """are all tetrahedra of the open shape turned one way? each add is one: the side that goes, seen from the next side and the side before"""
    x, y, z = v; im = []
    for m in run:                                                                        # after an exchange the corners are named the other way round
        w = z * x - y; im.append((-(z / x) ** 2).imag * (1 if len([1 for q in run[:len(im)] if q == "F"]) % 2 == 0 else -1))
        x, y, z = (x, z, w) if m == "L" else (z, x, w)
    return all(i > 1e-9 for i in im) or all(i < -1e-9 for i in im)
def open_shape(r):
    import snappy
    run = letters(r); w = "".join("LR"[i % 2] * n for i, n in enumerate(r + r)); Z = [complex(z) for z in snappy.ManifoldHP("b++" + w).tetrahedra_shapes("rect")]; kinds = lambda z: (z, 1 / (1 - z), 1 - 1 / z)
    good = []
    for off in range(len(Z)):
        for u1, u2 in itertools.product(kinds(Z[off]), kinds(Z[(off + 1) % len(Z)])):
            for e1, e2 in itertools.product((1, -1), repeat=2):
                for conj in (0, 1):
                    p, q = np.sqrt((-u1) ** e1 + 0j), np.sqrt((-u2) ** e2 + 0j)
                    if conj: p, q = p.conjugate(), q.conjugate()
                    for sp in itertools.product((1, -1), repeat=2):
                        P, Q = sp[0] * p, sp[1] * q; x = (1 + P * P + Q * Q) / (P * Q)
                        for v in itertools.permutations((x, P * x, Q * x)):
                            v = np.array(v); im = go(run, v)
                            for sg in itertools.product((1, -1), repeat=2):
                                m = np.abs(im - np.array([sg[0], sg[1], sg[0] * sg[1]]) * v.conj()).max()
                                if m < 1e-7 and np.abs(v).min() > .05 and one_way(run + run, v) and not any(np.abs(v - w).max() < 1e-6 and sg == s for _, w, s in good): good.append((m, v, sg))
    return good
if __name__ == "__main__":
    r = tuple(int(c) for c in sys.argv[1].split(",")); run = letters(r); starts = open_shape(r); print(sys.argv[1], run, "open shapes with all tetrahedra turned one way: %d (names and signs apart)" % len(starts)); done = None
    for m, v, sg in starts:
        v, res = solve(run, v, sg, -2.)
        for way in (-1, 1):
            u, k, h, last, start, n = v.copy(), -2., .01 * way, None, None, 0
            while n < 1500 and abs(h) > 1e-7 and abs(k) < 40 and done is None:
                n += 1; nu, res = solve(run, u, sg, k + h)
                if res > 1e-9 or np.abs(nu - u).max() > .3: h /= 2; continue
                u, k = nu, k + h; h = min(abs(h) * 1.3, .1) * way; G = O.turn(run, u, sg)[0]; S = G @ G.conj(); tr = np.trace(S).real; start = np.sign(tr) if last is None else start; last = tr
                if np.sign(tr) != start and abs(abs(tr) - 2) < .05:
                    X, off = O.polish(run, u, sg)
                    if off < 1e-7 and np.abs(X - u).max() < .3: done = (X, off, k, n, sg, tr)
        if done: break
    if done is None: print("  not closed"); sys.exit(1)
    X, off, k, n, sg, tr = done; print("  closed at a remainder with trace %.4f after %d steps; relations to %.0e; signs %s" % (kappa(X).real, n, off, sg))
    print("  the traces of a, b, ab: %s" % ", ".join("%.12f%+.12fj" % (c.real, c.imag) for c in X))
    D = O.cell(run, X, sg, reach=4.6, cap=90000)
    if D is None: print("  no cell found within reach"); sys.exit(1)
    vol, _ = O.volume(D); print("  its cell: %d walls, fitting to %.0e, size %.3f (by random points)" % (len(D["elems"]), O.pairs_well(D), vol))
