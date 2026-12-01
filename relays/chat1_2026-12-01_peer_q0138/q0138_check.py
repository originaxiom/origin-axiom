"""Peer check of Q0138 (stated commit 087131d2f; the record's commit is in the note), by fam1-v1-unset-03, the web seat:
the group-level part of the frozen-census card only (the D_5, BD_5 and C_4 counts over the 1,199 manifolds, the even
torsion of the obstructed ones, m003, and the six H_1 = Z manifolds' 2T classes). The Thurston F_25 gluing counts and
the Fricke SL(2, F_25) lock census are not checked.

INPUT. This seat's own SnapPy 3.3.2 census import (relays/chat1_2026-12-01_census_import/census_snappy.json, hash
pinned), not main's frozen file, which this seat does not open; the card's presentations are main's, frozen from the
same SnapPy version. The relators, meridian and longitude are SnapPy's strings (upper case the inverse).

DEFINITIONS, the card's (lines 37 to 45, unmasked). D_5 (order 10), BD_5 = <r, j | r^5, j^2 = -1, j r j^-1 = r^-1>
(order 20), 2T = SL(2, F_3), |Aut(2T)| = 24. A BD_5 surjection has H_per = C_4 iff <rho(m), rho(l)> has order 4.
READINGS (this seat's): "admits a D_5 surjection" and "lifts to BD_5" are read as "has a surjection onto D_5" and "has a
surjection onto BD_5" (BD_5 / <j^2> = D_5, so the second implies the first); "even H_1 torsion" as an even torsion
coefficient in SnapPy's H_1; "2 Aut(2T)-classes" as the number of surjections onto 2T divided by 24.

CONDITION (written before any run; each C holds or the verdict is False):
C0 the import's hash is pinned; it has 1,199 manifolds, 1,041 with two generators and one relator and 158 with three
   generators and two relators.
C1 exactly 431 manifolds have a surjection onto D_5.
C2 exactly 280 have a surjection onto BD_5, all among the 431; each of the other 151 has an even torsion coefficient in
   H_1.
C3 exactly 163 have a BD_5 surjection with H_per = C_4: 145 with two generators and 18 with three.
C4 m003 has no surjection onto D_5 or BD_5; m004, m266, s136, s447, s560 and s850 have H_1 = Z and exactly 48
   surjections onto 2T (2 classes).
Reported, not judged: the H_1 strings of the 151.

PLANTS (one wrong input per condition; --plant C# runs that one alone and exits 1 if caught; --control runs all and
exits 1 if every plant is caught): C1 D_5's relation s r s = r^-1 replaced by s r s = r (the cyclic group of order 10).
C2 BD_5's j^2 = -1 replaced by j^2 = 1 (so BD_5 becomes D_5). C3 H_per of order 2 in place of 4. C4 |Aut(2T)| = 12.
C0 has no plant.

NOT CHECKED HERE: the Thurston F_25 gluing (326, 634, 9); the Fricke parabolic search, the 128 and 248 locks, the
cohomological split and its tetrahedron breakdown (57, 38, 19, (1, 0, 2, 7, 28), 10, 6 as locks); m003's 4 hits;
main's frozen file and its projection; the card's script, controls, seals; B993, Q0019, P-581, P-876, I-9.

PRIOR, before the run: this seat's PEER_Q0139 (18 three-generator members: BD_5 with C_4, 2T, H_1; s573, s754, s890),
PEER_Q0157 and Q0146 (m004, m015, s447: D_5 and BD_5 counts, 2T classes 2 for m004 and s447), PEER_Q0019 (m004's BD_5),
PEER_Q0126 (s447, s560 among 14 with 2O); the counts over all 1,199 unknown here before the run. Not blind to the mass
ratios (W-L1); nothing here uses them.

Decisive lines print booleans and integers only. Standard library only.
"""
import hashlib
import itertools
import json
import pathlib
import re
import sys

PLANTS = ("C1", "C2", "C3", "C4")
ARGS = sys.argv[1:]
PLANT = ARGS[1] if len(ARGS) == 2 and ARGS[0] == "--plant" and ARGS[1] in PLANTS else None
CONTROL = ARGS == ["--control"]
if ARGS and not PLANT and not CONTROL:
    sys.exit("usage: q0138_check.py [--plant C#] [--control]")

HERE = pathlib.Path(__file__).resolve().parent
CEN = HERE.parent / "chat1_2026-12-01_census_import" / "census_snappy.json"
CEN_SHA = "57379c1eabedb3f1280d2ee7ba5daec4e642c706547a54644f8063a6b9c89617"


def dihedral(plant=None):
    els = [(k, e) for k in range(5) for e in range(2)]

    def mul(x, y):
        if plant == "C1":
            return ((x[0] + y[0]) % 5, (x[1] + y[1]) % 2)
        return ((x[0] + (y[0] if x[1] == 0 else -y[0])) % 5, (x[1] + y[1]) % 2)
    return els, mul, (0, 0)


def bd5(plant=None):
    if plant == "C2":
        return dihedral()
    els = [(k, e) for k in range(5) for e in range(4)]

    def mul(x, y):
        return ((x[0] + (y[0] if x[1] % 2 == 0 else -y[0])) % 5, (x[1] + y[1]) % 4)
    return els, mul, (0, 0)


def sl23():
    els = [X for X in itertools.product(range(3), repeat=4) if (X[0] * X[3] - X[1] * X[2]) % 3 == 1]

    def mul(X, Y):
        return ((X[0] * Y[0] + X[1] * Y[2]) % 3, (X[0] * Y[1] + X[1] * Y[3]) % 3,
                (X[2] * Y[0] + X[3] * Y[2]) % 3, (X[2] * Y[1] + X[3] * Y[3]) % 3)
    return els, mul, (1, 0, 0, 1)


def inverse_table(els, mul, e):
    return {x: next(y for y in els if mul(x, y) == e) for x in els}


def evaluate(word, assign, mul, inv, e):
    out = e
    for ch in word:
        g = assign[ch.lower()]
        out = mul(out, g if ch.islower() else inv[g])
    return out


def closure(gens, mul, e):
    seen, todo = {e}, [e]
    while todo:
        x = todo.pop()
        for g in gens:
            y = mul(x, g)
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return seen


def surjections(m, group):
    """all surjective assignments of the generators (as dicts), the relators holding"""
    els, mul, e = group
    inv = inverse_table(els, mul, e)
    gens = m["generators"]
    out = []
    for imgs in itertools.product(els, repeat=len(gens)):
        a = dict(zip(gens, imgs))
        if all(evaluate(r, a, mul, inv, e) == e for r in m["relators"]):
            if len(closure(list(imgs), mul, e)) == len(els):
                out.append(a)
    return out, mul, inv, e


def load():
    raw = CEN.read_bytes()
    pinned = hashlib.sha256(raw).hexdigest() == CEN_SHA
    return pinned, json.loads(raw)["manifolds"]


CACHE = {}


def scan(plant=None):
    key = ("scan", plant)
    if key in CACHE:
        return CACHE[key]
    _, M = load()
    D = dihedral(plant if plant == "C1" else None)
    B = bd5(plant if plant == "C2" else None)
    order = 2 if plant == "C3" else 4
    rows = {}
    for m in M:
        sd, _, _, _ = surjections(m, D)
        sb, mul, inv, e = surjections(m, B)
        c4 = any(len(closure([evaluate(m["meridian"], a, mul, inv, e), evaluate(m["longitude"], a, mul, inv, e)],
                             mul, e)) == order for a in sb)
        rows[m["name"]] = (bool(sd), bool(sb), c4, len(m["generators"]), m["homology"])
    CACHE[key] = rows
    return rows


def even_torsion(h):
    return any(int(t) % 2 == 0 for t in re.findall(r"Z/(\d+)", h))


def c0(plant=None):
    pinned, M = load()
    two = sum(1 for m in M if len(m["generators"]) == 2 and len(m["relators"]) == 1)
    three = sum(1 for m in M if len(m["generators"]) == 3 and len(m["relators"]) == 2)
    return pinned and len(M) == 1199 and two == 1041 and three == 158, dict(pinned=pinned, n=len(M), two=two,
                                                                             three=three)


def c1(plant=None):
    rows = scan(plant)
    d5 = sum(1 for r in rows.values() if r[0])
    return d5 == 431, dict(d5=d5)


def c2(plant=None):
    rows = scan(plant)
    b = [n for n, r in rows.items() if r[1]]
    inside = all(rows[n][0] for n in b)
    obst = [n for n, r in rows.items() if r[0] and not r[1]]
    even = all(even_torsion(rows[n][4]) for n in obst)
    return len(b) == 280 and inside and len(obst) == 151 and even, dict(bd5=len(b), inside=inside, obst=len(obst),
                                                                        even=even,
                                                                        hom=sorted({rows[n][4] for n in obst}))


def c3(plant=None):
    rows = scan(plant)
    two = sum(1 for r in rows.values() if r[2] and r[3] == 2)
    three = sum(1 for r in rows.values() if r[2] and r[3] == 3)
    return two == 145 and three == 18, dict(two=two, three=three)


def c4(plant=None):
    _, M = load()
    byname = {m["name"]: m for m in M}
    rows = scan()
    m003 = not rows["m003"][0] and not rows["m003"][1]
    aut = 12 if plant == "C4" else 24
    T = sl23()
    six = {}
    for n in ("m004", "m266", "s136", "s447", "s560", "s850"):
        s, _, _, _ = surjections(byname[n], T)
        six[n] = (byname[n]["homology"], len(s), len(s) // aut if len(s) % aut == 0 else None)
    ok = m003 and all(h == "Z" and k == 48 and c == 2 for h, k, c in six.values())
    return ok, dict(m003=m003, six=six)


CHECKS = {"C0": c0, "C1": c1, "C2": c2, "C3": c3, "C4": c4}


def main():
    if PLANT:
        held = CHECKS[PLANT](PLANT)[0]
        print("DECISIVE: plant %s alone, its check holds: %s" % (PLANT, held))
        sys.exit(1 if not held else 0)
    if CONTROL:
        caught = {k: not CHECKS[k](k)[0] for k in PLANTS}
        print("CONTROL: plants %s; each planted check fails: %s (%s)" % (list(PLANTS), all(caught.values()), caught))
        sys.exit(1 if all(caught.values()) else 0)
    res = {k: CHECKS[k]() for k in ("C0",) + PLANTS}
    v = {k: r[0] for k, r in res.items()}
    r = {k: res[k][1] for k in res}
    print("DECISIVE: C0 pinned %s; %d manifolds, %d two-generator, %d three-generator: %s"
          % (r["C0"]["pinned"], r["C0"]["n"], r["C0"]["two"], r["C0"]["three"], v["C0"]))
    print("DECISIVE: C1 onto D_5: %d: %s" % (r["C1"]["d5"], v["C1"]))
    print("DECISIVE: C2 onto BD_5: %d, all among them %s; the others %d, each with even torsion %s: %s"
          % (r["C2"]["bd5"], r["C2"]["inside"], r["C2"]["obst"], r["C2"]["even"], v["C2"]))
    print("DECISIVE: C3 H_per = C_4: %d two-generator, %d three-generator: %s" % (r["C3"]["two"], r["C3"]["three"],
                                                                                    v["C3"]))
    print("DECISIVE: C4 m003 none %s; the six (H_1, onto 2T, classes) %s: %s" % (r["C4"]["m003"], r["C4"]["six"],
                                                                                v["C4"]))
    print("  H_1 of the 151: %s" % r["C2"]["hom"])
    print("VERDICT: C0 to C4 hold: %s" % all(v.values()))


if __name__ == "__main__":
    main()
