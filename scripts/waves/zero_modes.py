#!/usr/bin/env python3
"""The zero modes of the Dirac operator on the figure-eight in a flat bundle, and the census over a level (main's M141; P-885).

THE PROBLEM is B2035's (`dirac.smallest`) at eigenvalue zero: a spinor given by its Fourier terms in the cusp is asked to obey the
section law from the points of one horocycle to their images in the Ford domain; the smallest singular values of what it
misses by are near zero, once for each zero mode. THE ROUTE differs, so that rank 60 is within reach: the points are carried to the
domain by the four faces of `flow.py`; the bundle is written in the cusp's own lines, where the horocycle's columns are
orthonormal line by line; and the Gram matrix of the misses is then a sum of blocks, one for each pair of lines. The two agree on
B2041's 140 bundles to the solver's rounding.

    singular(r, ...)     the smallest singular values
    waves(r, ...)        (all the singular values asked for, the zero modes as terms for `flow.flow` and `flow.flows`)
    python3 scripts/waves/zero_modes.py --level 8 --out DIR [--jobs 4] [--only FAMILY:NUMBER ...]
                         the census: every bundle 2T x the image in SL(2, O/level): DIR/census.json. For each bundle with zero
                         modes also DIR/waves.json: a second setting, the flows, the turn at +-0.02 and +-0.04, the walls the
                         cusp's phases predict, and, where the number of zero modes is odd and there is a wall, the values just
                         inside and just outside each; and the circles, the
                         bundles that are one another turned

Each bundle's row says whether the figure-eight's mirror keeps it, and the sum of the mirror's signs at the cusp (`bundles.py`). On
levels 4 and 8 the sum is 2 exactly on the bundles whose zero mode a small turn does not remove. That is observed, not proved.

A value below FLOOR counts as a zero mode, as in B2041. That is a numerical statement at one setting. No data."""
import argparse
import contextlib
import json
import math
import multiprocessing
import os
import pathlib
import sys
import time

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import bundles as B  # noqa: E402
import importlib.util  # noqa: E402
_s = importlib.util.spec_from_file_location("waves_flow", pathlib.Path(__file__).resolve().parent / "flow.py")   # by its path: a bare `import flow` was answered by
F = importlib.util.module_from_spec(_s); _s.loader.exec_module(F)                                                   # another arc's flow.py, and then no test at all could be collected (2026-12-25)

FLOOR = 2e-3
CUT = {1: 16.0, 2: 15.0, 3: 14.0, 4: 13.0, 5: 13.0, 6: 12.0}               # B2041's, by the rank; 11 above
FIRST = {"height": 0.74, "nx": 11, "ny": 36, "more": 0.0}                    # B2041's setting
SECOND = {"height": 0.69, "nx": 13, "ny": 44, "more": 1.5}                   # lower, a longer cut, more points
PERIOD = F.LONGITUDE.imag


class Horocycle:
    """points at one height over a period of the cusp, each with its image in the Ford domain, the spinor's rotation, and the moves
    that carried it: ("t", m, n) a translation by m + n 2 sqrt3 i, ("f", i) the i-th face's pairing"""

    def __init__(self, height, nx, ny):
        self.height = height
        gx, gy = np.meshgrid((np.arange(nx) + 0.37) / nx, (np.arange(ny) + 0.21) / ny * PERIOD, indexing="ij")
        self.z = (gx + 1j * gy).ravel()
        pairings = [F.word(w) for _, w in F.FACES]
        zs, ts, us, self.moves = [], [], [], []
        for z in self.z:
            t, u, moves = height, np.eye(2, dtype=complex), []
            while True:
                off = [z - c for c, _ in F.FACES]
                near = [(round(o.real), round(o.imag / PERIOD)) for o in off]
                depth = [abs(o - m - 1j * n * PERIOD) ** 2 + t * t for o, (m, n) in zip(off, near)]
                i = int(np.argmin(depth))
                if depth[i] > 1 - 1e-10:
                    break
                (m, n), g = near[i], pairings[i]
                z = z - m - 1j * n * PERIOD
                u = F.rotation(g, z, t) @ u
                z, t = F.move(g, z, t)
                moves += [("t", -m, -n), ("f", i)]
            zs.append(z)
            ts.append(t)
            us.append(u)
            self.moves.append(tuple(moves))
        self.zs, self.ts, self.us = np.array(zs), np.array(ts), np.array(us)


_KEPT = {}


def horocycle(height, nx, ny):
    k = (height, nx, ny)
    if k not in _KEPT:
        _KEPT[k] = Horocycle(*k)
    return _KEPT[k]


class Problem:
    def __init__(self, r, cut, points):
        self.p, self.images = points, B.images(r)
        self.d = len(self.images["a"])
        self.v, alpha, beta = B.cusp_lines(r)
        top = cut / points.height
        mx, my = int(top / (2 * math.pi)) + 2, int(top * PERIOD / (2 * math.pi)) + 2
        m, n = np.meshgrid(np.arange(-mx, mx + 1), np.arange(-my, my + 1), indexing="ij")
        self.k = []
        for a, b in zip(alpha, beta):
            k = 2 * math.pi * ((m + a) + 1j * (n + b) / PERIOD).ravel()
            self.k.append(k[(abs(k) > 1e-9) & (abs(k) < top)])
        self.off = np.concatenate([[0], np.cumsum([len(k) for k in self.k])])
        self._carry(alpha, beta)

    def _carry(self, alpha, beta):
        """R of the word that carried each point, in the cusp's lines"""
        pairing = [self.v.conj().T @ F.word(w, self.images) @ self.v for _, w in F.FACES]
        known = {}
        for moves in set(self.p.moves):
            e = np.eye(self.d, dtype=complex)
            for s in moves:
                e = pairing[s[1]] @ e if s[0] == "f" else np.exp(2j * np.pi * (s[1] * alpha + s[2] * beta))[:, None] * e
            known[moves] = e
        self.e = np.array([known[m] for m in self.p.moves])

    def _modes(self, z, t, k):
        """(point x spin, term): the terms, scaled to one at the horocycle"""
        q = abs(k)
        e = np.exp(1j * np.outer(z, k.conj()).real - np.outer(t - self.p.height, q)) * t[:, None]
        return np.stack([e, e * (-1j * k / q)], 1).reshape(2 * len(z), len(k))

    def gram(self):
        p, here, there, self.back, seen = self.p, [], [], [], {}
        for k in self.k:
            key = tuple(np.round(k, 7))
            if key not in seen:
                a = self._modes(p.z, np.full(len(p.z), p.height), k)
                back = np.linalg.inv(np.linalg.qr(a, mode="r"))
                turned = np.einsum("pst,ptk->psk", p.us, a.reshape(len(p.z), 2, len(k))).reshape(a.shape)
                seen[key] = (turned @ back, self._modes(p.zs, p.ts, k) @ back, back)
            for lst, m in zip((here, there, self.back), seen[key]):
                lst.append(m)
        o, h = self.off, np.zeros((self.off[-1],) * 2, complex)
        for i in range(self.d):
            left = there[i].conj().T
            h[o[i]:o[i + 1], o[i]:o[i + 1]] += left @ there[i] + np.eye(len(self.k[i]))
            for j in range(self.d):
                e = np.repeat(self.e[:, i, j], 2)
                if abs(e).max() > 1e-13:
                    c = (left * e) @ here[j]
                    h[o[i]:o[i + 1], o[j]:o[j + 1]] -= c
                    h[o[j]:o[j + 1], o[i]:o[i + 1]] -= c.conj().T
        return h

    def terms(self, x):
        """the wave of an eigenvector for `flow.py`, the lines that share a frequency in one term"""
        out = {}
        for j, k in enumerate(self.k):
            c = self.back[j] @ x[self.off[j]:self.off[j + 1]] * np.exp(abs(k) * self.p.height)
            for kk, cc in zip(k, c):
                key = (round(kk.real, 7), round(kk.imag, 7))
                out[key] = (kk, out[key][1] + cc * self.v[:, j]) if key in out else (kk, cc * self.v[:, j])
        size = max(abs(c).max() for _, c in out.values())
        return [(k, c / size) for k, c in out.values() if abs(c).max() > 1e-14 * size]


def setting(rank, s=FIRST):
    return CUT.get(rank, 11.0) + s["more"], horocycle(s["height"], s["nx"], s["ny"])


def singular(r, count=6, s=FIRST, floor=FLOOR):
    """the smallest singular values, `count` of them or more: as long as the last one is still a zero mode, twice as many are asked for (R101-4;
    2026-12-26: a bundle with more than six zero modes was counted as one with six. None of the recorded censuses has more than two)"""
    h = Problem(r, *setting(len(np.atleast_2d(r["a"])), s)).gram()
    while True:
        w = np.sqrt(np.maximum(_lowest(h, count, False), 0))
        if w[-1] >= floor or len(w) >= len(h):
            return w
        count = 2 * max(count, 1)


def waves(r, count=6, s=FIRST, floor=FLOOR):
    p = Problem(r, *setting(len(np.atleast_2d(r["a"])), s))
    h = p.gram()
    while True:                                            # as in `singular`
        w, v = _lowest(h, count, True)
        w = np.sqrt(np.maximum(w, 0))
        if w[-1] >= floor or len(w) >= len(h):
            break
        count = 2 * max(count, 1)
    return w, [p.terms(v[:, j]) for j in range(len(w)) if w[j] < floor]


def _lowest(h, count, vectors):
    try:
        from scipy.linalg import eigh
    except ImportError:
        w, v = np.linalg.eigh(h)
        return (w[:count], v[:, :count]) if vectors else w[:count]
    return eigh(h, subset_by_index=[0, min(count, len(h)) - 1], eigvals_only=not vectors, check_finite=False)


# ---- the census ------------------------------------------------------------------------------------------------------------------
_IRREPS, _FAMILIES = [], {}


def _bundle(f, i):
    return B.tensor(_FAMILIES[f], _IRREPS[i])


def _count(job):
    f, i = job
    r = _bundle(f, i)
    s = singular(r)
    return {"family": f, "number": i, "rank": len(r["a"]), "singular values": [float(v) for v in s], "waves": int((s < FLOOR).sum())}


def _wave(job):
    f, i, n = job
    r = _bundle(f, i)
    again, found = waves(r, s=SECOND)
    out = {"family": f, "number": i, "rank": len(r["a"]), "waves": n, "second setting": [float(v) for v in again]}
    if len(found) == n:
        misses = [F.Wave(r["a"], r["b"], w).section_miss() for w in found]
        tol = max(1e-6, 20 * max(misses))
        out["section law misses by"] = misses
        try:
            out["flows"] = ([float(F.flow(r["a"], r["b"], found[0], n=10, tol=tol)["flow"])] if n == 1 else
                            [float(v) for v in F.flows(r["a"], r["b"], found, n=10, tol=tol)[0]])
        except F.NotAWave as exc:
            out["flows refused"] = str(exc)
    near = lambda x: [float(v) for v in singular(B.turned(r, x), count=max(2, n))]
    out["turned"] = {str(x): near(x) for x in (-0.04, -0.02, 0.02, 0.04)}
    at = B.walls(r)
    out["walls"] = at
    if n % 2 and at and at[0]:
        out["at the walls"] = {side: {"inside": near(w - s * 0.01)[0], "outside": near(w + s * 0.01)[0]}
                               for side, w, s in (("below", at[0], -1), ("above", at[1], 1))}
    return out


def _receive(irreps, names):
    _IRREPS[:] = irreps
    _FAMILIES.clear()
    _FAMILIES.update(names)


@contextlib.contextmanager
def _workers(jobs):
    """a map over the bundles: in this process for one job, else over processes started afresh and handed the representations
    [2026-12-23, main's M142: they were forked after numpy had run, which hangs where its library keeps threads]"""
    if jobs < 2:
        yield map
        return
    with multiprocessing.get_context("spawn").Pool(jobs, _receive, (list(_IRREPS), dict(_FAMILIES))) as pool:
        yield pool.imap_unordered


def census(level, jobs=1, only=None, say=lambda *a: None):
    """(the quotient, the rows of every bundle, the rows of those with zero modes)"""
    q = B.Quotient(level)
    _receive([q.irrep(i) for i in range(len(q.dims))], B.families())
    todo = only or [(f, i) for f in _FAMILIES for i in range(len(_IRREPS))]
    todo = sorted(todo, key=lambda b: -len(_FAMILIES[b[0]]["a"]) * int(q.dims[b[1]]))
    start = time.time()
    with _workers(jobs) as run:
        rows = []
        for row in run(_count, todo):
            rows.append(row)
            if len(rows) % 100 == 0:
                say("%d of %d bundles, %.0f s" % (len(rows), len(todo), time.time() - start))
        kept = [(r["family"], r["number"], r["waves"]) for r in rows if r["waves"]]
        say("%d bundles with zero modes; each again, with its flows, turns and walls" % len(kept))
        close = list(run(_wave, sorted(kept, key=lambda b: -int(q.dims[b[1]]))))
    signs = B.mirror_signs(q, _FAMILIES, _IRREPS)
    for r in rows + close:
        s = signs.get((r["family"], r["number"]))
        r["mirror"] = dict(zip(("signs", "lines", "at a wall"), s)) if s else None
    order = lambda r: (r["rank"], list(_FAMILIES).index(r["family"]), r["number"])
    return q, sorted(rows, key=order), sorted(close, key=order)


def lone_and_held(row):
    """an odd number of zero modes, one of which stays at zero, by the floor, at each turn tried"""
    return row["waves"] % 2 == 1 and all(v[0] < FLOOR for v in row["turned"].values())


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--level", type=int, default=8)
    ap.add_argument("--out", required=True)
    ap.add_argument("--jobs", type=int, default=os.cpu_count() or 1)
    ap.add_argument("--only", nargs="*", metavar="FAMILY:NUMBER")
    a = ap.parse_args(argv)
    only = [(x.rsplit(":", 1)[0], int(x.rsplit(":", 1)[1])) for x in a.only] if a.only else None
    q, rows, close = census(a.level, a.jobs, only, lambda *x: print(*x, flush=True))
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    head = {"level": a.level, "order": q.order, "representations": len(q.dims), "floor": FLOOR, "first setting": FIRST,
            "cut by rank": {str(k): v for k, v in CUT.items()}, "cut above": 11.0}
    (out / "census.json").write_text(json.dumps(dict(head, bundles=rows), indent=1) + "\n", encoding="utf-8")
    count = {(r["family"], r["number"]): r["waves"] for r in rows}
    held = {(r["family"], r["number"]) for r in close if lone_and_held(r)}
    first = sorted(((r["family"], r["number"]) for r in close), key=lambda b: b not in held)
    rings = [[{"family": b[0], "number": b[1], "turns": x, "waves": count.get(b), "held": b in held} for b, x in c.items()]
             for c in B.circles(q, _FAMILIES, first)]
    more = {"second setting": SECOND, "bundles": close, "turns are in units of one over": B.turn_unit(q), "circles": rings}
    (out / "waves.json").write_text(json.dumps(dict(head, **more), indent=1) + "\n", encoding="utf-8")
    counts = {}
    for r in rows:
        counts[r["waves"]] = counts.get(r["waves"], 0) + 1
    print("level %d: %d bundles; by the number of zero modes: %s; held under a turn: %d, on %d circles" % (
        a.level, len(rows), dict(sorted(counts.items())), len(held), sum(any(m["held"] for m in c) for c in rings)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
