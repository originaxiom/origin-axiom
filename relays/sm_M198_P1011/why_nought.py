"""P-1011. (1) The kept phases where N(c) is just nought, against the folds along closed flat sheets that are not felt at the rim. (2) The phases with one single bending (main's way), against the
folds along one-sided sheets.   python3 why_nought.py noughts reach runs...   |   python3 why_nought.py single reach run   |   python3 why_nought.py --control"""
import sys
import numpy as np
import sheets as S
import sixty_digits as D, one_number as Q
def noughts(r):
    R = D.Room(r, [complex(*v) for v in S.SHAPES[r][0]]); P = Q.places(R); u = [D.mp.expjpi(D.mp.mpf(2 * k) / R.t) for k in range(R.t)]; return {c for c in R.phases() if abs(sum(u[(a * c[0] + b * c[1]) % R.t] * v for a, b, v in P)) < 1e-20}
def deaf(q, t): return [(x, y) for x in range(t) for y in range(t) if all((x * e[0] + y * e[1]) % t == 0 for e in q["holds"])]
if sys.argv[1] == "--control":
    R = S.Room((1, 1, 1, 2, 2), 5.6); q = next(s for s in R.sheets() if s["sides"]); f = R.folder(q); D1 = set(deaf(q, R.t)); wrong = [c for c in R.kept() if c not in D1][:6]; w = min(R.look(f(*c), *c)[2] for c in wrong); right = max(R.look(f(*c), *c)[2] for c in sorted(D1)[:6])
    n = q["n"]; m = np.concatenate([[0.], np.cross(n[1:], R.line[1:])]); tilt = np.cos(.3) * n + np.sin(.3) * np.concatenate([[0.], np.cross(R.line[1:], n[1:])]); o = R.look(R.folder(dict(q, n=tilt))(0, 0), 0, 0)[2]
    print("control: the fold along a closed sheet fits the room to %.0e; with a phase that is not deaf on the sheet it misses by %.0e at least, along a plane that does not close by %.0e: %s" % (right, w, o, "both fail, as they must" if min(w, o) > 1e6 * right else "NOT GOOD")); sys.exit(1 if min(w, o) > 1e6 * right else 0)
what, reach = sys.argv[1], float(sys.argv[2]); good = True
for name in sys.argv[3:]:
    r = tuple(int(c) for c in name.split(",")); R = S.Room(r, reach); kept = set(R.kept()); t = R.t; sheets = R.sheets(); assert abs(len(R.G) / R.expected - 1) < .03
    if what == "noughts":
        Z, unfelt, felt, fits, hid = noughts(r), set(), 1., 0., 0.; text = []
        for q in sheets:
            f = R.folder(q); L = {c: R.look(f(*c), *c) for c in deaf(q, t) if c in kept}; bad = {c for c, (tr, rim, fit) in L.items() if tr > 1e-3 and rim < 1e-3}; unfelt |= bad; felt = min([felt] + [rim for c, (tr, rim, fit) in L.items() if c not in bad and tr > 1e-3]); hid = max([hid] + [L[c][1] for c in bad]); fits = max([fits] + [fit for _, _, fit in L.values()]); text.append("%.2f%s deaf for %d" % (q["area"], " one-sided" if q["sides"] else "", len(L)))
        ok = unfelt == Z; good &= ok; print("%-10s t=%d closed sheets through the rim's line (size in parts of 2 pi, kept phases): %s\n      folds that the rim does not feel at %s\n      N just nought at                    %s   %s   (most felt there %.0e, least elsewhere %.3f; the folds fit the room to %.0e)" % (name, t, "; ".join(text), sorted(unfelt), sorted(Z), "THE SAME" if ok else "NOT THE SAME", hid, felt, fits), flush=True)
    else:
        one = D.Room(r, [complex(*v) for v in S.SHAPES[r][0]]); turned = {(x, y) for x in range(t) for y in range(t) if R.moved(x, y) == ((-x) % t, (-y) % t)}; count = {}
        for x in range(t):
            for y in range(t):
                if (2 * x > t) or (2 * x in (0, t) and 2 * y > t): continue                              # a phase and its opposite have the same count
                q4 = one.count(x, y); b = q4[0] - int(q4[2] > 1e-13)                     # true noughts are below 1e-15 here; on 1,1,1,2,6 the count took 3e-10 for one at four phases
                count[x, y] = count[(-x) % t, (-y) % t] = b
        single = {c for c, b in count.items() if b == 1}; more = {c for c, b in count.items() if b > 1}; folds, thin = set(), 9.
        for q in sheets:
            if not q["sides"]: continue
            f = R.folder(q)
            for c in deaf(q, t):
                if c not in kept | turned: tr = R.look(f(*c), *c)[0]; thin = min(thin, tr); folds.add(c)
        ok = single == folds and more == kept | turned and thin > 1e-3; good &= ok; print("%-10s t=%d all %d phases of the room: two bendings at %d, which are those kept or turned over: %s; one at %d | one-sided closed sheets %d; deaf there and neither kept nor turned over: %d   %s (least true part of these folds %.3f)" % (name, t, t * t, len(more), more == kept | turned, len(single), sum(q["sides"] > 0 for q in sheets), len(folds), "THE SAME" if ok else "NOT THE SAME", thin), flush=True)
print("GOOD" if good else "NOT GOOD"); sys.exit(0 if good else 1)
