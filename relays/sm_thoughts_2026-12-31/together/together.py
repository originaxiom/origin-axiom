"""WHAT_THEY_MAKE_TOGETHER: all the runs that keep each of the three signs and one and the same cube root. Whole numbers only.   python3 together.py      --control: the cube root is let go"""
import itertools, math, sys
from collections import Counter, defaultdict
BAD = "--control" in sys.argv; V3 = (1, -1); good = True
mul = lambda A, B: (A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3], A[2]*B[0]+A[3]*B[2], A[2]*B[1]+A[3]*B[3]); det = lambda A: A[0]*A[3]-A[1]*A[2]; neg = lambda A: tuple(-x for x in A); one = (1, 0, 0, 1)
def keeps(A): return A[0] % 2 == 1 and A[3] % 2 == 1 and A[1] % 2 == 0 and A[2] % 2 == 0 and (BAD or ((A[0]*V3[0]+A[1]*V3[1]-V3[0]) % 3 == 0 and (A[2]*V3[0]+A[3]*V3[1]-V3[1]) % 3 == 0))
def mirror(a, b):
    """the turning over that leaves the two corners a and b (fractions p/q as pairs) alone; of its two signs the one that keeps the cube root"""
    (p, q), (r, s) = a, b; d = p*s-q*r; assert abs(d) == 1; M = ((p*s+q*r)//d, -2*p*r//d, 2*q*s//d, -(p*s+q*r)//d); return M if keeps(M) else neg(M)
corners = [(-1, 1), (0, 1), (1, 2), (1, 1), (2, 1), (1, 0)] if not BAD else [(0, 1), (1, 1), (1, 0)]; n = len(corners); mir = [mirror(corners[i], corners[(i + 1) % n]) for i in range(n)]
ok = all(keeps(M) and det(M) == -1 and mul(M, M) == one for M in mir); good &= ok; print("%d mirrors, each undone by itself, each keeps the signs%s: %s" % (n, "" if BAD else " and the cube root", ok))
# that they make the whole: every matrix that keeps the labels, with entries up to a bound, is taken down to nothing by them
def down(A):
    """folds A to nothing: the word in the mirrors. The middle of the drum is moved by A and folded back by whichever mirror it lies behind"""
    word = []; mid = complex(.5, .8) if n > 3 else complex(.5, .8)
    def move(M, z): w = z if det(M) > 0 else z.conjugate(); return (M[0]*w+M[1]) / (M[2]*w+M[3])
    B = A
    for _ in range(400):
        z = move(B, mid); behind = None
        for i in range(n):
            (p, q), (r, s) = corners[i], corners[(i + 1) % n]; side = lambda x: (q*s*abs(x)**2 - (p*s+q*r)*x.real + p*r)                    # nought on the edge
            if side(z) * side(mid) < 0: behind = i; break
        if behind is None: break
        B = mul(mir[behind], B); word.append(behind)
    return word, B
R = 26; tried = bad = 0
for a, b, c, d in itertools.product(range(-R + 1, R, 2), range(-R, R + 1, 2), range(-R, R + 1, 2), range(-R + 1, R, 2)):
    if abs(a*d-b*c) == 1 and keeps((a, b, c, d)): tried += 1; w, B = down((a, b, c, d)); bad += B != one and not (BAD and B == neg(one)) or (len(w) % 2 == 1) != (a*d-b*c == -1)
good &= bad == 0; print("every one of %d acts with entries up to %d that keep them is a word in the mirrors, odd if it turns space over; exceptions: %d" % (tried, R, bad))
# free of each other: no word without a mirror twice in a row is nothing
short = 0; layer = {(i,): mir[i] for i in range(n)}
for L in range(2, 7 if n > 3 else 11): layer = {w + (i,): mul(M, mir[i]) for w, M in layer.items() for i in range(n) if i != w[-1]}; short += sum(M in (one, neg(one)) for M in layer.values())
good &= short == 0; print("words up to %d mirrors that are nothing: %d" % (L, short))
# the list by the runs themselves
def necks(t, most=13):
    out = set()
    def go(r, M):
        if len(r) % 2 == 1 and M[0] + M[3] <= t: out.add(min(min(r[i:] + r[:i] for i in range(len(r))), min(r[::-1][i:] + r[::-1][:i] for i in range(len(r)))))
        if len(r) >= most or M[0] > t: return
        for x in range(1, t + 1):
            N = mul(M, (x, 1, 1, 0))
            if N[0] > t: break
            go(r + (x,), N)
    go((), one); return out
own = []
def act(r):
    M = one
    for x in r: M = mul(M, (x, 1, 1, 0))
    return M
turn = lambda r: min(r[i:] + r[:i] for i in range(len(r)))
for r in necks(60):
    M = act(r)
    if M[1] % 2 == 0 and M[2] % 2 == 0 and M[0] % 2 == 1 and M[3] % 2 == 1 and (BAD or (M[0] + M[3]) % 3 == 0): own.append(r)
G = [g for g in itertools.product(range(-2, 3), repeat=4) if abs(det(g)) == 1]
def thrown(r):
    """how often the closed way is thrown back: the run is brought to where it keeps the cube root that was chosen, folded to nothing, and the word's two ends taken off as long as they are the same"""
    M = act(r); out = set(); words = set()
    for g in G:
        d = det(g); h = (g[3]*d, -g[1]*d, -g[2]*d, g[0]*d); A = mul(mul(g, M), h)
        if not keeps(A): continue                                                       # the run itself, and not the run with the half-turn after it
        w, B = down(A); assert B == one or BAD and B == neg(one)
        while len(w) > 1 and w[0] == w[-1]: w = w[1:-1]
        out.add(len(w)); words.add(min(tuple(w[i:] + w[:i]) for i in range(len(w))))
    return sorted(out), sorted(words)
print("\nruns with a trace up to 60 that keep each sign%s, from their rows: %d" % ("" if BAD else " and a cube root", len(own)))
for r in sorted(own, key=lambda r: (act(r)[0] + act(r)[3], r)):
    f, wf = thrown(r); b, wb = thrown(r[::-1]); good &= len(f) == 1 and len(b) == 1 and f[0] % 2 == 1 and b[0] % 2 == 1
    print("   trace %-3d rows %-22s thrown back %-7s  by the mirrors %s" % (act(r)[0] + act(r)[3], ", ".join(map(str, r)), "%d times" % f[0] if f == b else "%d times, and read backwards %d" % (f[0], b[0]), "".join(str(x + 1) for x in wf[0]) + ("" if f == b else ", backwards " + "".join(str(x + 1) for x in wb[0]))))
cl2 = {(0, 1): "a", (1, 1): "b", (1, 0): "c"}; print("corners in their order: which sign each belongs to %s; on the cube root %s" % ([cl2[p % 2, q % 2] for p, q in corners], [(p*V3[1] - q*V3[0]) % 3 == 0 for p, q in corners]))
sys.exit(0 if good else 1)
