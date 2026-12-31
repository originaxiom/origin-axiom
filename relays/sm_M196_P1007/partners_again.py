"""The partners of the fourteen, by a way of my own: tell the run on each lattice of every third point that it keeps, make the table small by
exchanges and adds put before and behind (which changes nothing but the two records' names), and read its adds and exchanges off from the end.   Exact."""
import itertools, sys
def table(r):
    a, b, c, d = 1, 0, 0, 1
    for n in r: a, b, c, d = c, d, a + n * c, b + n * d
    return a, b, c, d
mul = lambda M, N: (M[0] * N[0] + M[1] * N[2], M[0] * N[1] + M[1] * N[3], M[2] * N[0] + M[3] * N[2], M[2] * N[1] + M[3] * N[3])
least = lambda r: min(q[i:] + q[:i] for q in (tuple(r), tuple(r)[::-1]) for i in range(len(r)))
MOVES = [((1, 1, 0, 1), (1, -1, 0, 1)), ((1, -1, 0, 1), (1, 1, 0, 1)), ((1, 0, 1, 1), (1, 0, -1, 1)), ((1, 0, -1, 1), (1, 0, 1, 1)), ((1, 0, 0, -1), (1, 0, 0, -1)), ((0, 1, 1, 0), (0, 1, 1, 0))]
def read_off(M):
    """the rows of a table without minus signs, or None"""
    a, b, c, d = M; w = ""
    while (a, b, c, d) not in ((1, 0, 0, 1), (0, 1, 1, 0)):
        if min(a, b, c, d) < 0: return None
        if a >= c and b >= d: a, b, w = a - c, b - d, "a" + w                     # the last move was an add
        elif c >= a and d >= b: a, b, c, d, w = c, d, a, b, "e" + w               # it was an exchange
        else: return None
    if (a, b, c, d) == (0, 1, 1, 0): w = "e" + w
    while "ee" in w or (len(w) > 1 and w[0] == w[-1] == "e"): w = w.replace("ee", "") if "ee" in w else w[1:-1]
    if "e" not in w or "a" not in w: return None
    k = w.index("e") + 1; w = w[k:] + w[:k]; return least(tuple(len(x) for x in w.split("e")[:-1]))
def run_of(M):
    seen, front = {M}, [M]
    for _ in range(400):
        front = sorted({tuple(mul(mul(p, m), q)) for m in front for p, q in MOVES} - seen, key=lambda m: sum(map(abs, m)))[:40]; seen |= set(front)
        for m in front:
            r = read_off(m)
            if r and sum(table(r)[i] for i in (0, 3)) == M[0] + M[3]: return r
    return None
def fourteen(top=60):
    out, todo = set(), [(n,) for n in range(1, top + 1)]
    while todo:
        r = todo.pop(); a, b, c, d = table(r)
        if max(a, b, c, d) > top: continue
        if len(r) % 2 and a + d <= top and (a % 2, b % 2, c % 2, d % 2) == (1, 0, 0, 1) and ((a - 1) * (d - 1) - b * c) % 3 == 0: out.add(least(r))
        todo += [r + (n,) for n in range(1, top + 1)]
    return sorted(out, key=lambda r: (table(r)[0] + table(r)[3], r))
def partners(r):
    p, q, s, t = table(r); out = []
    for a, b, c, d in ((1, 0, 0, 3), (3, 0, 0, 1), (1, 0, 1, 3), (1, 0, 2, 3)):
        dt = a * d - b * c; u = (p * a + q * c, p * b + q * d, s * a + t * c, s * b + t * d); N = (d * u[0] - b * u[2], d * u[1] - b * u[3], a * u[2] - c * u[0], a * u[3] - c * u[1])
        if all(v % dt == 0 for v in N): out.append(run_of(tuple(v // dt for v in N)))
    return sorted(out)
MAIN = {(1,1,5): [(1,1,5)]*2, (1,1,1,2,2): [(1,3,5)]*2, (1,1,11): [(1,3,5)]*2, (1,3,5): [(1,1,1,2,2),(1,1,11)], (1,1,17): [(1,5,5)]*2, (1,5,5): [(1,1,17)]*2, (3,3,3): [(3,3,3)]*2, (1,1,2,2,3): [(1,3,11),(1,5,7)], (1,1,23): [(1,5,7)]*2, (1,3,11): [(1,1,2,2,3),(1,3,11)], (1,5,7): [(1,1,2,2,3),(1,1,23)], (1,1,1,1,2,1,2): [(1,5,9)]*2, (1,1,29): [(1,5,9)]*2, (1,5,9): [(1,1,1,1,2,1,2),(1,1,29)]}
if __name__ == "__main__":
    R = fourteen(); ok = len(R) == 14 and all(run_of(table(r)) == r for r in R)
    for r in R: m = partners(r); same = m == MAIN[r]; ok &= same; print("  %2d  %-14s %s   %s" % (table(r)[0] + table(r)[3], ",".join(map(str, r)), " and ".join(",".join(map(str, q)) for q in m), "as main has it" if same else "NOT AS MAIN HAS IT"))
    print("ALL AS MAIN HAS THEM" if ok else "SOMETHING DIFFERS"); sys.exit(0 if ok else 1)
