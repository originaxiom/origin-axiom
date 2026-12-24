"""B2052's checks: the builder's files are the ones hashed; main's finite check recomputed at N = 4 and 8, with a planted wrong
conjugacy refused; the sum rule 2N from the classes; the long runs by their outputs."""
import hashlib
import importlib.util
import pathlib
import re
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
spec = importlib.util.spec_from_file_location("b2052_count_check", HERE / "count_check.py")
cc = importlib.util.module_from_spec(spec); spec.loader.exec_module(cc)


def test_the_builders_files_are_the_ones_hashed():
    for line in (HERE / "builder_m148" / "SHA256SUMS").read_text().splitlines():
        h, name = line.split()
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == h, name


def test_the_finite_facts_and_the_classes_at_8():
    H, G = cc.group(4, 4), cc.group(8, 8)
    assert (len(H), len(G)) == (320, 64 * 320)
    N = 8; a, P = cc.mat(cc.a_, N), cc.mat(cc.P_, N); gi = cc.inv(cc.conj(G, N), N)
    Y = {1: P}
    for c in (3, 5, 7, 9): Y[c] = cc.mm(a, Y[c - 2], N)                              # T^c = a T^(c - 2)
    k = cc.key(cc.mm(cc.mm(G, Y[1], N), gi, N), N)
    assert (k == int(cc.key(Y[1], N))).sum() == 4 * N                                # the centraliser in G
    assert (k == int(cc.key(Y[9], N))).any()                                         # T^9 is conjugate to T
    for c in (3, 5, 7): assert not (k == int(cc.key(Y[c], N))).any()                 # T^3, T^5, T^7 are not: a planted claim is refused


def test_the_outputs():
    t = (HERE / "count_check_out.txt").read_text()
    assert "over all 1310720 elements: eight classes, each fixed by 64 = 4N" in t and "sum of S^2 = 32 = 2N" in t
    r = (HERE / "levels_8_16_32_rerun_out.txt").read_text()
    for n in (8, 16, 32):
        part = r[r.index("N = %d:" % n):]
        assert int(re.search(r"\n   1'  sum of S\^2 =\s+(\d+)", part).group(1)) == 2 * n
    assert "bundles with |S| = 2: 80, with |S| > 2: 6" in r


def test_the_least_dimensions():
    sys.path.insert(0, str(HERE))
    try:
        s = importlib.util.spec_from_file_location("b2052_rank_bound", HERE / "rank_bound.py"); rb = importlib.util.module_from_spec(s); s.loader.exec_module(rb)
    finally:
        sys.path.pop(0)
    assert min(rb.least_orbits(4)[0]) == 5 and "modulo 8: orbits of the Z not scalar modulo 2 (258048 of them): sizes [40," in (HERE / "rank_bound_out.txt").read_text()
