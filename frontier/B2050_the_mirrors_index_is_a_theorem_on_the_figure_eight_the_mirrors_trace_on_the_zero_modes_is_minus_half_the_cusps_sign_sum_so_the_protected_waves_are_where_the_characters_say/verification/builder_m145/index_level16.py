#!/usr/bin/env python3
"""The formula of THE_MIRRORS_INDEX_V2.md on the 24 bundles of level 16 that hold a protected wave: the waves by the solver, then the
mirror's operator on them, as `mirror_check.py` does it. No data.

    python3 index_level16.py REPOSITORY LEVEL16_FOLDER [JOBS]       REPOSITORY: a checkout that holds M141's patch; the folder: M142's,
                                                                    with the_24.json and the_24_representations.npz"""
import importlib.util
import json
import multiprocessing
import pathlib
import sys

import numpy as np

sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("mirror_check", pathlib.Path(__file__).resolve().parent / "mirror_check.py")
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
B = C.B


def job(a):
    name, r, x, signs = a
    return name, signs, C.look(r, x)


def main():
    folder, names = pathlib.Path(sys.argv[2]), B.families()
    z = np.load(folder / "the_24_representations.npz")
    todo = []
    for row in json.loads((folder / "the_24.json").read_text(encoding="utf-8")):
        r = {g: z["%d_%s" % (row["number"], g)] for g in "ab"}
        e, x = B.tensor(names[row["family"]], r), np.kron(B.mirror(names[row["family"]]), B.mirror(r))
        todo.append(("%s x %d" % (row["family"], row["number"]), e, x, B.cusp_signs(e, x)[0]))
    with multiprocessing.get_context("spawn").Pool(int(sys.argv[3]) if len(sys.argv) > 3 else 1) as pool:
        got = list(pool.imap(job, todo))
    bad = [n for n, s, g in got if g is None or abs(g["trace"] + s / 2) > 1e-3]
    print("level 16: %d bundles, signs +2 on %d and -2 on %d; trace = -signs/2 fails on %d; the traces miss by at most %.0e" % (
        len(got), sum(s == 2 for _, s, _ in got), sum(s == -2 for _, s, _ in got), len(bad),
        max(abs(g["trace"] + s / 2) for _, s, g in got if g)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
