"""Six moves make the opposite: take the second from the first, add the first to the second, three times over. In which of the five spaces
does one see that something has happened?   python3 where_the_opposite_shows.py [fault]      fault: one add too few; the checks must fail"""
import cmath, itertools, math, random, sys
FAULT = sys.argv[1:] == ["fault"]
MOVES = {"l": ((1, 1), (0, 1)), "L": ((1, -1), (0, 1)), "r": ((1, 0), (1, 1)), "R": ((1, 0), (-1, 1))}     # small: add; capital: take back
SIX = "LrLrL" if FAULT else "LrLrLr"
mul = lambda A, B: tuple(tuple(sum(A[i][k]*B[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))
ONE, MINUS = ((1, 0), (0, 1)), ((-1, 0), (0, -1))
def product(w):
    M = ONE
    for c in w: M = mul(M, MOVES[c])
    return M
# --- the space round the trefoil: a lattice as the point (u, v), the trefoil where u^3 = v^2
def lattice(w1, w2):
    for _ in range(500):
        if abs(w2) < abs(w1): w1, w2 = w2, w1
        k = round((w1.conjugate()*w2).real/abs(w1)**2)
        if not k: break
        w2 -= k*w1
    t = w2/w1
    if t.imag < 0: t = -t
    q = cmath.exp(2j*math.pi*t); s = lambda n, k: sum(d**k for d in range(1, n + 1) if n % d == 0)
    return (1 + 240*sum(s(n, 3)*q**n for n in range(1, 11)))/w1**4, (1 - 504*sum(s(n, 5)*q**n for n in range(1, 11)))/w1**6
START = ((1.13, 0.31), (-0.22, (1 - 0.31*0.22)/1.13))                                                    # any pair will do
def way(w, steps=60):
    """each move drawn out evenly; after every whole move the pair of records spans the same lattice again"""
    M = ONE; out = []
    for c in w:
        (a, b), (d, e) = MOVES[c]
        for i in range(steps):
            t = i/steps; g = mul(START, mul(M, ((1, b*t), (d*t, 1)))); out.append(lattice(complex(g[0][0], g[1][0]), complex(g[0][1], g[1][1])))
        M = mul(M, MOVES[c])
    g = mul(START, M); return out + [lattice(complex(g[0][0], g[1][0]), complex(g[0][1], g[1][1]))]
def round_the_knot(p):
    z = [u**3 - v**2 for u, v in p]; return sum(cmath.phase(b/a) for a, b in zip(z, z[1:]))/2/math.pi
# --- the states, by their three traces
def state(w, p):
    x, y, z = p
    for c in w: x, y, z = {"l": (x, z, x*z - y), "L": (x, x*y - z, y), "r": (z, y, z*y - x), "R": (x*y - z, y, x)}[c]
    return x, y, z
# --- the carriers at the undisturbed state
def qm(a, b): return (a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3], a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2], a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1], a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0])
H = math.sqrt(.5); CARRY = {"l": (H, H, 0, 0), "L": (H, -H, 0, 0), "r": (H, 0, -H, 0), "R": (H, 0, H, 0)}
def carrier(w):
    q = (1, 0, 0, 0)
    for c in w: q = qm(q, CARRY[c])
    return q
near = lambda a, b, e=1e-9: all(abs(x - y) < e for x, y in zip(a, b))
COUNT = {"l": 1, "R": 1, "r": -1, "L": -1}; count = lambda w: sum(COUNT[c] for c in w)
ok = True
def say(text, good): global ok; ok &= good; print(("holds  " if good else "FAILS  ") + text)
if __name__ == "__main__":
    say("the six moves turn both signs and nothing else", product(SIX) == MINUS)
    say("runs: of the 8190 runs of up to 12 adds none makes it", all(product(w) != MINUS for n in range(1, 13) for w in itertools.product("lr", repeat=n)))
    p = way(SIX); a, b = p[0], p[-1]
    say("shapes: the way ends at the shape where it began", abs(a[0]**3/a[1]**2 - b[0]**3/b[1]**2) < 1e-6)
    say("pairs: the way ends at the pair where it began", near(a, b, 1e-6))
    n = round_the_knot(p); say("pairs: and on the way it has gone six times round the knot (%+.6f)" % n, abs(abs(n) - 6) < 1e-6)
    random.seed(1); q = [tuple(random.uniform(-2, 2) for _ in range(3)) for _ in range(200)]
    say("states: 200 of 200 are where they were", all(near(state(SIX, s), s, 1e-6) for s in q))
    say("turns: it ends on the corner straight across, and not where it began", near(carrier(SIX), (-1, 0, 0, 0)))
    bad = {1: 0, -1: 0}; seen = {1: 0, -1: 0}; turned = 0
    for m in range(1, 10):
        for w in itertools.product("lLrR", repeat=m):
            M = product(w)
            if M not in (ONE, MINUS): continue
            s = M[0][0]; seen[s] += 1; bad[s] += count(w) % 12 != (0 if s == 1 else 6); turned += not near(carrier(w), (s, 0, 0, 0))
    say("of all %d runs of up to nine moves that end at nothing, the count round the knot is 0 or a dozen; of the %d that end at the opposite, it is six more" % (seen[1], seen[-1]), not bad[1] and not bad[-1] and min(seen.values()) > 0)
    say("and the carrier ends where it began for the first and straight across for the second", turned == 0)
    w = "".join(random.choice("lLrR") for _ in range(9)); say("the count by letters is the count on the curve (%s: %+d, %+.6f)" % (w, count(w), round_the_knot(way(w))), abs(abs(count(w)) - abs(round_the_knot(way(w)))) < 1e-6 and round_the_knot(way(w))*count(w) >= 0)
    sys.exit(not ok)
