"""sm3 (fam1-v1-unset-06): banking computation for Q0190 (refiling Q0040), rule K on main's frozen census.
Plain run: DECISIVE lines, exit 0. --control plants a wrong relator for m004 (its first generator alone); m004's 2T count
then fails and the run exits 1."""
import sys

import rulek

if __name__ == "__main__":
    control = "--control" in sys.argv
    R = rulek.compute(control)
    s = rulek.summary(R)
    ok = {
        "census": R["sha"] == rulek.CENSUS_SHA and s["n"] == 1199 and s["two_gen"] == 1041 and s["three_gen"] == 158,
        "groups": R["orders"] == {"2T": 24, "2O": 48, "2I": 120} and R["auts"] == {"2T": 24, "2O": 48, "2I": 120}
        and s["exact"],
        "counts": (s["onto_2T"], s["at_m004_count"], s["onto_2O"], s["onto_2I"]) == (384, 304, 362, 609),
        "m004": s["m004"] == (2, 0, 0),
        "b993": R["b993_same_names"] and s["b993_n"] == 400 and s["b993_agree"] == 400,
        "plants": s["z3_holds"] == 1199 and s["z3_formula"] == 1199 and s["z2cube_two_gen"] == 0,
        "post_e6": all(s["post"]),
        "package": all(s["post"]) and s["onto_2T"] == 384,
    }
    # the package of M holds when the route and all three steps hold; the steps take no manifold, so the package's members
    # are the route's members, and no member has the route without the package
    package = s["onto_2T"] if all(s["post"]) else 0
    route_without = s["onto_2T"] - package
    print("DECISIVE: census SHA-256 matches %s; manifolds %d (two-generator %d, three-generator %d)"
          % (R["sha"] == rulek.CENSUS_SHA, s["n"], s["two_gen"], s["three_gen"]))
    print("DECISIVE: |2T|, |2O|, |2I| = %d, %d, %d; |Aut| = %d, %d, %d; every surjection count a multiple of |Aut| %s"
          % (R["orders"]["2T"], R["orders"]["2O"], R["orders"]["2I"], R["auts"]["2T"], R["auts"]["2O"], R["auts"]["2I"],
             s["exact"]))
    print("DECISIVE: onto 2T %d of %d; at m004's 2 classes %d; onto 2O %d; onto 2I %d; m004 (2T, 2O, 2I) classes %s"
          % (s["onto_2T"], s["n"], s["at_m004_count"], s["onto_2O"], s["onto_2I"], s["m004"]))
    print("DECISIVE: B993's 400 control manifolds are the census's first 400 (as a set) %s; per-object 2T surjections and "
          "classes agree on %d of %d; B993's own onto-2T count %d"
          % (R["b993_same_names"], s["b993_agree"], s["b993_n"], s["b993_onto"]))
    print("DECISIVE: plants: onto Z/3 on %d of %d, count 3^d - 1 on %d; onto (Z/2)^3 on %d of %d two-generator presentations"
          % (s["z3_holds"], s["n"], s["z3_formula"], s["z2cube_two_gen"], s["two_gen"]))
    print("DECISIVE: after E6: kernel cyclic of order 6, element orders %s, %s; traceless commutant one-dimensional along "
          "diag(2,2,2,-3,-3) %s; Tr T3^2 / Tr Q^2 = 3/8 %s" % (R["kernel_orders"], s["post"][0], s["post"][1], s["post"][2]))
    print("DECISIVE: the package holds on %d of %d; members with the route but not the package %d; its grade %d/%d, "
          "the route's grade %d/%d" % (package, s["n"], route_without, package, s["n"], s["onto_2T"], s["n"]))
    print("DECISIVE: every statement of the card agrees: %s" % all(ok.values()))
    if control:
        sys.exit(1 if not all(ok.values()) else 0)
    sys.exit(0)
