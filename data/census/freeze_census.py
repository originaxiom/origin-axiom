#!/usr/bin/env python3
"""Freeze the census every census card cites (main, 2026-11-30; data-free): the 1,199 orientable one-cusped manifolds
of SnapPy's census with at most 6 tetrahedra (m003 to s961), each with its triangulation (SnapPy's own text, which
is the gluing data), its fundamental group presentation as SnapPy gives it with the options named below, its peripheral
words (meridian, longitude) in that presentation, and its first homology. A banking seat reads this file instead of
running SnapPy, which is not an allowed package; a card cites the file and its SHA-256.

    python3 data/census/freeze_census.py      # writes data/census/census_le6_one_cusped.json and prints its SHA-256
"""
import hashlib
import json
import pathlib
import warnings

warnings.filterwarnings("ignore")
import snappy  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
OPTIONS = dict(simplify_presentation=True, fillings_may_affect_generators=True, minimize_number_of_generators=True,
               try_hard_to_shorten_relators=True)


def entry(M):
    G = M.fundamental_group(**OPTIONS)
    per = G.peripheral_curves()
    return {"name": M.name(), "tetrahedra": M.num_tetrahedra(), "triangulation": M._to_string(),
            "generators": list(G.generators()), "relators": list(G.relators()),
            "meridian": per[0][0], "longitude": per[0][1], "homology": str(M.homology())}


def main():
    rows = [entry(M) for n in range(1, 7) for M in snappy.OrientableCuspedCensus(tets=n) if M.num_cusps() == 1]
    out = {"about": "SnapPy's orientable cusped census, one cusp, at most 6 tetrahedra, frozen by main on 2026-11-30",
           "snappy": snappy.__version__, "fundamental_group_options": OPTIONS, "count": len(rows), "manifolds": rows}
    p = HERE / "census_le6_one_cusped.json"
    p.write_text(json.dumps(out, indent=0, sort_keys=True) + "\n", encoding="utf-8")
    print("%d manifolds, SnapPy %s; %s SHA-256 %s" % (len(rows), snappy.__version__, p.name,
                                                      hashlib.sha256(p.read_bytes()).hexdigest()))


if __name__ == "__main__":
    main()
