#!/usr/bin/env python3
"""Post hoc, after s03_check.py's runs and its cold referee (written after both were read): D4's four-punctured-sphere
member, the pseudo-Anosov of dilatation phi^2 on S_0,4. Its mapping torus, built here as the closure of the 3-braid
s1 s2^-1 (LR's map on S_0,4) together with the braid axis, by SnapPy: its identification, H_1 and volume. If H_1 is
torsion-free, S03 keeps that member, which ties m004 under D4's polynomial rule, so D4 is "no". Not a condition."""
import warnings

warnings.filterwarnings("ignore")
import snappy  # noqa: E402

E = snappy.Link(braid_closure=[1, -2, 3, 2, 1, 1, 2, 3]).exterior()
print("cusps %d, H_1 %s, volume %s, identify %s" % (E.num_cusps(), E.homology(), E.volume(), E.identify()))
print("m004 volume %s, twice it %s" % (snappy.Manifold("m004").volume(), 2 * snappy.Manifold("m004").volume()))
