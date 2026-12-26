"""IT_DOES_NOT_STAND_STILL.md, section 1: how many closed steps carry a sign on the records of a closed odd history? From the words alone, over whole numbers. L and F are the shear and the golden step; the history is the run done twice; it is closed by saying that a and b come back. No data. python3 closed_steps.py [longest run]"""
import itertools
import sys
longest = int(sys.argv[1]) if len(sys.argv) > 1 else 13
# a letter is +-1 for a, +-2 for b; both moves keep the loop a b a^-1 b^-1, L as it is and F the other way round
MOVE = {"L": {1: (1,), 2: (2, 1)}, "F": {1: (2, 1), 2: (1,)}}
def act(m, w):
    out = []
    for x in w:
        for y in (MOVE[m][x] if x > 0 else tuple(-z for z in reversed(MOVE[m][-x]))):
            if out and out[-1] == -y: out.pop()
            else: out.append(y)
    return tuple(out)
for m, e in (("L", 1), ("F", -1)): loop = (1, 2, -1, -2); assert act(m, loop) == (loop if e > 0 else tuple(-x for x in reversed(loop)))
def matrix(run):
    a, b, c, d = 1, 0, 0, 1
    for m in run: (p, q, r, t) = (1, 1, 0, 1) if m == "L" else (1, 1, 1, 0); a, b, c, d = a * p + b * r, a * q + b * t, c * p + d * r, c * q + d * t
    return a, b, c, d
def fox_of_move(m, sg):
    """the change of a step under one move, at the signs sg = (of a, of b): values of a cocycle on the images of a and b, as numbers times its values on a and b"""
    out = []; new = []
    for g in (1, 2):
        c = [0, 0]; p = 1
        for y in MOVE[m][g]: c[abs(y) - 1] += p; p *= sg[abs(y) - 1]
        out.append(c); new.append(p)
    return out, tuple(new)
def steps(run, sg):
    """closed steps with these signs: cocycles that the history gives back, without the ones that are nothing but a change of a number"""
    P = [[1, 0], [0, 1]]; cur = sg; chain = []
    # the image of a under a run is built from the last move outwards; the cocycle of w(a) under m is that of m by the chain rule, at the signs seen through the moves before
    seen = [sg]
    for m in run + run: _, cur = fox_of_move(m, cur); seen.append(cur)
    assert seen[-1] == sg
    for m, z in zip(run + run, seen):
        J, _ = fox_of_move(m, z); P = [[sum(J[i][k] * P[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    R = [[P[i][j] - (i == j) for j in range(2)] for i in range(2)]; r = 0 if not any(map(any, R)) else (1 if R[0][0] * R[1][1] == R[0][1] * R[1][0] else 2); return 2 - r - (1 if -1 in sg else 0)
def direct(run, sg):
    """the same by writing the words out"""
    im = {1: (1,), 2: (2,)}
    for m in reversed(run + run): im = {g: act(m, im[g]) for g in im}
    R = []
    for g in (1, 2):
        c = [0, 0]; p = 1
        for y in im[g]:
            if y < 0: p *= sg[-y - 1]; c[-y - 1] -= p
            else: c[y - 1] += p; p *= sg[y - 1]
        if p != sg[g - 1]: return None
        c[g - 1] -= 1; R.append(c)
    r = 0 if not any(map(any, R)) else (1 if R[0][0] * R[1][1] == R[0][1] * R[1][0] else 2); return 2 - r - (1 if -1 in sg else 0)
runs = set()
for n in range(1, longest + 1):
    for w in itertools.product("LF", repeat=n):
        w = "".join(w)
        if w.count("F") % 2 and w == min(w[i:] + w[:i] for i in range(n)): runs.add(w)
SG = [(1, -1), (-1, 1), (-1, -1)]; kept, moved, plain = {}, {}, {}; signed = checked = 0
def after(run, sg):
    """what the run once, that is the turn, makes of the signs"""
    for m in run: _, sg = fox_of_move(m, sg)
    return sg
for w in sorted(runs, key=lambda w: (len(w), w)):
    a, b, c, d = matrix(w); t = a + d; plain[steps(w, (1, 1))] = plain.get(steps(w, (1, 1)), 0) + 1
    if t % 2: continue
    signed += 1; n_kept = 0
    for sg in SG:
        k = steps(w, sg); own = after(w, sg) == sg; n_kept += own; tally = kept if own else moved; tally[k] = tally.get(k, 0) + 1
        if len(w) <= 7: assert direct(w, sg) == k; checked += 1
    assert n_kept in (1, 3)
print("runs with an odd number of F, up to %d moves, up to turning them round: %d; closed steps without a sign, how many and for how many runs: %s" % (longest, len(runs), plain))
print("runs whose records can carry a sign (even trace): %d" % signed)
print("  signs that the turn keeps, so that letters can carry them: closed steps, how many and for how many signs:", kept)
print("  signs that the turn takes to another one:                 closed steps, how many and for how many signs:", moved)
print("  the same by writing out the words, for runs to 7 moves: %d signs" % checked)
even = {}
for n in range(1, 11):
    for w in itertools.product("LF", repeat=n):
        w = "".join(w)
        if w.count("F") % 2 == 0 and w == min(w[i:] + w[:i] for i in range(n)) and w.count("F"):
            a, b, c, d = matrix(w)
            for sg in SG:
                cur = sg
                for m in w: _, cur = fox_of_move(m, cur)
                if cur != sg: continue
                P = [[1, 0], [0, 1]]; z = sg
                for m in w: J, nz = fox_of_move(m, z); P = [[sum(J[i][k] * P[k][j] for k in range(2)) for j in range(2)] for i in range(2)]; z = nz
                R = [[P[i][j] - (i == j) for j in range(2)] for i in range(2)]; r = 0 if not any(map(any, R)) else (1 if R[0][0] * R[1][1] == R[0][1] * R[1][0] else 2); even[2 - r - 1] = even.get(1 - r, 0) + 1
print("cross-check, histories that are not turned over (an even number of F, closed after one run, to 10 moves): closed steps with a sign, how many and for how many signs:", even)
