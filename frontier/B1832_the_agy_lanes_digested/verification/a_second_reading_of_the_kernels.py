"""P-524: B1832 section 1.1 read hostilely, by a second road and at forty digits (the advisor seat, 2026-12-26; data-free).

    python3 a_second_reading_of_the_kernels.py

The road does not use the product formula. A channel's P_s(u) has one simple pole in a cell, at u = 0. So if it takes the
multipliers of a theta function over theta_1 it IS one, up to a number: theta functions of degree one with given multipliers
are one-dimensional. So it is enough to read the multipliers off the definition, and they hang on X + Y alone."""
import itertools, random
import mpmath as mp
mp.mp.dps = 40; I = mp.mpc(0, 1); pi = mp.pi; H = mp.mpf(1) / 2
def thc(a, b, u, T, N=14): return mp.fsum(mp.exp(I*pi*T*(n + a)**2 + 2*I*pi*(n + a)*(u + b)) for n in range(-N - int(mp.re(a)), N + 1 - int(mp.re(a))))
def th1(u, t): return -I*mp.fsum((-1)**k*mp.exp(I*pi*t*(k + H)**2 + I*pi*(2*k + 1)*u) for k in range(-14, 14))
# the coupling, written out from its definition (B1656, bil and pairs): the spinor X = (X0, X1), and eps C_s for the four units
def P(x, y, u, t):
    (ax, bx), (ay, by) = x, y; T = 2*t; t1 = th1(u, t); den = I*mp.exp(-I*pi*t/2)*mp.exp(-I*pi*u)*t1
    X0, X1, Y0, Y1 = thc(ax, bx, u, T), thc(ax, bx, u + t, T), thc(ay, by, u, T), thc(ay, by, u + t, T)
    M = [[X0*Y0/t1, mp.exp(I*pi*by)*X0*Y1/den], [mp.exp(I*pi*bx)*X1*Y0/den, mp.exp(I*pi*(bx + by))*X1*Y1/th1(u + t, t)]]
    # eps C: eps = ((0,1),(-1,0)); 1 -> eps; i -> eps diag(i,-i) = ((0,-i),(-i,0)); j -> eps eps = -1; k = i j -> eps QI QJ
    return {"1": M[0][1] - M[1][0], "i": -I*(M[0][1] + M[1][0]), "j": -(M[0][0] + M[1][1]), "k": I*M[0][0] - I*M[1][1]}
SHIFT = {"k": (0, 0), "j": (0, H), "i": (H, 0), "1": (H, H)}                     # the channel's half periods, as the arc has them
def pieces(x, y):
    (ax, bx), (ay, by) = x, y; return ax + ay, (bx + by)/2, ax - ay, bx - by
def closed(x, y, u, t):                                                           # B1832 section 1.1, as printed
    s, be, d, de = pieces(x, y); dh = d - H; q = th1(u, t)
    return {"k": I*thc(d, de/2, 0, t)*thc(s, be, u, t)/q, "j": -mp.exp(-I*pi*(s + d))*thc(d, de/2 + H, 0, t)*thc(s, be + H, u, t)/q,
            "i": -thc(dh, de/2, 0, t)*thc(s + H, be, u, t)/q, "1": -I*mp.exp(-I*pi*(s + H + dh))*thc(dh, de/2 + H, 0, t)*thc(s + H, be + H, u, t)/q}
def main(seed=5, n=12):
    rng = random.Random(seed); R = lambda a, b: mp.mpf(rng.uniform(a, b)); worst = dict(mult=mp.mpf(0), closed=mp.mpf(0), same=mp.mpf(0)); other = mp.inf; plant = mp.inf
    for k in range(n):
        t = mp.mpc(R(-H, H), R(0.8, 2)); u = mp.mpc(R(.1, .4), R(.1, .5)); cx = k % 3 == 2                 # every third with complex characteristics
        c = lambda: mp.mpc(R(-2, 2), R(-.4, .4)) if cx else R(-2, 2)
        x, y = (R(-2, 2), c()), (R(-2, 2), c()); s, be, d, de = pieces(x, y); A = P(x, y, u, t); B1 = P(x, y, u + 1, t); Bt = P(x, y, u + t, t); C = closed(x, y, u, t)
        x2 = (x[0], x[1] + mp.mpf("0.37")); y2 = (y[0], y[1] - mp.mpf("0.37")); K = lambda p, q, v, a: P(p, q, v, t)[a]/P(p, q, u, t)[a]
        x3 = (x[0], x[1] + mp.mpf("0.37"))
        for a, (sh, bh) in SHIFT.items():
            m1 = -mp.exp(2*I*pi*(s + sh)); mt = -mp.exp(-2*I*pi*(be + bh))                                    # theta[s+sh, be+bh](u)/theta_1(u): u -> u+1, u -> u+t
            worst["mult"] = max(worst["mult"], abs(B1[a]/A[a]/m1 - 1), abs(Bt[a]/A[a]/mt - 1)); worst["closed"] = max(worst["closed"], abs(C[a]/A[a] - 1))
            v = u*mp.mpf("0.6"); worst["same"] = max(worst["same"], abs(K(x, y, v, a)/K(x2, y2, v, a) - 1)); other = min(other, abs(K(x, y, v, a)/K(x3, y, v, a) - 1))
            plant = min(plant, abs(B1[a]/A[a]/(-m1) - 1))
    return worst, other, plant
if __name__ == "__main__":
    w, o, p = main()
    print("the multipliers are those of theta[s + shift, beta + shift] over theta_1: %s" % mp.nstr(w["mult"], 2)); print("the closed form as printed: %s" % mp.nstr(w["closed"], 2))
    print("b_x + b_y kept, b_x - b_y moved: the kernels differ by %s; the sum moved: by %s at the least; a planted wrong multiplier: %s" % (mp.nstr(w["same"], 2), mp.nstr(o, 2), mp.nstr(p, 2)))
