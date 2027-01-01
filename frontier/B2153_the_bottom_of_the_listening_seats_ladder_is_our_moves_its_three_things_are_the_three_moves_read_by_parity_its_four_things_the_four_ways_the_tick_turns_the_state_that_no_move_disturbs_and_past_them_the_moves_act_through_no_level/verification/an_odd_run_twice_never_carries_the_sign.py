"""B2153, section 8.  December's hand sits on a closed run with an odd number of exchanges, taken twice (B2053: the oriented double cover).  October's hand
sits on a history with the opposite applied (B1479, B1481).  Said here: the first kind never carries the opposite.  Taken twice, a run with an odd number of
exchanges has no entry below nought, is a word in the two adds L and R with both letters, is the same whether the run or its opposite is taken twice, and
is its own mirror image: the same closed word with the two adds exchanged.
B1482 (S1, S2) has this in one line; it is made here for every run of up to ten moves, in the family of B2053: words in L and the tick F = L P, add then
exchange, with an odd number of ticks.
python3 an_odd_run_twice_never_carries_the_sign.py [plant]     the plant applies the opposite to what is taken twice, and must fail"""
import itertools, sys
PLANT = "plant" in sys.argv
mm = lambda A, B: (A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3], A[2]*B[0]+A[3]*B[2], A[2]*B[1]+A[3]*B[3])
L, R, P, E = (1, 1, 0, 1), (1, 0, 1, 1), (0, 1, 1, 0), (1, 0, 0, 1); F = mm(L, P); neg = lambda m: tuple(-x for x in m)
def letters(m):
    """the word in L and R that a matrix of determinant one without negative entries is, or None; by taking the smaller row from the larger"""
    out = []
    while m != E:
        a, b, c, d = m
        if min(m) < 0 or len(out) > 10**4: return None
        if a >= c and b >= d and (a, b) != (c, d): m = (a - c, b - d, c, d); out.append("L")
        elif c >= a and d >= b and (a, b) != (c, d): m = (a, b, c - a, d - b); out.append("R")
        else: return None
    return "".join(out)
def mirror(w):
    """is the closed word its own image with the two adds exchanged?"""
    x = w.translate(str.maketrans("LR", "RL")); return any(w[i:] + w[:i] == x for i in range(len(w)))
if __name__ == "__main__":
    ok = True; total = 0
    for n in range(1, 11):
        runs = [w for w in itertools.product("LF", repeat=n) if w.count("F") % 2 == 1]; bad = 0; least = None; seen = set()
        for w in runs:
            m = E
            for x in w: m = mm(m, L if x == "L" else F)
            assert m[0]*m[3] - m[1]*m[2] == -1
            twice = mm(m, m); twice = neg(twice) if PLANT else twice; word = letters(twice) if min(twice) >= 0 else None
            good = word is not None and "L" in word and "R" in word and twice[0] + twice[3] >= 3 and mm(neg(m), neg(m)) == mm(m, m) and mirror(word)
            bad += not good; seen.add(twice); least = twice[0] + twice[3] if least is None else min(least, twice[0] + twice[3])
        total += len(runs); ok &= bad == 0
        if n <= 3 or n == 10: print("runs of %d moves with an odd number of exchanges: %d; taken twice: %d different histories; not a word in the two adds with both letters that is its own mirror image: %d; the least trace: %d" % (n, len(runs), len(seen), bad, least))
    print("the tick taken twice is the word %s" % letters(mm(F, F)))
    print("all %d runs of up to ten moves, taken twice, are histories without the opposite, each its own mirror image; and the run and its opposite give the same one" % total if ok else "NOT SO"); sys.exit(0 if ok else 1)
