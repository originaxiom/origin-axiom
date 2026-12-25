"""K3, first computation: the state on the two-sided cover of a closed run.  A remark beside the decisive claim.

The two-sided cover of the closed run is the kernel of We in Gamma(run, n).  With s = T T it is
        Gamma'(run, n) = <a, b, s | s a s^-1 = psi(psi(a)), s b s^-1 = psi(psi(b)), s^n = 1>,
an orientable bundle of once-punctured tori closed along s with an axis of order n.  On it the state's own algebra is
a -> diag(1,-1,-1), b -> diag(-1,1,-1), s -> C C.  Restricted to the cover, S and V are the same bundle, and the lemma on
induced modules (from memory, not read here) gives  h1(cover; S) = h1(Gamma; S) + h1(Gamma; V).
Here the left side is computed by itself, by Fox calculus on the presentation above, and set against the right side from
the table.  The group made abelian is printed too; the GAP program prints the same group's invariants as prime powers.

Standard library only; exact.  Run as:  python3 two_sided_cover.py > two_sided_cover_out.txt
"""
import sys

import decisive as d


def main():
    bad = 0
    for run in d.all_runs():
        st = d.study(run)
        if not st["n"]:
            continue
        pa, pb = d.psi(run + run)                                     # the letters applied twice: psi after psi
        again = tuple(g2 for g in st["psi"][0] for g2 in (st["psi"][abs(g) - 1] if g > 0 else d.inv(st["psi"][abs(g) - 1])))
        bad += d.red(again) != pa                                     # psi(psi(a)), made a second way
        rel = [d.red((d.T, d.A, -d.T) + d.inv(pa)), d.red((d.T, d.B, -d.T) + d.inv(pb)), (d.T,) * st["n"]]
        c2 = d.mm(st["C"], st["C"])
        rep = {d.A: [[1, 0, 0], [0, -1, 0], [0, 0, -1]], d.B: [[-1, 0, 0], [0, 1, 0], [0, 0, -1]], d.T: c2}
        fails = d.failed_relators(rep, rel)
        z0, z1, not_hom, outside, cob_ok = d.cohomology(rep, rel)
        want = st["h1"]["S"] + st["h1"]["V"]
        ok = (not fails) and not_hom == 0 and outside == 0 and cob_ok and z1 == want
        bad += not ok
        print("run %-7s n = %d  the cover made abelian: %-22s the state's algebra on the cover: h0 = %d, h1 = %d;  h1(S) + h1(V) on the closed run = %d + %d: %s"
              % (run, st["n"], d.fmt_ab(d.abelian_invariants(rel)), z0, z1, st["h1"]["S"], st["h1"]["V"], "the same" if ok else "NOT the same"))
    print()
    print("faults: %d" % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
