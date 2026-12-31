"""P-1005, B2150: how many neutral things stay without weight, (A) if two tens pair and nothing else does, (B) if the d- and e-kinds get their weight from pairs of a ten and a five-bar as well.
The force keeps one number for the tens and one for the five-bars of each kind of family (kinds: three signs, one each; a direction on a curved room, one and two; one kind that holds all three).
A pair is a vector of these numbers, and of the charge that goes with the weak force. Every number that a pattern breaks leaves a thing without weight; the weak force takes one up. The strong force
spoils one sum of the numbers (three for a ten, one for a five-bar): if some coloured half is left without weight that costs nothing, and if none is it gives one thing a weight.
All patterns that give a weight to every family are gone through. No measured number. `python3 left_without_weight.py`; with `plant` the weak force is forgotten, and it fails."""
import itertools, sys
import sympy as sp


def left(n, pairs, weak=1):
    M = sp.Matrix([list(t) + list(f) + [y] for t, f, y in pairs]); fault = sp.Matrix([[3 * a for a in n] + list(n) + [0]])
    spoilt = 0 if any((fault * v)[0] != 0 for v in M.nullspace()) else 1
    return M.rank() - weak - spoilt, spoilt


def tens(K, a, b): t = [0] * K; t[a] += 1; t[b] += 1; return t, [0] * K, 1
def mixed(K, a, b): t = [0] * K; f = [0] * K; t[a] = 1; f[b] = 1; return t, f, -1


def patterns(n):
    """sets of pairs of kinds in which every single family finds a partner"""
    K = len(n); fam = [k for k in range(K) for _ in range(n[k])]; perms = list(itertools.permutations(range(len(fam))))
    def whole(S, both): return any(all((fam[i], fam[p[i]]) in S or (both and (fam[p[i]], fam[i]) in S) for i in range(len(fam))) for p in perms)
    up = [(a, b) for a in range(K) for b in range(a, K)]; down = [(a, b) for a in range(K) for b in range(K)]; sub = lambda L: (c for r in range(1, len(L) + 1) for c in itertools.combinations(L, r))
    return [S for S in sub(up) if whole(set(S), True)], [S for S in sub(down) if whole(set(S), False)]


def main(weak=1):
    ok = True; want = {"three signs": ({(1, 0), (2, 0)}, {(3, 1), (4, 1)}), "a direction, one and two": ({(1, 0)}, {(2, 1)}), "one kind that holds all three": ({(0, 0)}, {(0, 1)})}
    for name, n in (("three signs", (1, 1, 1)), ("a direction, one and two", (1, 2)), ("one kind that holds all three", (3,))):
        K = len(n); U, D = patterns(n); A = {left(n, [tens(K, *p) for p in S], weak) for S in U}
        short = {}                                                       # patterns of the second sort that span the same count alike
        for T in D: short.setdefault(tuple(map(tuple, sp.Matrix([sum(mixed(K, *p)[:2], []) for p in T]).rref()[0].tolist())), T)
        B = {left(n, [tens(K, *p) for p in S] + [mixed(K, *p) for p in T], weak) for S in U for T in short.values()}
        print("%s: %d patterns of tens, %d with five-bars | tens alone: left %s | all by pairs: left %s, and one more that the strong force makes weigh: %s" % (name, len(U), len(D), sorted({a for a, _ in A}), sorted({b for b, _ in B}), sorted({s for _, s in B}) == [1])); ok &= (A, B) == want[name]
    return ok


if __name__ == "__main__":
    ok = main(0 if "plant" in sys.argv else 1); print("exit", 0 if ok else 1); sys.exit(0 if ok else 1)
