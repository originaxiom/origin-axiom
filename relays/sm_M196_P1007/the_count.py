"""M196 (P-1007): do partners carry the same matter?  With a true direction, over every phase that a run keeps.   python3 the_count.py     --control: one phase too many"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sm_M191_B2144"))
import numpy as np
import partners_again as P, sixty_digits as D, two_pieces as T, the_whole_family as W
from shapes_found import SHAPE
name = lambda r: ",".join(map(str, r)); size = lambda r: P.table(r)[0] + P.table(r)[3]; BAD = "--control" in sys.argv
def loops(r):
    """a phase alone as the label: how many light things for each phase that is kept (said by the space's loops, and by no shape)"""
    R = object.__new__(D.Room); R.r, R.run, R.t = r, D.letters(r), size(r); one = (D.eye(1), D.eye(1)); out = {}
    for x, y in R.phases(): s, ts, a, b = R.count(x, y, one, D.eye(1)); n = s + int((x, y) == (0, 0)); out[n] = out.get(n, 0) + 1
    return out
ok, lists, F = True, {}, P.fourteen(); mate = {r: P.partners(r) for r in F}; ok &= len(F) == 14 and all(mate[r] == P.MAIN[r] for r in F)
print("1. PARTNERS, by a way of my own: %s" % ("all fourteen as main has them" if all(mate[r] == P.MAIN[r] for r in F) else "NOT AS MAIN HAS THEM"))
print("2. EVENLY CURVED (sixty digits)")
for r in SHAPE:
    out, i = D.matter(r, SHAPE[r], [(1, 0)] if BAD and r == (1, 1, 1, 2, 2) else ()); lists[r] = out; good = out == {(3, 0): size(r)} and i["phases"] == size(r); ok &= good
    print("   %-14s %2d phases kept: %s   (relations to %.0e, the turn has %+.0f on space and time, greatest nought %.0e, least other %.0e)" % (name(r), size(r), "; ".join("%s and %s, %d times" % (*k, v) for k, v in out.items()), i["relations"], i["points"], i["nought"], i["other"]))
print("3. A LINE TIMES A SURFACE (by matrices up to m = 24, then by the proof of row 2733)")
for m in (6, 12, 18, 24, 30):
    r = (1, 1, m - 1)
    if m <= 24: g, n, o = W.tried(m); ok &= g; lists[r] = {(3, 0): len(o[1]), (4, 1): len(o[3])}
    else: lists[r] = {(3, 0): 6, (4, 1): 2 * m - 6}
    ok &= lists[r] == {(3, 0): 6, (4, 1): 2 * m - 6}
print("4. TWO PIECES, for one shape: the two far apart (the test at p = 2: %s)" % ("good" if all(T.light(2, m, k, j) == ((3, 0) if k in (0, 1, m - 1) else (4, 1)) for m in range(3, 25) for k in range(m) for j in (0, 1)) else "FAILS"))
back = {}
for r in F:
    if r not in lists: a, b = r[1], r[2]; assert r[0] == 1 and T.phases_as_said(a, b) and T.phases_as_said(b, a); lists[r] = T.the_list(a + 1, b + 1); back[r] = T.the_list(b + 1, a + 1)
say = lambda L: "3|0 %d times, 4|1 %d times" % (L.get((3, 0), 0), L.get((4, 1), 0))
kind = lambda r: "evenly curved" if r in SHAPE else "a line times a surface" if r[:2] == (1, 1) else "two pieces, far apart"
print("5. THE LIST"); known = {r for r in F if r not in back}
for r in F: print("   %2d  %-14s %-23s %s%s" % (size(r), name(r), kind(r), say(lists[r]), "   (read backwards: %s)" % say(back[r]) if r in back and back[r] != lists[r] else ""))
print("6. PARTNER BESIDE PARTNER"); pairs = sorted({tuple(sorted((r, q))) for r in F for q in mate[r] if q != r}, key=lambda p: (size(p[0]), p)); differ = [p for p in pairs if lists[p[0]] != lists[p[1]] and back.get(p[0], lists[p[0]]) != lists[p[1]] and lists[p[0]] != back.get(p[1], lists[p[1]])]
print("   unlike partners: %d pairs; their lists differ for %d of them" % (len(pairs), len(differ))); ok &= len(pairs) == len(differ) == 8
chain = [(r, sorted(set(mate[r]) - {r})) for r in back]; chain = [(r, m) for r, m in chain if len(m) == 2 and all(q in known for q in m) and lists[m[0]] != lists[m[1]]]; ok &= [size(r) for r, _ in chain] == [24, 48, 60]
for r, m in chain: print("   without any count on two pieces: %s is the partner of %s and of %s, and these differ" % (name(r), name(m[0]), name(m[1])))
L = {r: loops(r) for r in F}; same = all(L[r] == {1: size(r)} for r in F); ok &= same; print("7. WITH A PHASE ALONE AS THE LABEL: %s" % ("one light thing for each of the %d phases of the fourteen, so all alike" % sum(map(size, F)) if same else str(L)))
print("THE ANSWER IS NO. All checks good." if ok else "SOMETHING IS NOT AS IT SHOULD BE"); sys.exit(0 if ok else 1)
