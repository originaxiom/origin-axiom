"""P-1002, first pass: every closed run of adds and exchanges with a trace up to 15, by what it keeps.  Exact, no data, no length."""
import itertools, math
from collections import Counter
def mul(A, B): return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def runs(tmax):
    """one for each closed run, by its rows of adds m1..mk between exchanges, up to turning round and reading backwards; k odd is an odd run, k even an even one"""
    seen = {}
    def grow(ms, A):
        t = A[0][0] + A[1][1]
        if ms and t <= tmax and not (len(ms) % 2 == 0 and t <= 2):
            w = list(ms); key = min(tuple(v[i:] + v[:i]) for v in (w, w[::-1]) for i in range(len(w))); seen.setdefault(key, A)
        for m in range(1, tmax + 1):
            B = mul(A, ((0, 1), (1, m)))
            if B[1][1] <= tmax: grow(ms + (m,), B)
    grow((), ((1, 0), (0, 1))); return seen
def about(ms, A):
    (a, b), (c, d) = A; n = abs((a - 1) * (d - 1) - b * c); kept = [(p, q) for p in range(n) for q in range(n) if ((a - 1) * p + c * q) % n == 0 and (b * p + (d - 1) * q) % n == 0]
    order = lambda v: n // math.gcd(n, math.gcd(*v)) if v != (0, 0) else 1; o = Counter(order(v) for v in kept); s = o.get(2, 0)
    M = tuple(tuple(x % 2 for x in r) for r in A); three = {0: "ring", 1: "one stays, two change", 3: "each kept"}[s]
    k = next(i for i in range(1, len(ms) + 1) if len(ms) % i == 0 and ms == ms[:i] * (len(ms) // i))
    return {"trace": a + d, "odd": len(ms) % 2 == 1, "phases": len(kept), "sign": s > 0, "signs": three, "cube": o.get(3, 0) > 0, "times": len(ms) // k}
if __name__ == "__main__":
    R = {ms: about(ms, A) for ms, A in runs(15).items()}; odd = {k: v for k, v in R.items() if v["odd"]}; ev = {k: v for k, v in R.items() if not v["odd"]}
    share = lambda D, f: "%d of %d" % (sum(map(f, D.values())), len(D))
    for nm, D in (("odd", odd), ("even", ev)):
        print(nm, "runs to a trace of 15:", len(D)); print("   room for a sign:", share(D, lambda v: v["sign"]), "| room for a cube root:", share(D, lambda v: v["cube"]), "| the three signs:", dict(Counter(v["signs"] for v in D.values())), "| no phase at all:", share(D, lambda v: v["phases"] == 1))
    print("odd, a sign and each of the three kept by itself:", [k for k, v in odd.items() if v["signs"] == "each kept"])
    print("odd, one step done more than once:", {k: v["times"] for k, v in odd.items() if v["times"] > 1})
    for k in ((1,), (1, 1), (1, 1, 1), (2,), (3,), (3, 3, 3)): A = ((1, 0), (0, 1)); [A := mul(A, ((0, 1), (1, m))) for m in k]; print("  ", k, about(k, A))
