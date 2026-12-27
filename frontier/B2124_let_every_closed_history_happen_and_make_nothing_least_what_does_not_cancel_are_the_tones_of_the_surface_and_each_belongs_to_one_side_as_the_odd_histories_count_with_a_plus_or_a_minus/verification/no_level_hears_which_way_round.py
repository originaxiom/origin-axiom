"""Is there a level N at which a sum over all histories can tell a history from its mirror (l and r exchanged) or from its reverse?
G_N: the matrices of determinant plus or minus one, their entries kept as remainders by N, up to a common sign.  A character of G_N hears a class.
    python3 no_level_hears_which_way_round.py [the last level, 20]"""
import itertools
import math
import sys


def mul(a, b, n): return ((a[0] * b[0] + a[1] * b[2]) % n, (a[0] * b[1] + a[1] * b[3]) % n, (a[2] * b[0] + a[3] * b[2]) % n, (a[2] * b[1] + a[3] * b[3]) % n)
def one(a, n): return min(tuple(x % n for x in a), tuple(-x % n for x in a))


def classes(n, exchange=True):
    """the number of the class of each element; with exchange=False classes under the two adds alone, which is the control"""
    L, Li, R, Ri, J = (1, 1, 0, 1), (1, -1, 0, 1), (1, 0, 1, 1), (1, 0, -1, 1), (0, 1, 1, 0)
    group = {one((1, 0, 0, 1), n)}; todo = list(group)
    while todo:
        g = todo.pop()
        for h in (L, J):
            k = one(mul(g, h, n), n)
            if k not in group: group.add(k); todo.append(k)
    by = ((L, Li), (Li, L), (R, Ri), (Ri, R)) + (((J, J),) if exchange else ()); number, c = {}, 0
    for g in group:
        if g in number: continue
        number[g] = c; todo = [g]
        while todo:
            x = todo.pop()
            for h, hi in by:
                y = one(mul(mul(h, x, n), hi, n), n)
                if y not in number: number[y] = c; todo.append(y)
        c += 1
    return number


def told(n, exchange=True):
    """(elements told from their transpose, elements told from their mirror) in G_n; the reverse of a history has the transposed matrix, up to the mirror"""
    c = classes(n, exchange)
    return len(c), sum(c[g] != c[one((g[0], g[2], g[1], g[3]), n)] for g in c), sum(c[g] != c[one((g[3], g[2], g[1], g[0]), n)] for g in c)


def over_the_whole_numbers(length):
    """rings of adds whose reverse is neither the same ring nor its mirror: over the whole numbers they are told apart"""
    turns = lambda w: {w[i:] + w[:i] for i in range(len(w))}
    seen, out = set(), []
    for w in map("".join, itertools.product("LR", repeat=length)):
        if w in seen: continue
        other = w.translate(str.maketrans("LR", "RL")); seen |= turns(w) | turns(other)
        if w[::-1] not in turns(w) | turns(other): out.append(w)
    return out


if __name__ == "__main__":
    last = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    for n in range(2, last + 1): print("level %2d: %5d elements, told from their reverse %d, from their mirror %d" % ((n,) + told(n)), flush=True)
    print("control, the exchange not counted among the moves: " + ", ".join("level %d: %d, %d" % ((n,) + told(n, False)[1:]) for n in (3, 4, 5, 7)))
    for k in range(6, 11): w = over_the_whole_numbers(k); print("rings of %d adds that are not their reverse, nor its mirror: %d %s" % (k, len(w), w[0] if w else ""))
