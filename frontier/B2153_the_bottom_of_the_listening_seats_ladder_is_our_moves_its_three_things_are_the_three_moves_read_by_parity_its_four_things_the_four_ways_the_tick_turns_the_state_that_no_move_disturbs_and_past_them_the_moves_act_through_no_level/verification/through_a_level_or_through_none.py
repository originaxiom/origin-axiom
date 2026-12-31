"""B2153, part 3 (the listening seats' own finding of 7 December, their third wave, made again here by other code, with one thing added):
take all pairs of records (a, b) that together make a small group G, pairs that differ by a common turn counted once, and let the two adds
(a, b) -> (a b, b) and (a, b) -> (a, a b) move them.  Asked, exactly:
 - how many such pairs there are, and how large the group is that the moves make on them;
 - whether the moves act THROUGH A LEVEL N: whether what a run of moves does to the pairs is fixed by its 2 x 2 matrix read modulo N;
 - added by main: what inverting both records, (a, b) -> (a^-1, b^-1), does to the pairs, and whether it is the matrix minus one.
Expected from their page: the group of six (three things) through level 2, with six; the group of twelve behind the four things through level 3, with 24;
the 24 turns of a cube through no level, with 648.
ADDED 2027-01-01 after sm3's hostile reading (M144), which found that the page's "past them the moves act through no level" is false: three groups past the
twelve that DO go through a level, as sm3 has them: the quaternions (8) through level 2, the 20 moves of five things through level 4, the 21 of seven things through level 3.
python3 through_a_level_or_through_none.py [plant]   the plant asks level 2 of the four things, and must fail"""
import sys
def compose(p, q): return tuple(p[i] for i in q)                       # p after q
def inverse(p):
    r = [0] * len(p)
    for i, x in enumerate(p): r[x] = i
    return tuple(r)
def closure(gens):
    e = tuple(range(len(gens[0]))); seen = {e}; todo = [e]
    while todo:
        x = todo.pop()
        for g in gens:
            y = compose(g, x)
            if y not in seen: seen.add(y); todo.append(y)
    return seen
def classes(G):
    G = sorted(G); pairs = [(a, b) for a in G for b in G if len(closure([a, b])) == len(G)]; rep = {}
    for a, b in pairs:
        if (a, b) in rep: continue
        for g in G:
            gi = inverse(g); rep[(compose(compose(g, a), gi), compose(compose(g, b), gi))] = (a, b)
    reps = sorted(set(rep.values())); idx = {r: i for i, r in enumerate(reps)}
    perm = lambda f: tuple(idx[rep[f(a, b)]] for a, b in reps)
    return len(reps), perm(lambda a, b: (compose(a, b), b)), perm(lambda a, b: (a, compose(a, b))), perm(lambda a, b: (inverse(a), inverse(b)))
def mmul(x, y, n): return tuple(tuple(sum(x[i][k] * y[k][j] for k in range(2)) % n for j in range(2)) for i in range(2))
def through(pl, pr, n):
    """is what a run does fixed by its matrix modulo n?  Walk all runs: the same matrix must always give the same shuffle (both orders of multiplying are tried).
    Returns the table matrix -> shuffle, or None."""
    L, R = ((1, 1), (0, 1)), ((1, 0), (1, 1))
    for flip in (False, True):
        seen = {((1, 0), (0, 1)): tuple(range(len(pl)))}; todo = [((1, 0), (0, 1))]; ok = True
        while todo and ok:
            m = todo.pop(); p = seen[m]
            for M, P in ((L, pl), (R, pr)):
                m2 = mmul(m, M, n) if flip else mmul(M, m, n); p2 = compose(P, p)
                if m2 not in seen: seen[m2] = p2; todo.append(m2)
                elif seen[m2] != p2: ok = False; break
        if ok: return seen
    return None
S3 = closure([(1, 0, 2), (0, 2, 1)]); A4 = closure([(1, 2, 0, 3), (0, 2, 3, 1)]); S4 = closure([(1, 0, 2, 3), (1, 2, 3, 0)])
Q8 = closure([(1, 2, 3, 0, 5, 6, 7, 4), (4, 7, 6, 5, 2, 1, 0, 3)]); F20 = closure([(1, 2, 3, 4, 0), (0, 2, 4, 1, 3)]); F21 = closure([(1, 2, 3, 4, 5, 6, 0), (0, 2, 4, 6, 1, 3, 5)])
assert (len(Q8), len(F20), len(F21)) == (8, 20, 21)
ASK = [("the group of six (three things)", S3, 2, (2, 3, 4, 6), 6, 3), ("the group of twelve (four things)", A4, 2 if "plant" in sys.argv else 3, (2, 3, 4, 6, 12), 24, 8), ("the 24 turns of a cube", S4, None, (2, 3, 4, 6, 8, 12, 24), 648, 9),
       ("the quaternions, 8", Q8, 2, (2, 3, 4), 6, 6), ("five things, 20", F20, 4, (2, 3, 4, 5, 8, 10, 20), 48, 12), ("seven things, 21", F21, 3, (2, 3, 6, 7, 21), 24, 16)]
if __name__ == "__main__":
    ok = True
    for name, G, want, tried, size_, pairs_ in ASK:
        n, pl, pr, pinv = classes(G); size = len(closure([pl, pr])); tables = {N: through(pl, pr, N) for N in tried}; levels = [N for N in tried if tables[N]]
        print("%-34s %d pairs; the moves make a group of %d on them; through a level: %s" % (name, n, size, ("the least is %d" % levels[0]) if levels else "none of %s" % (tried,)))
        ok &= size == size_ and n == pairs_ and ((levels[:1] == [want]) if want else not levels)
        still = sum(1 for i, x in enumerate(pinv) if x == i); line = "   both records inverted: %d of %d pairs stay where they are" % (still, n)
        if levels:
            N = levels[0]; minus = tables[N][((N - 1, 0), (0, N - 1))]; line += "; that is what the matrix minus one does: %s" % (minus == pinv); ok &= minus == pinv
            ok &= (still == n) if N == 2 else (still == 0)
        print(line)
    print("the first three as the listening seats have them; the hidden sign of the four things is BOTH RECORDS INVERTED; and past the twelve some go through a level and some through none (sm3)" if ok else "NOT SO"); sys.exit(0 if ok else 1)
