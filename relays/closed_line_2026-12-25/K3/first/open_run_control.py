"""K3, first computation: the control of the method on the OPEN run, Gamma(run) = <a, b, T | T a T^-1 = psi(a), T b T^-1 = psi(b)>.

The open run is a bundle of once-punctured tori over the circle, so three things are known beforehand:
  (1) the trivial line: h1 = the rank of the first homology = 1;
  (2) the exact sequence of a group F2 extended by Z (the five-term sequence; standard, from memory, not read here):
          h1(Gamma; W) = h0(Gamma; W) + dim of the classes in H^1(F2; W) that T keeps,
      where T sends a cocycle z of F2 to x -> rho(T)^-1 z(psi(x)).  This is computed below by code that uses no Fox rule:
      z(psi(x)) is read off the word psi(x) from its right end by z(g h) = z(g) + rho(g) z(h), with sympy matrices;
  (3) the record's own number for V (B2064, the kept output of its script flat_motions.py, made there with sympy on affine motions):
      dimension 3 on a run that leaves the cube unturned and 1 on every other odd run, half turns among them.
The Fox computation of decisive.py is run on the open group and set against the three.

Two steps of the argument on RESULT.md are tested as well, on every run of at most 6 adds:
  (4) for a bundle that is a sum of non-trivial signs on a, b (the lines chi, V and S):  h1(open) = dim ker(rho(T) + 1);
  (5) closing: h1(closed) is at most h1(open), and equal to it when rho(T) has no eigenvalue 1.

Run as:  python3 open_run_control.py > open_run_control_out.txt        (needs sympy; exact)
"""
import pathlib
import sys

import sympy as sp

import decisive as d

HERE = pathlib.Path(__file__).resolve().parent


def mat(m):
    return sp.Matrix(m)


def cocycle_on_word(rep, w):
    """(Za, Zb) with z(w) = Za z(a) + Zb z(b) for every cocycle z of the free group, read from the right end of w"""
    dim = len(rep[d.A])
    za, zb = sp.zeros(dim, dim), sp.zeros(dim, dim)
    for g in reversed(w):
        r = mat(rep[abs(g)])
        if g < 0:
            r = r.inv()
        za, zb = r * za, r * zb                      # z(g rest) = z(g) + rho(g) z(rest)
        own = sp.eye(dim) if g > 0 else -r           # z(x) = itself;  z(x^-1) = -rho(x)^-1 z(x)
        if abs(g) == d.A:
            za += own
        else:
            zb += own
    return za, zb


def h1_by_the_sequence(rep, pa, pb):
    dim = len(rep[d.A])
    tinv = mat(rep[d.T]).inv()
    rows = []
    for w in (pa, pb):
        za, zb = cocycle_on_word(rep, w)
        rows.append((tinv * za).row_join(tinv * zb))
    phi = rows[0].col_join(rows[1])
    cob = (mat(rep[d.A]) - sp.eye(dim)).col_join(mat(rep[d.B]) - sp.eye(dim))
    fixed = sp.Matrix.vstack(*[mat(rep[g]) - sp.eye(dim) for g in (d.A, d.B, d.T)])
    h0 = dim - fixed.rank()
    return h0 + 2 * dim - (phi - sp.eye(2 * dim)).row_join(cob).rank()


def main():
    bad = 0
    print("the open run: Fox calculus (decisive.py) against what the open space must give")
    print()
    runs = d.all_runs()
    table = {}
    for run in runs:
        o = d.study(run, closed=False)
        bad += len(o["faults"]) + len(o["dropped"])
        b = d.bundles(run, o["C"])
        seq = {name: h1_by_the_sequence(b[name], *o["psi"]) for name in o["h1"]}
        table[run] = (o, b, seq)
    for run in d.OPEN_RUNS:
        o, b, seq = table[run]
        print("open run %s, the cube turned by %s; the group made abelian: %s" % (run, d.TURN[o["turn"]], d.fmt_ab(o["ab"])))
        for name in d.COLUMNS:
            if name in o["h1"]:
                print("   %-9s h0 = %d   h1 by Fox calculus = %d   by the exact sequence = %d" % (name, o["h0"][name], o["h1"][name], seq[name]))
        ok = o["h1"]["W0"] == 1 and o["ab"].count(0) == 1
        bad += not ok
        print("   (1) the trivial line gives the rank of the first homology, 1: %s" % ok)
        print()
    n_b = sum(len(o["h1"]) for o, _, _ in table.values())
    agree = sum(1 for o, _, seq in table.values() for k in o["h1"] if o["h1"][k] == seq[k])
    bad += n_b - agree
    print("(1) the trivial line has h1 = 1 on %d of the %d odd runs of at most %d adds" % (sum(1 for o, _, _ in table.values() if o["h1"]["W0"] == 1), len(runs), d.MAX_ADDS))
    print("(2) Fox calculus and the exact sequence agree on %d of %d bundles, on all %d runs (half turns among them)" % (agree, n_b, len(runs)))
    rec = sum(1 for o, _, _ in table.values() if o["h1"]["V"] == (3 if o["turn"] == 3 else 1))
    bad += len(runs) - rec
    print("(3) V has the record's dimension (3 unturned, 1 otherwise) on %d of %d runs" % (rec, len(runs)))
    # (4) sums of non-trivial signs
    n4 = ok4 = 0
    for o, b, _ in table.values():
        for name in o["h1"]:
            if name in ("V", "S") or name.startswith("chi"):
                dim = len(b[name][d.A])
                n4 += 1
                ok4 += o["h1"][name] == dim - (mat(b[name][d.T]) + sp.eye(dim)).rank()
    bad += n4 - ok4
    print("(4) h1(open) = dim ker(rho(T) + 1) for the lines chi, V and S: %d of %d" % (ok4, n4))
    # (5) the closing
    n5 = le = eq = n_free = 0
    for run in runs:
        o, b, _ = table[run]
        c = d.study(run)
        if not c["n"]:
            continue
        for name in c["h1"]:
            dim = len(b[name][d.A])
            n5 += 1
            le += c["h1"][name] <= o["h1"][name]
            if (mat(b[name][d.T]) - sp.eye(dim)).rank() == dim:
                n_free += 1
                eq += c["h1"][name] == o["h1"][name]
    bad += (n5 - le) + (n_free - eq)
    print("(5) on the %d runs with a hand: h1(closed) <= h1(open) for %d of %d bundles; where rho(T) has no eigenvalue 1, equal for %d of %d"
          % (sum(1 for r in runs if d.study(r)["n"]), le, n5, eq, n_free))
    print()
    print("disagreements in all: %d" % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
