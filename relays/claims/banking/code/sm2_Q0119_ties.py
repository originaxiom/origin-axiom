#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0119, the part main's frozen census lets a banking seat check. Standard library only.

    python3 relays/claims/banking/code/sm2_Q0119_ties.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0119_ties.py --control  # m003's volume read as 2.1: the M2 tie must break, exit 1

What the card computes, and why I cannot recompute it:
  * A SnapPy 3.3.2 / snappy_manifolds extraction, and knot tables to 12 crossings (Alexander polynomials, exceptional
    slopes, arithmetic invariants). SnapPy is not among the rerun's allowed packages, and the card's decisive script
    checks the extraction's files rather than computing the census.
  * Orderings, restrictions, pass rule and dating rule in A94, which lies on the producer's branch at dd9b784d8, not on
    main.
What I check, from main's frozen census (data/census/census_le6_one_cusped.json, SHA-256 217e996c...):
  * C5, the census to 5 tetrahedra, has 286 manifolds (the card's "283rd of 286").
  * Under M1 (tetrahedra) and M2 (volume), m004 ties with m003: both have 2 tetrahedra and volume 2.02988321, and no
    other manifold has 2 or fewer tetrahedra or a smaller volume. So m004 is first but not alone without a restriction.
  * Of the two, only m004 has H_1 = Z, as a knot complement in S^3 must. So "a knot complement in S^3" leaves it alone.
The dating rule is checked by hand, against main's full history (not here: the rerun's tree has no history).
"""
import hashlib, json, pathlib, re, sys

CONTROL = "--control" in sys.argv
ROOT = pathlib.Path(__file__).resolve().parents[4]
raw = (ROOT / "data/census/census_le6_one_cusped.json").read_bytes()
SHA_OK = hashlib.sha256(raw).hexdigest() == "217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d"
MAN = json.loads(raw)["manifolds"]
def vol(m):
    v = re.search(r"geometric_solution\s+([0-9.]+)", m["triangulation"]).group(1)
    return "2.1" if CONTROL and m["name"] == "m003" else v
C5 = [m for m in MAN if m["tetrahedra"] <= 5]
low_tets = sorted(m["name"] for m in C5 if m["tetrahedra"] == min(x["tetrahedra"] for x in C5))
vmin = min(float(vol(m)) for m in C5)
low_vol = sorted(m["name"] for m in C5 if float(vol(m)) == vmin)
hz = sorted(m["name"] for m in C5 if m["name"] in low_tets and m["homology"] == "Z")
print("C5: %d manifolds; fewest tetrahedra: %s; smallest volume: %s at %s; of the tied ones, H_1 = Z: %s" % (len(C5), low_tets, low_vol, vmin, hz))
ok = SHA_OK and len(C5) == 286 and low_tets == ["m003", "m004"] and low_vol == ["m003", "m004"] and hz == ["m004"]
print("DECISIVE: in C5 (286), m004 is first but tied with m003 under M1 and M2, and alone once restricted to H_1 = Z (a knot complement): %s" % ok)
print("NOT COMPUTED: the thirteen orderings and the restriction subsets (a SnapPy extraction and knot tables, outside the allowed"
      " packages), and A94's definitions (off main)")
print("RESULT: %s" % ("RETURN: the census is not recomputable from the card; what main's census shows agrees with it" if ok and not CONTROL
                      else "the checks do not reproduce"))
sys.exit(0 if ok and not CONTROL else 1)
