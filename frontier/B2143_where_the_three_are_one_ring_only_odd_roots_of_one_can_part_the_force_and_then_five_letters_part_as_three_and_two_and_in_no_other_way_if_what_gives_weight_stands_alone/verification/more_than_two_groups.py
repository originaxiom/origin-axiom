"""B2143, after sm3's hostile reading (row 2711): five letters with phases that an odd ring keeps, multiplying to one, and what gives weight light in one group of letters alone, WITHOUT the wish that there be two groups.  Exact, no data."""
import all_that_is_allowed as E
def ways(order, N=5):
    """{(letters with nothing, sizes of the other groups): ways to give the letters their phases}"""
    out = {}
    for (g, q), v in E.partings(N, order).items():
        if 0 < q < N: rest = list(g); rest.remove(q); out[(q, tuple(rest))] = out.get((q, tuple(rest)), 0) + v
    return out
if __name__ == "__main__":
    for o in (3, 5, 7, 9, 11, 13, 15): w = ways(o); print("phases of order dividing %2d:" % o, ", ".join("%d with none and %s: %d" % (q, " and ".join(map(str, r)), v) for (q, r), v in sorted(w.items(), reverse=True)))
    A = {o: ways(o) for o in range(3, 40, 2)}
    print("two groups only, orders to 39:", sorted({k for w in A.values() for k in w if len(k[1]) == 1}), "| at the orders", [o for o, w in A.items() if any(len(k[1]) == 1 for k in w)])
    print("four with none and one that carries something, orders to 39:", any((4, (1,)) in w for w in A.values()), "| one with none and four alike:", any((1, (4,)) in w for w in A.values()))
    print("two with none, any order to 39:", sorted({k[1] for w in A.values() for k in w if k[0] == 2}))
    print("nobody with none, cube roots:", {g: v for (g, q), v in E.partings(5, 3).items() if q == 0})
