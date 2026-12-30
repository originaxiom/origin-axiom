"""All pieces in one table.  A run = a word in add (L), the other add (R), exchange (P); what it does to the three signs of two records, and its determinant.  Exact, no data."""
import itertools, collections
M = {"L": ((1, 1), (0, 1)), "R": ((1, 0), (1, 1)), "P": ((0, 1), (1, 0))}
mul = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
SIGNS = [(1, 0), (0, 1), (1, 1)]                                              # the sign on the first record, on the second, on both; a run acts by its transpose modulo two
def order(A):
    go = lambda s: ((A[0][0] * s[0] + A[1][0] * s[1]) % 2, (A[0][1] * s[0] + A[1][1] * s[1]) % 2); kept = sum(go(s) == s for s in SIGNS); return {3: 1, 1: 2, 0: 3}[kept]
def facts(A):
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]; tr = A[0][0] + A[1][1]; o = order(A)
    return dict(hand=det < 0, ring=o == 3, sign=o < 3, apart=o == 1, even_trace=tr % 2 == 0, grows=abs(tr) > 2 or (det < 0 and tr != 0), det=det, o=o, tr=tr)
if __name__ == "__main__":
    seen = collections.defaultdict(set); bad = 0
    for n in range(1, 11):
        for w in itertools.product("LRP", repeat=n):
            A = ((1, 0), (0, 1))
            for c in w: A = mul(A, M[c])
            f = facts(A); seen[(f["det"], f["o"])].add(A); bad += f["sign"] != f["even_trace"]
    print("classes met:", len(seen), "of 6; a sign is kept just if the trace is even, failures:", bad)
    print("det  signs            one hand | three as one ring | a sign to part the force | three kept apart | shortest that grows")
    for d in (-1, 1):
        for o in (1, 2, 3):
            A = min((a for a in seen[(d, o)] if facts(a)["grows"]), key=lambda a: abs(a[0][0]) + abs(a[0][1]) + abs(a[1][0]) + abs(a[1][1])); f = facts(A)
            print("%+d   %-16s %-9s| %-18s| %-25s| %-17s| %s trace %d" % (d, {1: "all kept", 2: "two exchanged", 3: "round in a ring"}[o], *("yes" if f[k] else "-" for k in ("hand", "ring", "sign", "apart")), A, f["tr"]))
    print("both the ring and a sign:", sum(facts(a)["ring"] and facts(a)["sign"] for s in seen.values() for a in s))
    T = mul(M["L"], M["P"]); A = ((1, 0), (0, 1)); print("the one step taken n times:")
    for n in range(1, 13): A = mul(A, T); f = facts(A); print("  %2d  hand %-3s ring %-3s sign %-3s apart %-3s trace %d" % (n, *("yes" if f[k] else "-" for k in ("hand", "ring", "sign", "apart")), f["tr"]))
