#!/usr/bin/env python3
"""S for every bundle f x rho that the mirror keeps at a level, by group theory alone: from twisted.c's classes of the coset G T and the
action of class sums on them come the characters of rho's extensions on G T; S is a sum of their values at T^j and T^j l. No solver, no data.

    gcc -O2 -o twisted twisted.c;  ./twisted 16 t16.json
    for p in 0 1 2; do ./twisted 32 t32_$p.json $p 3 & done; wait             about two minutes and 1.2 GB for each of the three
    python3 signs_from_classes.py REPOSITORY t16.json t32_0.json+t32_1.json+t32_2.json     REPOSITORY: a checkout with M141's patch"""
import json
import pathlib
import sys
from collections import Counter

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(sys.argv[1], "scripts", "waves")))
import bundles as B  # noqa: E402
import flow as F  # noqa: E402


def characters(d):
    """(rows: the extended characters on the classes, up to a sign each; the least gap; the worst miss)"""
    n, size, inverse = d["classes"], np.array(d["sizes"], float), np.array(d["inverse"])
    assert size.sum() == d["order"]
    root, rng, h = np.sqrt(size), np.random.default_rng(0), np.zeros((n, n), complex)
    acts = [np.array(a["rows"], float) / a["size"] for a in d["actions"].values()]
    for m in acts:
        assert abs(m.sum(1) - 1).max() < 1e-12
        m, z = m * root[:, None] / root[None], rng.normal() + 1j * rng.normal()
        h += z * m + np.conj(z) * m.T
    w, v = np.linalg.eigh(h)
    gap = np.diff(w).min()
    assert gap > 1e-6, "the class sums do not separate the representations"
    chi = (v / root[:, None]).T * np.sqrt(d["order"])                       # the sum over G T of |chi|^2 is |G|
    for row in chi:                                                         # its phase, up to a sign: chi(1/y) = conj chi(y)
        j = np.argmax(abs(row))
        row *= np.sqrt(np.conj(row[j] * row[inverse[j]]) / abs(row[j]) ** 2)
    miss, k = abs(chi[:, inverse] - chi.conj()).max(), np.argmax(abs(chi), 1)
    for m in acts:
        y = m @ chi.T
        miss = max(miss, abs(y - y[k, range(n)] / chi.T[k, range(n)] * chi.T).max())
    return chi, gap, miss


def main():
    fam = B.families()
    lift = {f: B.mirror(r) for f, r in fam.items()}
    for path in sys.argv[2:]:
        parts = [json.loads(pathlib.Path(p).read_text(encoding="utf-8")) for p in path.split("+")]
        d = parts[0]
        for e in parts[1:]:
            assert e["sizes"] == d["sizes"] and e["T^c l^i"] == d["T^c l^i"]
            d["actions"].update(e["actions"])
        n, at, (chi, gap, miss) = d["N"], np.array(d["T^c l^i"]), characters(d)
        assert all((at[c] == at[c % 4]).all() for c in range(12))                       # T^(c+8) l^i ~ T^c l^i
        f = np.stack([chi[:, at[c, 0]] - chi[:, at[c, 1]] for c in range(4)], 1)            # F_1, F_3, F_5, F_7
        nr = np.stack([sum(f[:, c] * np.exp(-2j * np.pi * r * (2 * c + 1) / 8) for c in range(4)) / 8 for r in range(4)], 1)
        whole = np.round(nr.real)
        assert abs(nr - whole).max() < 1e-6 and (whole.T @ whole == n // 2 * np.eye(4)).all()
        print("N = %d: %d representations kept by the mirror; least gap %.0e, characters miss by %.0e" % (n, len(chi), gap, miss))
        print("   n0 .. n3 are whole, and the sums of n_r n_s are N/2 on the diagonal and 0 off it")
        two = four = waves = 0
        for name, x in lift.items():
            sign, s = round(np.trace(F.word(F.longitude_word(), B.images(fam[name]))).real / len(x)), 0
            for j in range(1, 6 * n, 2):
                c = (j % 8 - 1) // 2
                s = s - 1j / (6 * n) / np.tan(np.pi * j / (6 * n)) * np.trace(np.linalg.matrix_power(x, j % 24)) * (
                    chi[:, at[c, 0]] - sign * chi[:, at[c, 1]])
            assert abs(s.imag).max() < 1e-6 and abs(s.real - np.round(s.real)).max() < 1e-6
            s = np.round(s.real).astype(int)
            if name == "1'":
                assert (abs(s) == abs(whole @ [1, 1, 1, -1])).all()
            print("   %-3s sum of S^2 = %3d = %.1f N; |S|: %s" % (name, (s ** 2).sum(), (s ** 2).sum() / n, dict(sorted(Counter(abs(s).tolist()).items()))))
            two, four, waves = two + int((abs(s) == 2).sum()), four + int((abs(s) > 2).sum()), waves + int((abs(s) // 2).sum())
        print("   bundles with |S| = 2: %d, with |S| > 2: %d; the sum of |S|/2 over the bundles with S even: %d" % (two, four, waves))


if __name__ == "__main__":
    main()
