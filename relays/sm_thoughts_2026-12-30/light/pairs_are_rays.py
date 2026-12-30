"""COULD_IT_BE_LIGHT.md, section 2: whole numbers only.   python3 pairs_are_rays.py      --control: the two rays are laid together with a minus, and the sentence on their weight fails"""
import random, sys
BAD = "--control" in sys.argv; random.seed(7); good = True
def say(text, bad): global good; good &= bad == 0; print("%s | exceptions: %d" % (text, bad))
some = lambda: random.randint(-9, 9)
# a pair of numbers (p, q), read as in books: how long, and three directions of space. Whole numbers of the kind p1 + p2 i are allowed; for plain ones the third direction is nought
def ray(p, q):
    (a, b), (c, d) = p, q; return (a*a+b*b+c*c+d*d, 2*(a*c+b*d), a*a+b*b-c*c-d*d, 2*(b*c-a*d))
weight2 = lambda k: k[0]**2 - k[1]**2 - k[2]**2 - k[3]**2                                   # the square of what it weighs
both = lambda k, l: tuple(x + (-y if BAD else y) for x, y in zip(k, l))
times = lambda x, y: (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])
b1 = b2 = b3 = 0
for n in range(6000):
    p, q, r, s = [(some(), some() if n % 2 else 0) for _ in range(4)]; k, l = ray(p, q), ray(r, s); x, y = times(p, s), times(q, r); d = (x[0]-y[0])**2 + (x[1]-y[1])**2
    b1 += weight2(k) != 0; b2 += weight2(both(k, l)) != 4 * d; b3 += n % 2 == 0 and k[3] != 0
say("a pair of numbers is a ray of light: it weighs nothing (6000 pairs, half of them plain whole numbers)", b1); say("plain numbers stay in two directions of space", b3)
say("two rays together weigh twice the size of p s - q r: nothing if they run the same way, and else something", b2)
b = 0
for _ in range(3000):
    u, v = (1, 0), (0, 1)
    for m in random.choices("ax", k=random.randint(0, 30)): u, v = ((u[0]+v[0], u[1]+v[1]), v) if m == "a" else (v, u)
    b += weight2(both(ray((u[0], 0), (u[1], 0)), ray((v[0], 0), (v[1], 0)))) != 4
say("the two records of a run, as two rays, weigh the same together on every run (3000 runs)", b)
sq = lambda M: sum(M[i][k] * M[k][i] for i in (0, 1) for k in (0, 1))                       # nought: like light; less: like time; more: like space (the web seat, 2026-10-29)
E, F = ((0, 1), (0, 0)), ((0, 0), (1, 0)); mix = lambda c: tuple(tuple(E[i][j] + c * F[i][j] for j in (0, 1)) for i in (0, 1)); kind = lambda M: "like light" if sq(M) == 0 else "like time" if sq(M) < 0 else "like space"
got = [kind(E), kind(F), kind(mix(-1)), kind(mix(1))]; print("in the moves' own geometry: add is %s, the other add is %s, the one less the other is %s, both together are %s" % tuple(got)); good &= got == ["like light", "like light", "like time", "like space"]
sys.exit(0 if good else 1)
