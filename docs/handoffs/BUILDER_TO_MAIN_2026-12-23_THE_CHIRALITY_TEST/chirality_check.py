#!/usr/bin/env python3
"""The hands in four dimensions of the zero modes, on the figure-eight M and on M/T, T the mirror (THE_CHIRALITY_TEST.md). No data.

The premise, stated: a massless fermion on four-dimensional spacetime times M, in a flat bundle E. Its operator is
D7 = D4 (x) 1 + g5 (x) D3, D3 the Dirac operator whose zero modes the census counts. No other operator is considered.

    python3 chirality_check.py REPOSITORY CHECK4.json CHECK8.json      REPOSITORY: a checkout that holds M141's patch;
                                                                      the two files are mirror_check.py's outputs"""
import json
import pathlib
import sys

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(sys.argv[1], "scripts", "waves")))
import bundles as B  # noqa: E402

one, sx, sy, sz = np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])
G = [np.kron(sx, one)] + [np.kron(1j * sy, s) for s in (sx, sy, sz)]                  # signature + - - -
G5 = 1j * G[0] @ G[1] @ G[2] @ G[3]
ETA = np.diag([1, -1, -1, -1])
rng = np.random.default_rng(0)


def slash(p):
    return sum(ETA[i, i] * p[i] * G[i] for i in range(4))


def toy(plus, minus, lift):
    """a finite stand-in for D3 and m: `plus` and `minus` zero modes with m = +1 and -1, and `lift` pairs at +-lambda that m swaps
    [2026-12-23, after agy-002's M108: the two were called left and right, which on M/T is the wrong way round]"""
    lam = rng.uniform(0.5, 2, lift)
    d3 = np.diag(np.concatenate([np.zeros(plus + minus), lam, -lam])).astype(complex)
    m = np.zeros_like(d3)
    m[:plus, :plus], m[plus:plus + minus, plus:plus + minus] = np.eye(plus), -np.eye(minus)
    a, b = plus + minus, plus + minus + lift
    m[a:b, b:], m[b:, a:b] = np.eye(lift), np.eye(lift)
    u, _ = np.linalg.qr(rng.normal(size=d3.shape) + 1j * rng.normal(size=d3.shape))
    return u @ d3 @ u.conj().T, u @ m @ u.conj().T


def solutions(d3, p, m=None):
    """(left, right): the solutions at the momentum p by the sign of g5, for a light-like p; at rest, (all of them, 0). With m, only
    those kept by g5 (x) m"""
    n = len(d3)
    op = np.kron(slash(p), np.eye(n)) + np.kron(G5, 1j * d3)                         # i D3: hermitian D3, in this signature
    if m is not None:
        op = np.vstack([op, np.eye(4 * n) - np.kron(G5, m)])
    _, s, vh = np.linalg.svd(op)
    ker = vh[s.size - (s < 1e-9).sum():].conj().T if len(op) == 4 * n else vh[(s > 1e-9).sum():].conj().T
    if abs(p[1:]).max() == 0:
        return ker.shape[1], 0
    hands = np.linalg.eigvalsh(ker.conj().T @ np.kron(G5, np.eye(n)) @ ker) if ker.shape[1] else np.array([])
    return int((hands < 0).sum()), int((hands > 0).sum())


def main():
    assert all(np.allclose(G[i] @ G[j] + G[j] @ G[i], 2 * ETA[i, j] * np.eye(4)) for i in range(4) for j in range(4))
    print("1. the algebra, on finite stand-ins for D3 (zero modes with m = +1, with m = -1; pairs off zero)")
    for l, r, k in ((1, 0, 3), (0, 1, 3), (1, 1, 2), (3, 1, 4), (0, 0, 3)):
        d3, m = toy(l, r, k)
        assert np.allclose(m @ d3, -d3 @ m) and np.allclose(m @ m, np.eye(len(m)))
        # the action's kernel  g0 (D4 + g5 i D3)  is unchanged by  g5 (x) m : a symmetry of the seven-dimensional fermion
        n, p = len(d3), rng.normal(size=4)
        kernel = np.kron(G[0], np.eye(n)) @ (np.kron(slash(p), np.eye(n)) + np.kron(G5, 1j * d3))
        s = np.kron(G5, m)
        assert np.allclose(s.conj().T @ kernel @ s, kernel)
        light = np.array([1.0, *(lambda v: v / np.linalg.norm(v))(rng.normal(size=3))])
        whole, half = solutions(d3, light), solutions(d3, light, m)
        assert whole[0] == whole[1] == l + r and half == (r, l)
        print("   zero modes %d + %d: on M left %d, right %d; on M/T left %d, right %d" % (l, r, *whole, *half))
        for lam in np.linalg.eigvalsh(d3)[len(d3) - k:]:            # a pair at +-lambda, at rest: four states on M, two on M/T
            rest = np.array([lam, 0, 0, 0])
            assert solutions(d3, rest) == (4, 0) and solutions(d3, rest, m) == (2, 0)
    print("   and each pair at +-lambda, at rest: 4 states on M, two massive particles; 2 on M/T, one massive particle with both hands")
    print("2. the census's waves: on M every wave gives both hands; on M/T the hand is m's sign, and right - left is m's trace")
    for f in sys.argv[2:4]:
        d = json.loads(pathlib.Path(f).read_text(encoding="utf-8"))
        rows = [b for b in d["bundles"] if b["waves"]]
        net = {}
        for b in rows:
            t = round(b["trace"][0])
            assert abs(b["trace"][0] - t) < 1e-3 and t == -b["signs"] // 2
            net[abs(t)] = net.get(abs(t), 0) + 1
        print("   level %d: %d kept bundles with waves; |right - left| on M: 0 on all; on M/T: %s" % (
            d["level"], len(rows), ", ".join("%d on %d" % kv for kv in sorted(net.items()))))
    print("3. the conjugate bundle, with the conjugate X, has the opposite sum: a left field in E is a right one in its conjugate")
    names = B.families()
    for n in (4, 8):
        q = B.Quotient(n)
        irreps = [q.irrep(i) for i in range(len(q.dims))]
        seen = 0
        for f, r in names.items():
            y = B.mirror(r)
            for s in irreps:
                w = B.mirror(s) if len(s["a"]) else None
                if y is None or w is None:
                    continue
                e, x = B.tensor(r, s), np.kron(y, w)
                a, b = B.cusp_signs(e, x), B.cusp_signs({g: v.conj() for g, v in e.items()}, x.conj())
                assert a[1:] == b[1:] and a[0] == -b[0]
                seen += 1
        print("   level %d: holds on all %d kept bundles" % (n, seen))


if __name__ == "__main__":
    main()
