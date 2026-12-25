"""K3, first computation: the table made a second time inside this folder, by code that shares nothing with decisive.py.

This is NOT the package's second computation (that is another folder, not opened here).  It is this computation's own
test of itself.  Differences from decisive.py, on purpose:
  - words are strings (a, b, t; capitals are inverses), not tuples of integers;
  - runs are made as the record makes them (B2053, common_point.py): compositions of the number of adds with an odd number
    of parts, one for each class under rotation;
  - the lift U is a 2 x 2 matrix with Gaussian integer entries (i -> diag(I, -I), j -> ((0, 1), (-1, 0))), not a 4-tuple;
  - no Fox rule is used: for each bundle W the generators are put into the affine group of W with unknown shifts,
    g -> (rho(g), v_g; 0, 1), each relator is multiplied out there with sympy (inverses by matrix inversion), and the
    shift of the product, which is linear in the unknowns, is set to 0.  The rank of that system gives the cocycles.

It then compares, entry by entry, with h1_table.tsv and h0_table.tsv (written by closed_run_h1.py) and, where the file is
there, with the kept output of the GAP program (gap_second_program_out.txt), which uses subgroups of finite index.
It also runs every rotation of every run: a rotation of a cyclic word gives a conjugate psi, so the same numbers.

Run as:  python3 crosscheck.py > crosscheck_out.txt      (needs sympy; exact; about a minute)
"""
import itertools
import pathlib
import re
import sys

import sympy as sp

HERE = pathlib.Path(__file__).resolve().parent
I2 = sp.eye(2)
QI = sp.Matrix([[sp.I, 0], [0, -sp.I]])
QJ = sp.Matrix([[0, 1], [-1, 0]])
QK = QI * QJ
UL, UP = I2 - QI, QI + QJ
PAR = ((0, 1), (1, 0), (1, 1))


def inv(w):
    return w[::-1].swapcase()


def red(w):
    out = []
    for c in w:
        if out and out[-1] == c.swapcase():
            out.pop()
        else:
            out.append(c)
    return "".join(out)


def sub(letter, w):
    table = {"L": {"a": "a", "b": "ba", "A": "A", "B": "AB"}, "P": {"a": "b", "b": "a", "A": "B", "B": "A"}}[letter]
    return red("".join(table[c] for c in w))


def psi(lp):
    x, y = "a", "b"
    for c in lp:
        x, y = sub(c, x), sub(c, y)
    return x, y


def classes(max_adds):
    """the record's members: compositions with an odd number of parts, up to rotation; each as the list of its rotations in L, F"""
    out = []
    for n in range(1, max_adds + 1):
        seen = set()
        for k in range(1, n + 1, 2):
            for cut in itertools.combinations(range(1, n), k - 1):
                parts = tuple(y - x for x, y in zip((0,) + cut, cut + (n,)))
                key = min(parts[i:] + parts[:i] for i in range(k))
                if key in seen:
                    continue
                seen.add(key)
                word = "".join("L" * (m - 1) + "F" for m in key)
                out.append(sorted({word[i:] + word[:i] for i in range(n)}))
    return out


def quat_word(w):
    m = I2
    for c in w:
        m = m * {"a": QI, "b": QJ, "A": -QI, "B": -QJ}[c]
    return m


def turn(lp):
    ex = lambda m: m.applyfunc(sp.expand)
    u = I2
    for c in lp:
        u = ex((UL if c == "L" else UP) * u)
    pa, pb = psi(lp)
    assert ex(u * QI) == ex(quat_word(pa) * u) and ex(u * QJ) == ex(quat_word(pb) * u), lp
    ui = u.inv()
    basis = (QI, QJ, QK)
    return sp.Matrix(3, 3, lambda r, s: sp.nsimplify(sp.simplify(-(basis[r] * u * basis[s] * ui).trace() / 2)))


def h01(rep, rels):
    """(h0, h1), or None if some relator is not the identity in W"""
    dim = rep["a"].rows
    syms = sp.symbols("v0:%d" % (3 * dim))
    aff = {}
    for k, g in enumerate("abt"):
        m = rep[g].row_join(sp.Matrix(syms[k * dim:(k + 1) * dim])).col_join(sp.Matrix([[0] * dim + [1]]))
        aff[g], aff[g.upper()] = m, m.inv()
    eqs = []
    for r in rels:
        x = sp.eye(dim + 1)
        for c in r:
            x = (x * aff[c]).applyfunc(sp.expand)
        if x[:dim, :dim] != sp.eye(dim):
            return None
        eqs.extend(x[:dim, dim])
    system = sp.Matrix([[e.coeff(s) for s in syms] for e in eqs])
    fixed = sp.Matrix.vstack(*[rep[g] - sp.eye(dim) for g in "abt"])
    h0 = dim - fixed.rank()
    return h0, 3 * dim - system.rank() - dim + h0


def study(run):
    lp = run.replace("F", "LP")
    pa, pb = psi(lp)
    c = turn(lp)
    t = c.trace()
    if t == -1:
        return None
    n = {3: 1, 1: 2, 0: 3}[t]
    rels = [red("taT" + inv(pa)), red("tbT" + inv(pb)), "t" * (2 * n)]
    da, db = sp.diag(1, -1, -1), sp.diag(-1, 1, -1)
    kept = [(p, q) for p, q in PAR
            if (-1) ** (p * (pa.count("a") + pa.count("A")) + q * (pa.count("b") + pa.count("B"))) == (-1) ** p
            and (-1) ** (p * (pb.count("a") + pb.count("A")) + q * (pb.count("b") + pb.count("B"))) == (-1) ** q]
    one = sp.Matrix([[1]])
    b = {"W0": {"a": one, "b": one, "t": one}, "We": {"a": one, "b": one, "t": -one}}
    for p, q in kept:
        b["chi%d%d+" % (p, q)] = {"a": (-1) ** p * one, "b": (-1) ** q * one, "t": one}
        b["chi%d%d-" % (p, q)] = {"a": (-1) ** p * one, "b": (-1) ** q * one, "t": -one}
    b["V"] = {"a": da, "b": db, "t": -c}
    b["S"] = {"a": da, "b": db, "t": c}
    for p, q in kept:
        b["V*chi%d%d" % (p, q)] = {"a": (-1) ** p * da, "b": (-1) ** q * db, "t": -c}
        b["S*chi%d%d" % (p, q)] = {"a": (-1) ** p * da, "b": (-1) ** q * db, "t": c}
    return n, {name: h01(rep, rels) for name, rep in b.items()}


def shape(res):
    """the numbers without the names of the parities, which a rotation may exchange"""
    out = {}
    for name, v in res.items():
        key = re.sub(r"[01][01]", "", name)
        out.setdefault(key, []).append(v)
    return {k: sorted(v) for k, v in out.items()}


def read_table(name):
    rows = [ln.split("\t") for ln in (HERE / name).read_text(encoding="utf-8").splitlines()]
    return {r[0]: dict(zip(rows[0][1:], r[1:])) for r in rows[1:]}


def read_gap():
    path = HERE / "gap_second_program_out.txt"
    if not path.exists():
        return None
    out = {}
    for ln in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"closed run (\w+)\s+n = (\d+)\s+ab = \[(.*?)\]\s+h0/h1:(.*)", ln)
        if m:
            out[m.group(1)] = (int(m.group(2)), sorted(int(x) for x in m.group(3).split(",")),
                               {k: tuple(int(x) for x in v.split("/")) for k, v in re.findall(r"(\S+) = (\d+/\d+)", m.group(4))})
    return out


def prime_powers(factors):
    out = []
    for f in factors:
        p = 2
        while f > 1:
            q = 1
            while f % p == 0:
                f //= p
                q *= p
            if q > 1:
                out.append(q)
            p += 1
    return sorted(out)


def main():
    h1t, h0t = read_table("h1_table.tsv"), read_table("h0_table.tsv")
    gap = read_gap()
    bad = n_entries = n_rot = rot_same = gap_entries = gap_same = 0
    cl = classes(6)
    hand = 0
    for rots in cl:
        mine = [r for r in rots if r in h1t]
        first = study(rots[0])
        if first is None:
            if mine:
                bad += 1
                print("run %s is a half turn here and is in the table" % rots[0])
            continue
        hand += 1
        if len(mine) != 1:
            bad += 1
            print("the class of %s has %d rows in the table" % (rots[0], len(mine)))
            continue
        run = mine[0]
        n, res = study(run)
        row1, row0 = h1t[run], h0t[run]
        same = int(row1["n"]) == n
        for name in row1:
            if name in ("turn", "n", "ab"):
                continue
            n_entries += 1
            want = None if row1[name] == "-" else (int(row0[name]), int(row1[name]))
            if res.get(name) != want:
                same = False
        bad += not same
        note = ""
        if gap is not None:
            g = gap.get(run)
            ok = g is not None and g[0] == n and g[1] == prime_powers(int(x) for x in row1["ab"].split(",")) and g[2] == {k: v for k, v in res.items()}
            gap_entries += len(res)
            gap_same += len(res) if ok else 0
            bad += not ok
            note = "; the GAP program: %s" % ("the same" if ok else "NOT the same")
        for r in rots:
            n_rot += 1
            other = study(r)
            ok = other is not None and other[0] == n and shape(other[1]) == shape(res)
            rot_same += ok
            bad += not ok
        print("run %-7s n = %d  h0/h1: %s  -- the table: %s%s" % (run, n, "  ".join("%s = %d/%d" % (k, v[0], v[1]) for k, v in res.items()), "the same" if same else "NOT the same", note))
    print()
    print("classes of odd runs of at most 6 adds, made from compositions: %d; with a hand: %d; rows of the table: %d" % (len(cl), hand, len(h1t)))
    print("entries of h1_table.tsv and h0_table.tsv set against the affine computation: %d (the cells '-' among them)" % n_entries)
    print("rotations of the runs with a hand: %d; with the same axis and the same numbers: %d" % (n_rot, rot_same))
    if gap is None:
        print("the GAP program's kept output is not here; not compared")
    else:
        print("bundles set against the GAP program (h0, h1, the axis and the group made abelian): %d; the same: %d" % (gap_entries, gap_same))
    bad += hand != len(h1t)
    print("disagreements in all: %d" % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
