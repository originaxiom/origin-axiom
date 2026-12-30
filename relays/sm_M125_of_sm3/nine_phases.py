"""sm3's M125, section 2, by a second hand.  Closed odd run W = P P P, P = add add add exchange: a, b the two records' ways, T the turn: T a T' = W(a), T b T' = W(b), T T = 1.
Light waves with a phase on the records, counted exactly in whole numbers modulo a prime; nothing taken from sm3's programs.   python3 nine_phases.py"""
import itertools
import numpy as np
def is_prime(n): return n > 1 and all(n % d for d in range(2, int(n**.5) + 1))
PR = next(p for p in range(10**6 + 3, 10**7, 6) if is_prime(p) and p % 6 == 1); g = next(pow(x, (PR - 1) // 6, PR) for x in range(2, 100) if pow(x, (PR - 1) // 2, PR) != 1 and pow(x, (PR - 1) // 3, PR) != 1)          # a sixth root of one
w3, minus = pow(g, 2, PR), PR - 1; assert pow(g, 3, PR) == minus and (w3 * w3 + w3 + 1) % PR == 0
def red(w):
    o = []
    for x in w:
        if o and o[-1] == -x: o.pop()
        else: o.append(x)
    return o
ADD, EXC = {1: [1, 2], 2: [2]}, {1: [2], 2: [1]}
def sub(m, w): return red([y for x in w for y in (m[x] if x > 0 else [-z for z in reversed(m[-x])])])
def then(m, n): return {k: sub(n, m[k]) for k in (1, 2)}                                                                                # first m, then n put into it
def run(s):
    m = {1: [1], 2: [2]}
    for c in s: m = then(ADD if c == "a" else EXC, m)
    return m
mat = lambda m: np.array([[sum((x == j) - (x == -j) for x in m[i]) for j in (1, 2)] for i in (1, 2)])
def rank(M):
    M = [list(r) for r in M]; r = 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c] % PR), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; iv = pow(M[r][c], -1, PR); M[r] = [x * iv % PR for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]: f = M[i][c]; M[i] = [(x - f * y) % PR for x, y in zip(M[i], M[r])]
        r += 1
    return r
def fox(w, ch, n):
    d = [0] * n; pre = 1
    for x in w:
        v = ch[abs(x)]
        if x > 0: d[x - 1] = (d[x - 1] + pre) % PR; pre = pre * v % PR
        else: pre = pre * pow(v, -1, PR) % PR; d[-x - 1] = (d[-x - 1] - pre) % PR
    assert pre == 1, "the phase is not kept"; return d
def light(W, al, be):
    """steps without weight on the space before the turn, and how many of them the turn leaves alone or takes over"""
    W2 = then(W, W); tr = al == be == 1; ch = {1: al, 2: be}; n = 2 - rank([fox(red(W2[k] + [-k]), ch, 2) for k in (1, 2)]) - (0 if tr else 1); out = []
    for t in (1, minus):
        c = {1: al, 2: be, 3: t}; out.append(3 - rank([fox([3, k, -3] + [-x for x in reversed(W[k])], c, 3) for k in (1, 2)] + [fox([3, 3], c, 3)]) - (0 if tr and t == 1 else 1))
    return n, out[0], out[1]
kept = lambda W, al, be: all((pow(al, int(r[0]), PR) * pow(be, int(r[1]), PR) - v) % PR == 0 for r, v in zip(mat(W), (al, be)))
if __name__ == "__main__":
    P = run("aaae"); W = then(P, then(P, P)); print("P", mat(P).tolist(), "trace", np.trace(mat(P)), "; P three times: trace", np.trace(mat(W)), "; does it turn the end over:", sub(P, [1, 2, -1, -2]) == [2, 1, -2, -1])
    six = [pow(g, k, PR) for k in range(6)]; name = {pow(g, k, PR): n for k, n in enumerate(("1", "-w w", "w", "-1", "w w", "-w"))}
    byP = [(x, y) for x in six for y in six if kept(P, x, y)]; print("phases of order six at the most that P keeps:", [(name[x], name[y]) for x, y in byP]); w = next(q for q in byP if q != (1, 1)); wb = tuple(pow(x, -1, PR) for x in w)
    signs = [(minus, 1), (1, minus), (minus, minus)]; ring = [signs.index(tuple(pow(s[0], int(r[0]), PR) * pow(s[1], int(r[1]), PR) % PR for r in mat(P))) for s in signs]; print("P takes the three signs", [0, 1, 2], "to", ring, "; the whole run keeps them:", all(kept(W, *s) for s in signs))
    mul = lambda p, q: (p[0] * q[0] % PR, p[1] * q[1] % PR); one = (1, 1); seen = {}
    for nm, c in (("no root", one), ("root", w), ("its opposite", wb)): r = [light(W, *mul(s, c)) for s in signs]; seen[nm] = r; print("   the three signs with %-13s steps without weight (before the turn; left alone; taken over): %s" % (nm, r))
    print("   without a sign: nothing", light(W, *one), "| root", light(W, *w), "| its opposite", light(W, *wb))
    print("every one of the nine has just one, and the turn does the same to all:", len({x for r in seen.values() for x in r}) == 1 and seen["root"][0][0] == 1)
    # a family: products of an even number of letters; phases as powers of the root: colours p, the two others q, the whole r
    for who, p, q, r in (("three letters carry the root (sm3)", 1, 0, 0), ("two letters carry it, matter as a whole its opposite", 0, 1, -1)):
        f = {"Q": r + p + q, "u": r + 2 * p, "e": r + 2 * q, "d": r + 2 * p + 2 * q, "L": r + 3 * p + q, "neutral": r}; pw = {0: one, 1: w, 2: wb}
        cnt = {k: sorted({light(W, *mul(s, pw[v % 3]))[1:] for s in signs}) for k, v in f.items()}; left = sum(1 for i in range(5) for j in range(5) if ((p if i < 3 else q) - (p if j < 3 else q)) % 3 == 0) - 1
        D, C = light(W, *pw[q % 3]), light(W, *pw[p % 3]); print("%s: powers of the root %s; the five multiply to %s" % (who, {k: v % 3 for k, v in f.items()}, {0: "one", 1: "the root", 2: "its opposite"}[(3 * p + 2 * q) % 3])); print("     light waves of each kind, for each of the three signs: %s; of the 24 there are left %d" % (cnt, left)); print("     what gives mass, as a step: the doublet %d, its coloured companion %d; the neutral one with itself: %s" % (D[0], C[0], "nothing in the way" if 2 * f["neutral"] % 3 == 0 else "carries a root, so no weight of its own"))
