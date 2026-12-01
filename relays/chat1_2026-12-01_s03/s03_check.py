"""Roadmap step 1 (M100, P-887), this seat's computation: does S03 do the knot complement's work on row 1's rescued
orderings? Data-free: it opens no data file of main's, only this seat's own census outputs.

THE QUESTION (the locked roadmap § 3, "the root"; main's ledger draft, line 35). The count prices the choice of
ordering and the restriction "a knot complement in S^3" once: as its own entry, or inside S02 and S03 if they do its
work. On D1 and D2, S02's "orientable" already does (A96). Whether S03 does the rest is this computation.
  S02 (the scoreboard): "the orientation: the orientable, amphichiral member (SE2)".
  S03 (the scoreboard): "the root: the act's first homology torsion-free (SE1), which selects the class of LR (m004)
  and that of LP (m000)".

INPUT. Row 1's census as sealed and run (relays/chat1_2026-11-29_row1_census/: census.py and out/, A94, A96, the card
Q0119; from run 4 its refile, relays/chat1_2026-12-01_row1_refile/census2.py), imported here as a module with its
output suppressed, so every ordering, member, built-in restriction, ranking and tie rule is the census's own. And
s03_snappy.json (s03_extract.py, this seat's SnapPy 3.3.2 import, hash pinned below): every C5 member's H_1 and, when
orientable, SnapPy's amphicheirality.

S03 ON A MEMBER, this seat's reading of "the act's first homology torsion-free": the member's object (a 3-manifold)
has torsion-free H_1. On a C5 object: SnapPy's H_1 (the import). On a torus bundle outside C5: H_1 = Z + coker(A - I),
torsion-free iff |det(A - I)| = 1 for hyperbolic A (det(A - I) = det A - tr A + 1). On a knot complement in S^3
outside C5: H_1 = Z, torsion-free (Alexander duality). On the two literature surfaces of D4 (the genus-two minimum and
the four-punctured sphere's): unknown here; both readings are run, kept and dropped.

CONDITION AND PASS RULE (written before any run). For each of A96's eleven orderings that a restriction rescues or
whose built-ins already make m004 first and alone (D1, D2, D4, D5, M1, M2, M3, M4, M5, M6, M8): S03 does the knot
complement's work on that ordering iff, on the ordering's members under its own built-in restrictions, with "a knot
complement in S^3" applied nowhere except where the ordering's definition builds it in (D3, M4, M8: there every
member is a knot complement, so S03 keeps them all and the question is moot), and with "orientable" (S02's part) and
S03 applied, m004 is first and alone by the census's own ranking and tie rule. D3 and M7 (unrescued in A96) are run
the same way and reported. On D4 the outcome is stated for both readings of the literature surfaces; if they differ,
D4 is "undecided here, on the literature".
Also checked, each must hold or the run is void:
  K1 the import's hash is pinned, it holds every C5 member, and on every C5 object that is also one of the census's
     torus bundles, SnapPy's H_1 torsion-freeness equals the bundle matrix's |det(A - I)| = 1.
  K2 S03's own text, on the census's hyperbolic torus bundles (both determinants): the classes with torsion-free H_1
     are exactly those of LR (determinant 1, trace 3: m004) and LP (determinant -1, trace +-1: m000), the selection S03
     states.
Reported, not judged: S03 alone (without "orientable"); S02 read whole (orientable and amphicheiral, where SnapPy
decides it; objects it does not decide are kept and counted); m004's dense rank and the first class's members.

PRIOR, by hand, before the run: D1, D2 yes (orientable alone does, A96); D5 yes (a determinant-1 trace-3 class is LR's,
and S03 leaves trace 1 and 3 only); M1, M2 yes (m003, the twin, has H_1 = Z/5 + Z); M3 likely; M5, M6 unknown; D4
hinges on the genus-two minimum: if its action on homology has the dilatation's polynomial x^4 - x^3 - x^2 - x + 1
(orientable foliations), det(A_* - 1) = -1 and its mapping torus has H_1 = Z, so S03 would not exclude it; M7
unlikely.

PLANTS (--control: each plant alone; exits 1 if every one is caught): P1 m003's H_1 read as torsion-free (K1 must
fail, since m003 is a census torus bundle, -LR, with |det(A - I)| = 5). P2 S03 on bundles read as |det(A - I)| <= 5
(K2 must fail).

WHAT THIS SEAT KNEW BEFORE: A94, A96 and the census card (its own); main's ledger draft and the locked roadmap through
the mask; the scoreboard's S02 and S03 (main's .json, read directly); PEER_Q0047 and Q0132 (H_1 of census manifolds).
Not blind to the mass ratios (W-L1); nothing here uses them. The joint or row it bears on: the root (S02, S03), row 1.

RUNS. Run 1 (s03_run1_*.txt) printed K2 False: its LR set took |trace| at determinant 1 and so held m003 (-LR, trace
-3) beside m004. The selection it tested was already exactly {m000, m004}. Run 2 keeps the trace's sign at
determinant 1 (one line); nothing else changed. Run 3: main's rerun refuses importlib and imports only sibling
modules, so census.py is copied beside this script as census_copy.py, changed in two places only (OUT, its data
folder, pointed at the census's own out/; its final exit made to run only as a script), and imported by name;
nothing else changed. Run 3's script was tried once before its commit, to see the import work; that try printed
run 2's decisive lines. Run 4 (the refile on main's M104, refiling Q0162): the census imported is the refiled one,
census2.py (run 5's census.py reading main's frozen inputs through SHA-256 pins, with the dates rescanned over full
history), copied beside this script as census2_copy.py with two changes only (the dates file's folder; its final
exit only as a script) and imported by name in place of census_copy.py; nothing else changed. The census's
orderings, members and ranks are run 5's and this script reads none of its dates, so run 4's decisive lines are
expected to equal run 3's.
"""
import contextlib
import hashlib
import io
import json
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
SNAP = HERE / "s03_snappy.json"
SNAP_SHA = "6c00324ae76f65499fd9479049699b5dc99c1ea29545a198e0f47735df0f420c"
CONTROL = "--control" in sys.argv
ARGV = list(sys.argv)


def load_census():
    """the refiled census, census2.py, copied beside this script as census2_copy.py with two changes (its dates
    file's folder; its final exit only as a script), since main's rerun imports only sibling modules and refuses
    importlib (run 3; the refiled census from run 4)"""
    sys.argv = ["census.py"]
    with contextlib.redirect_stdout(io.StringIO()):
        import census2_copy as mod
    sys.argv = ARGV
    return mod


C = load_census()


def say(text):
    print("DECISIVE: " + text, flush=True)


def tf_matrix(A):
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    tr = A[0][0] + A[1][1]
    return abs(det - tr + 1)


def build(plants=()):
    raw = SNAP.read_bytes()
    snap = {r["name"]: r for r in json.loads(raw)["members"]}
    h_ok = hashlib.sha256(raw).hexdigest() == SNAP_SHA and all(m["name"] in snap for m in C.c5["members"])
    tf_c5 = {}
    amph = {}
    for m in C.c5["members"]:
        r = snap[m["name"]]
        free = not r["torsion"]
        if "P1" in plants and m["name"] == "m003":
            free = True
        tf_c5.setdefault(m["signature"], free)
        amph.setdefault(m["signature"], r["amphicheiral"])
    bound = 5 if "P2" in plants else 1
    tf_b = {}
    tr_det = {}
    for b in C.bundles:
        if b["signature"] and b["hyperbolic"]:
            A = C.bundle_matrix(b["name"])
            tf_b.setdefault(b["signature"], tf_matrix(A) <= bound)
            det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
            tr = A[0][0] + A[1][1]
            tr_det.setdefault(b["signature"], set()).add((tr if det == 1 else abs(tr), det))  # run 2: signed at det 1
    # K1: SnapPy against the matrices where both exist
    agree = [sig for sig in tf_b if sig in tf_c5]
    k1 = h_ok and bool(agree) and all(tf_b[sig] == tf_c5[sig] for sig in agree)
    # K2: S03's selection on the bundles: the torsion-free classes are LR's and LP's
    sel = sorted({sig for sig, ok in tf_b.items() if ok})
    lr = {sig for sig, td in tr_det.items() if (3, 1) in td}          # LR: determinant 1, trace 3
    lp = {sig for sig, td in tr_det.items() if (1, -1) in td}         # LP: determinant -1, trace +-1
    lr_ok = lr == {C.M004} and lp == {C.by_name["m000"]["signature"]}
    return dict(tf_c5=tf_c5, tf_b=tf_b, amph=amph, k1=k1, agree=len(agree), sel=sel, lr=lr, lp=lp, h_ok=h_ok,
                lr_ok=lr_ok)


def s03(m, D, lit):
    obj = m.get("obj")
    if obj is None:
        return False
    if str(obj).startswith("lit:"):
        return lit
    if obj in D["tf_c5"]:
        return D["tf_c5"][obj]
    if obj in D["tf_b"]:
        return D["tf_b"][obj]
    if obj in C.KC:
        return True
    if "trace" in m and "det" in m:
        return abs(m["det"] - m["trace"] + 1) == 1
    if "trace" in m:  # D5's members are determinant 1
        return abs(2 - m["trace"]) == 1
    return None


def amphi(m, D):
    obj = m.get("obj")
    a = D["amph"].get(obj)
    return a if isinstance(a, bool) else None


ORDERS = ["D1", "D2", "D3", "D4", "D5", "M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8"]
RESCUED = ["D1", "D2", "D4", "D5", "M1", "M2", "M3", "M4", "M5", "M6", "M8"]


def outcome(o, D, lit, extra=("orientable", "s03")):
    mem, key, eq, tol = C.ORD[o]
    built = C.BUILT.get(o, [])
    dom = [m for m in mem if all(C.pred(r, m, o) for r in built)]
    unknown = 0
    if "orientable" in extra:
        dom = [m for m in dom if C.pred("orientable", m, o)]
    if "s03" in extra:
        keep = []
        for m in dom:
            v = s03(m, D, lit)
            if v is None:
                unknown += 1
                v = True
            if v:
                keep.append(m)
        dom = keep
    if "amph" in extra:
        keep = []
        for m in dom:
            a = amphi(m, D)
            if a is None:
                unknown += 1
                a = True
            if a:
                keep.append(m)
        dom = keep
    r = C.report(dom, key, eq, lambda m: m.get("obj") == C.M004, tol)
    return r, unknown


def main():
    if CONTROL:
        caught = []
        D1 = build(("P1",))
        caught.append(not D1["k1"])
        D2 = build(("P2",))
        caught.append(not (D2["sel"] and set(D2["sel"]) == D2["lr"] | D2["lp"] and D2["lr_ok"]))
        print("CONTROL: P1 caught by K1 %s; P2 caught by K2 %s" % tuple(caught))
        sys.exit(1 if all(caught) else 0)
    D = build()
    say("K1 the import's hash pinned and complete %s; SnapPy's H_1 against |det(A - I)| = 1 on the %d C5 torus "
        "bundles: %s" % (D["h_ok"], D["agree"], D["k1"]))
    k2 = bool(D["sel"]) and set(D["sel"]) == D["lr"] | D["lp"] and D["lr_ok"]
    say("K2 the census's hyperbolic torus-bundle classes with torsion-free H_1: %s; exactly LR's (m004) and LP's "
        "(m000): %s" % (sorted(C.NAMES.get(s, s) for s in D["sel"]), k2))
    res = {}
    for o in ORDERS:
        rk, uk = outcome(o, D, True)
        rd, ud = outcome(o, D, False)
        alone_k, alone_d = bool(rk.get("first_alone")), bool(rd.get("first_alone"))
        if o in ("D3", "M4", "M8"):
            verdict = "moot (the knot complement is built into the ordering)" + \
                      ("; m004 first and alone" if alone_k else "; m004 not first and alone")
        elif alone_k and alone_d:
            verdict = "yes"
        elif not alone_k and not alone_d:
            verdict = "no"
        else:
            verdict = "undecided here, on the literature (kept: %s, dropped: %s)" % (alone_k, alone_d)
        res[o] = verdict
        say("%s: orientable and S03: %s; m004's dense rank %s of %s; first %s" %
            (o, verdict, rd.get("dense"), rd.get("size"), (rd.get("first_objects") or rd.get("first") or [])[:5]))
    yes = [o for o in RESCUED if res[o] == "yes"]
    no = [o for o in RESCUED if res[o] == "no"]
    und = [o for o in RESCUED if res[o].startswith("undecided")]
    say("S03 does the knot complement's work on %s; not on %s; undecided on %s; moot on M4, M8 (and D3)"
        % (yes, no, und))
    for o in ORDERS:
        r1, _ = outcome(o, D, False, extra=("s03",))
        r2, u2 = outcome(o, D, False, extra=("orientable", "s03", "amph"))
        print("  %s: S03 alone, m004 first and alone %s (first %s); S02 whole with S03, first and alone %s "
              "(%d members undecided by SnapPy kept)" % (o, bool(r1.get("first_alone")),
                                                         (r1.get("first_objects") or r1.get("first") or [])[:3],
                                                         bool(r2.get("first_alone")), u2))
    ok = D["k1"] and k2
    print("VERDICT: the checks K1, K2 hold: %s" % ok)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
