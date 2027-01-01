"""A223, second question. The hand of the whole and the hand of the beginning, at T and at 4T."""
import random, sys
sys.argv = ["x"]; src = open(__file__.replace("is_it_kept.py", "hand_on_the_drift.py")).read().split('NAMES =')[0]; exec(src)
def whole(w):
    c = core(w)
    if not c: return 0
    d = c.count(1)-c.count(2); return (d > 0)-(d < 0)
def begin(m):
    """towards the image of i: the start is i; up to the half turn about i the first letter is L beyond the unit circle, R within"""
    a, b, c, d = m; x, y = a*a+b*b, c*c+d*d            # |m(i)|^2 = (a^2+b^2)/(c^2+d^2)
    return (x > y)-(x < y)
random.seed(23)
# control: L^5 R and its like
for name, ls in (("L L L R", [0, 0, 0, 1]), ("R R R L", [1, 1, 1, 0]), ("L R", [0, 1]), ("undone L L L R", [3, 2, 2, 2])):
    m = (1, 0, 0, 1); w = []
    for j in ls:
        g, l = ST[j]; m = mm(m, g)
        for x in l: put(w, x)
    print("control", name, "whole", whole(w), "beginning", begin(m))
for T, N in ((100, 20000), (200, 10000), (400, 5000)):
    A = {"whole": [0, 0, 0, 0], "beginning": [0, 0, 0, 0]}
    for _ in range(N):
        m = (1, 0, 0, 1); w = []; at = {}
        for n in range(1, 4*T+1):
            g, l = random.choice(ST); m = mm(m, g)
            for x in l: put(w, x)
            if n in (T, 4*T): at[n] = {"whole": whole(w), "beginning": begin(m)}
        for k in A:
            a, b = at[T][k], at[4*T][k]
            A[k][3] += b > 0; A[k][0] += a*b > 0; A[k][1] += a*b < 0; A[k][2] += a*b == 0
    for k, (s, o, z, L) in A.items(): print(f"T {T}, {N} histories; hand of the {k}: same {s/(s+o):.3f}, other {o/(s+o):.3f} (no hand at one of the two: {z}); L at 4T {L/N:.3f}")
