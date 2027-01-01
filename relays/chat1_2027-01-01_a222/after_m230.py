"""A222 after M230: floor or ceiling, the chance itself, the three directions, the speed."""
import numpy as np, random
mm = lambda A, B: (A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3], A[2]*B[0]+A[3]*B[2], A[2]*B[1]+A[3]*B[3])
E = (1, 0, 0, 1); G4 = [(1, 1, 0, 1), (1, 0, 1, 1), (1, -1, 0, 1), (1, 0, -1, 1)]
add3 = lambda a, b: tuple(x+y for x, y in zip(a, b)); G6 = [tuple(s*(i == j) for j in range(3)) for i in range(3) for s in (1, -1)]
def ball(gens, mul, one, r):
    num = {one: 0}; lay = [0]; fr = [one]
    for k in range(r):
        nx = []
        for m in fr:
            for g in gens:
                t = mul(m, g)
                if t not in num: num[t] = len(num); lay.append(k+1); nx.append(t)
        fr = nx
    n = len(num); nb = np.full((len(gens), n), n)
    for m, i in num.items():
        for j, g in enumerate(gens): nb[j, i] = num.get(mul(m, g), n)
    return nb, np.array(lay), num
def stopped(nb, rounds):
    """chance ever to be back at the start, for the walk that is stopped outside the ball: a floor that rises to the truth"""
    n = nb.shape[1]; h = np.zeros(n+1); h[0] = 1
    for _ in range(rounds):
        new = h[nb].mean(0); new[0] = 1; h[:n] = new
    return h[nb[:, 0]].mean()
nb, lay, num = ball(G4, mm, E, 15); n = nb.shape[1]; p = np.zeros(n+1); p[0] = 1; ps = []
for k in range(15):
    q = np.zeros(n+1); q[:n] = p[nb].mean(0); p = q; ps.append(float((p[:n]**2).sum()))
rat = [b/a for a, b in zip([1]+ps, ps)]; print("1. ratios of the chances to be back, 2 to 30 steps:", [round(x, 4) for x in rat], "; rising:", all(b > a for a, b in zip(rat, rat[1:])))
G = 1+sum(ps)+ps[-1]*rat[-1]/(1-rat[-1]); print("   floor at the last rate:", round(1-1/G, 4))
print("2. stopped outside the ball of radius r:", [(r, round(stopped(ball(G4, mm, E, r)[0], 600), 5)) for r in (4, 6, 8, 10, 12, 14)])
print("3. three directions, stopped outside radius r:", [(r, round(stopped(ball(G6, add3, (0, 0, 0), r)[0], 4*r*r), 4)) for r in (5, 10, 20, 30)], "(Polya: 0.3405; slow to settle)")
def speed(gens, mul, one, n, T, size):
    random.seed(7); out = []
    for _ in range(T):
        m = one
        for _ in range(n): m = mul(m, random.choice(gens))
        out.append(size(m))
    return sum(out)/T
lg = lambda m: np.log(float(sum(x*x for x in m))/2); ab = lambda a: sum(x*x for x in a)**.5
for name, g, f, o, s in (("ours, by the logarithm of the size", G4, mm, E, lg), ("three directions, by the distance", G6, add3, (0, 0, 0), ab)):
    v = [speed(g, f, o, k, 4000, s) for k in (100, 200, 400)]; print("4.", name, "after 100, 200, 400 steps:", [round(float(x), 2) for x in v], "; ratios", [round(float(b/a), 2) for a, b in zip(v, v[1:])])
