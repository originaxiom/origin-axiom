"""How many phases has the shortest way? By whole numbers alone: the short ways of a history lie where it writes the same add many times over (in l and r, the run done twice); the ring that such a row leaves alone, carried back to the beginning,
is a class of the two records modulo what the run does (H - 1), and its order there is the number of phases that it can carry.   Then: that number, shared among five."""
import itertools, math, sys
import numpy as np
Lm, Fm = np.array([[1, 1], [0, 1]], dtype=object), np.array([[1, 1], [1, 0]], dtype=object); I = np.eye(2, dtype=object)
def act(run):
    M = I
    for c in run: M = M @ (Lm if c == "L" else Fm)
    return M
def order(c, G):
    """order of the class c in Z^2 / (G - 1) Z^2"""
    A = G - I; d = int(A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0]); adj = np.array([[A[1, 1], -A[0, 1]], [-A[1, 0], A[0, 0]]], dtype=object); v = adj @ c; g = math.gcd(math.gcd(int(v[0]), int(v[1])), d); return abs(d) // g
def rows(run):
    """the rows of equal adds in l and r of the run done twice: (length, the ring that the row leaves alone, as a class at the beginning); F is an add and an exchange"""
    n = len(run); out = []; seq = []; P = I; flip = False
    for c in run * 4:                                               # P: what has been done so far; the add at this place leaves alone the ring P e with e the record that it copies onto nothing
        seq.append(("r" if flip else "l", P)); P = P @ (Lm if c == "L" else Fm); flip ^= c == "F"
    k = 0
    while k < 4 * n:
        j = k
        while j + 1 < 4 * n and seq[j + 1][0] == seq[k][0]: j += 1
        if n <= k < 3 * n and k > 0: out.append((j - k + 1, seq[k][1]))
        k = j + 1
    return out
def phases(run):
    H = act(run); res = {}
    for length, P in rows(run):
        c = P @ np.array([1, 0], dtype=object)                     # l and F both send the first record to itself plus nothing: the ring a is left alone by an add at its place
        res.setdefault(length, set()).add(order(c, H))
    return H, res
part = {0: "whole", 1: "4+1", 4: "4+1", 2: "3+2", 3: "3+2"}
if __name__ == "__main__":
    print("the eight on file: how many phases the shortest way has, by the lists")
    for run, k in (("FLFLFLLL", 24), ("LLFFLFFF", 30), ("LLFLLFLF", 26), ("FFFFFL", 16), ("LFLFFFF", 6), ("LLFLFFFF", 8), ("LFLFLF", 14), ("LFLFLFFF", 9)):
        H, r = phases(run); print("  %-9s trace %2d by the lists %2d | rows (length: phases) %s" % (run, int(np.trace(H)), k, {a: sorted(b) for a, b in sorted(r.items(), reverse=True)}))
    seen = {"FFFFLLLFL": "whole", "FLFLLFLLLL": "whole", "FFLFFLLFL": "4+1", "FFFFFLLL": "4+1", "FFFFFLLLL": "4+1", "FFLFFLFL": "3+2", "FLFLFLLLLL": "4+1", "FFFLLFFLL": "4+1", "FFFFLFLL": "4+1", "FLFLLLFLL": "3+2", "FFFLLLFFL": "3+2",
            "FFFLFFLLL": "3+2", "FLFLLLFLLL": "3+2", "FFFFLLFLL": "3+1+1"}                      # sm3's first fourteen, FIVE_AND_THE_TRACE.md
    print("sm3's first fourteen, by the trace and by the phases that the longest row has of its own"); n1 = n2 = 0
    for run, s in seen.items():
        H, r = phases(run); t = int(np.trace(H)); ks = sorted(r[max(r)]); own = [part[k % 5] for k in ks]; n1 += part[t % 5] == s; n2 += own == [s]
        print("  %-11s trace %2d: %-5s | longest row %d, phases %s: %s | found %s" % (run, t, part[t % 5], max(r), ks, own, s))
    print("  right: by the trace %d of 14, by the way's own phases %d of 14" % (n1, n2))
