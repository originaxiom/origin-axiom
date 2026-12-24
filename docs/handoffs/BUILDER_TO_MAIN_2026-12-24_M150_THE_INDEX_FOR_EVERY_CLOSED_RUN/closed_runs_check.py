#!/usr/bin/env python3
"""The lift and the cusp of THE_INDEX_FOR_EVERY_CLOSED_RUN.md (its steps 1 and 2), on closed runs other than the figure-eight's. No data.

A run is a word in L (b -> ab), R (a -> ba) and P (a <-> b) with an odd number of P. For each, the fibre group's representations rho into SL(2, C)
with rho(phi g) conjugate to conj rho(g) are found by Newton's method on the traces x, y, z of a, b, ab; the hyperbolic one is told by Shimizu's
inequality on all 4372 reduced words of length up to 7. A numerical statement: discreteness is tested, not proved.

    python3 closed_runs_check.py [JOBS]          about a minute on four cores"""
import itertools
import multiprocessing
import sys

import numpy as np

MOVE = {"L": {"a": "a", "b": "ab"}, "R": {"a": "ba", "b": "b"}, "P": {"a": "b", "b": "a"}}
RUNS = ["LP", "RP", "LLP", "RRP", "LRP", "LLLP", "LLRP", "LRRP", "LLLLP", "LLLRP", "LLRRP", "LRLRP", "LPLPLP", "LPLLPLP", "LLPRPRP"]
SIGNS = [(1, 1, 1), (-1, -1, 1), (-1, 1, -1), (1, -1, -1)]


def reduced(w):
    out = []
    for c in w:
        if out and out[-1] == c.swapcase():
            out.pop()
        else:
            out.append(c)
    return "".join(out)


def run(word):
    m = {"a": "a", "b": "b"}
    for c in word:
        m = {g: reduced("".join(MOVE[c][x] if x.islower() else MOVE[c][x.lower()][::-1].swapcase() for x in m[g])) for g in "ab"}
    return m


def matrices(v):
    x, y, z = v
    r = (z + np.sqrt(z * z - 4 + 0j)) / 2
    return {"a": np.array([[x, -1], [1, 0]], complex), "b": np.array([[0, r], [-1 / r, y]], complex)}


def of(w, m):
    out = np.eye(2, dtype=complex)
    for c in w:
        out = out @ (m[c] if c.islower() else np.linalg.inv(m[c.lower()]))
    return out


def moved(phi, v):
    m = matrices(v)
    a, b = of(phi["a"], m), of(phi["b"], m)
    return np.array([np.trace(a), np.trace(b), np.trace(a @ b)])


def newton(phi, sign, rng):
    def f(u):
        c = u[:3] + 1j * u[3:]
        e, k = moved(phi, c) * sign - c.conj(), (c ** 2).sum() - c.prod()
        return np.concatenate([e.real, e.imag, [k.real, k.imag]])
    u = np.concatenate([rng.normal(size=3) * 1.5 + 2, rng.normal(size=3) * 1.5])
    for _ in range(60):
        y = f(u)
        if not np.isfinite(y).all() or abs(y).max() > 1e8:
            return None
        if abs(y).max() < 1e-12:
            break
        jac = np.stack([(f(u + 1e-6 * e) - f(u - 1e-6 * e)) / 2e-6 for e in np.eye(6)], 1)
        d = np.linalg.lstsq(jac, -y, rcond=None)[0]
        u = u + d * min(1, 1 / np.linalg.norm(d))
    c = u[:3] + 1j * u[3:]
    return c if abs(f(u)).max() < 1e-9 and abs(c).min() > 1e-3 and abs(c.imag).max() > 1e-3 else None


WORDS = [w for n in range(1, 8) for w in map("".join, itertools.product("abAB", repeat=n)) if reduced(w) == w]


def at_the_cusp(v):
    """the matrices with l = [a, b] = -[[1, lam], [0, 1]], and lam"""
    m = matrices(v)
    e = np.linalg.svd(of("abAB", m) + np.eye(2))[2][-1].conj()
    q = np.array([e, [-e[1].conj(), e[0].conj()]]).T
    m = {g: np.linalg.inv(q) @ h @ q for g, h in m.items()}
    return m, -of("abAB", m)[0, 1]


def shimizu(v):
    m, lam = at_the_cusp(v)
    return min(c for c in (abs(of(w, m)[1, 0]) for w in WORDS) if c > 1e-7) * abs(lam)


def look(word):
    phi, rng, best = run(word), np.random.default_rng(0), None
    hom = np.array([[phi[g].count(h) - phi[g].count(h.upper()) for g in "ab"] for h in "ab"])
    seen = set()
    for _ in range(30):
        for s in SIGNS:
            v = newton(phi, np.array(s), rng)
            if v is None or tuple(np.round(np.sort_complex(v ** 2), 4)) in seen:
                continue
            seen.add(tuple(np.round(np.sort_complex(v ** 2), 4)))
            d = shimizu(v)
            if d > 1 - 1e-6 and (best is None or d > best[0]):
                best = (d, v)
    if best is None:
        return word, hom, None
    v = best[1]
    kept = [s for s in SIGNS if abs(moved(phi, v * s) - (v * s).conj()).max() < 1e-7]
    # the matrix K of T on a kept lift: K conj(rho(g)) K^-1 = rho(phi g), then T T
    m, lam = at_the_cusp(v * kept[0]) if kept else (None, None)
    out = {"kept": kept, "mod 2": len({tuple(map(tuple, np.linalg.matrix_power(hom, k) % 2)) for k in range(1, 7)}), "shimizu": best[0], "traces": v * kept[0] if kept else v,
           "positive": any((np.real(v * s) > 0).all() for s in kept)}
    if kept:
        eq = np.vstack([np.kron(np.eye(2), m[g].conj().T.copy()) - np.kron(of(phi[g], m), np.eye(2)) for g in "ab"])      # K conj(g) - rho(phi g) K = 0, rows of K
        _, s, vh = np.linalg.svd(eq)
        k = vh[-1].conj().reshape(2, 2)
        k = k / np.sqrt(np.linalg.det(k))
        tt, l = k @ k.conj(), of("abAB", m)
        # T carries l = [a, b] to h l^-1 h^-1 with h in the fibre group (Nielsen); h^-1 T carries it to l^-1, and is taken for T
        w, h = reduced("".join(phi[x] if x.islower() else phi[x.lower()][::-1].swapcase() for x in "abAB")), ""
        while len(w) > 4:
            h, w = h + w[0], w[1:-1]
        turn = "baBA".index(w[0])
        assert w == ("baBA" * 2)[turn:turn + 4]                                     # l^-1 = baBA, turned round
        h = h + "baBA"[:turn][::-1].swapcase()
        kk = of(h[::-1].swapcase(), m) @ k
        assert abs(kk @ l.conj() @ np.linalg.inv(kk) - np.linalg.inv(l)).max() < 1e-6
        tt = kk @ kk.conj()
        out.update({"g": h, "null": s[-1] / s[-2], "trace l": np.trace(l), "trace TT": np.trace(tt),
                    "shape": tt[0, 1] / tt[0, 0] / lam, "size of the turn": abs(kk[0, 0] / kk[1, 1])})
    return word, hom, out


def main():
    with multiprocessing.get_context("spawn").Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 4) as pool:
        bad = 0
        for word, hom, o in pool.imap(look, RUNS):
            if o is None:
                print("%-8s no hyperbolic representation found" % word)
                bad += 1
                continue
            plus = o["positive"]
            ok = plus and "g" in o and abs(o["trace l"] + 2) < 1e-7 and abs(o["trace TT"] - 2) < 1e-7 and abs(o["size of the turn"] - 1) < 1e-7 and abs(o["shape"].real) < 1e-7
            bad += not ok
            print("%-8s trace %d, order %d modulo 2: T keeps %d of the 4 lifts, one with x, y, z of positive real part; tr l = %+.3f, tr TT = %+.3f, (TT)/l = %.4f i; %s" % (
                word, np.trace(hom), o["mod 2"], len(o["kept"]), o["trace l"].real, o["trace TT"].real, o["shape"].imag, "ok" if ok else "FAILS"))
    print("%d runs, %d fail" % (len(RUNS), bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
