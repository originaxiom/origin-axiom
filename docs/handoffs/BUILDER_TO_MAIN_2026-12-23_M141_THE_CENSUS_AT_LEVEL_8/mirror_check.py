#!/usr/bin/env python3
"""The mirror acting on the zero modes themselves, against THE_MIRRORS_INDEX.md: trace = -1/2 (the sum of the signs at the cusp).

For a bundle the mirror keeps, X as in `bundles.mirror`, the operator is (M psi)(P) = X (x) sigma_y psi(T^-1 P), T(z, t) =
(conj z + p, t), p = (1 + sqrt-3)/2. On the wave's terms: (k, c) goes to (conj k, -(k/|k|) exp(-i Re(k p)) X c). Asked here, for
every kept bundle of a level that has zero modes: is M psi a zero mode again, is M M = 1, what is M's trace on the zero modes,
and does M reverse the flow? The solver knows nothing of the mirror. No data.

    python3 mirror_check.py REPOSITORY LEVEL [OUT.json]        REPOSITORY: a checkout that holds M141's patch"""
import json
import pathlib
import sys

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(sys.argv[1], "scripts", "waves")))
import bundles as B  # noqa: E402
import flow as F  # noqa: E402
import zero_modes as Z  # noqa: E402

P = np.exp(1j * np.pi / 3)


def mirrored(terms, x):
    return [(k.conjugate(), -(k / abs(k)) * np.exp(-1j * (k * P).real) * (x @ c)) for k, c in terms]


def coefficients(waves):
    """the waves as columns over one list of (frequency, component), each weighted as at height 0.9"""
    keys = {}
    for w in waves:
        for k, _ in w:
            keys.setdefault((round(k.real, 6), round(k.imag, 6)), len(keys))
    d = len(waves[0][0][1])
    out = np.zeros((len(keys) * d, len(waves)), complex)
    for j, w in enumerate(waves):
        for k, c in w:
            i = keys[round(k.real, 6), round(k.imag, 6)] * d
            out[i:i + d, j] += c * np.exp(-0.9 * abs(k))
    return out


def look(r, x, setting=Z.SECOND):
    s, found = Z.waves(r, 4, setting)
    if not found:
        return None
    n, images = len(found), [mirrored(w, x) for w in found]
    c = coefficients(found + images)
    m, *_ = np.linalg.lstsq(c[:, :n], c[:, n:], rcond=None)
    return {"waves": n, "trace": complex(np.trace(m)), "M psi is a zero mode, missing by": float(abs(c[:, :n] @ m - c[:, n:]).max() / abs(c).max()),
            "M M = 1 missing by": float(abs(m @ m - np.eye(n)).max())}


def main():
    level = int(sys.argv[2])
    # the spinors' law that makes M psi a section: U(T g T^-1, T P) sigma_y = sigma_y U(g, P) in form, checked at a and b
    t = np.array([[1, P], [0, 1]])
    z, h, sy = np.array([0.31 + 0.22j]), np.array([0.83]), F.SIGMA[1]
    for g in (F.A, F.B):
        g2 = t @ g.conj() @ np.linalg.inv(t)
        assert abs(F.rotation(g2, z.conj() + P, h)[0] @ sy - sy @ F.rotation(g, z, h)[0]).max() < 1e-12
    assert np.allclose(t @ F.B.conj() @ np.linalg.inv(t), F.B @ F.A @ np.linalg.inv(F.B)) and np.allclose(t @ t.conj(), F.A)
    q, names = B.Quotient(level), B.families()
    irreps = [q.irrep(i) for i in range(len(q.dims))]
    left, right = {f: B.mirror(r) for f, r in names.items()}, [B.mirror(r) for r in irreps]
    rows = []
    for f, y in left.items():
        for i, w in enumerate(right):
            if y is None or w is None:
                continue
            r, x = B.tensor(names[f], irreps[i]), np.kron(y, w)
            signs, lines, wall = B.cusp_signs(r, x)
            zero = sum(1 for a, b in zip(*B.cusp_lines(r)[1:]) if min(a, 1 - a) < 1e-9 and min(b, 1 - b) < 1e-9)
            got = look(r, x)
            row = {"family": f, "number": i, "rank": len(r["a"]), "signs": signs, "lines at zero frequency": zero}
            row.update({"waves": 0} if got is None else got)
            rows.append(row)
            if got:
                print("%-3s x %3d rank %2d: signs %+d, waves %d, trace %+.6f%+.0ei, zero mode to %.0e, MM = 1 to %.0e" % (
                    f, i, row["rank"], signs, got["waves"], got["trace"].real, got["trace"].imag,
                    got["M psi is a zero mode, missing by"], got["M M = 1 missing by"]), flush=True)
                row["trace"] = [got["trace"].real, got["trace"].imag]
    open_ = [r for r in rows if not r["lines at zero frequency"]]
    bad = [r for r in open_ if abs((r["trace"][0] if r["waves"] else 0) + r["signs"] / 2) > 1e-3]
    print("level %d: %d bundles kept, %d with no line at zero frequency; trace = -signs/2 fails on %d of them" % (
        level, len(rows), len(open_), len(bad)))
    if len(sys.argv) > 3:
        pathlib.Path(sys.argv[3]).write_text(json.dumps({"level": level, "bundles": rows}, indent=1) + "\n", encoding="utf-8")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
