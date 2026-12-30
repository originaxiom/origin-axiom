"""M185, section 4: a flat space turned by three force fields, one along each direction.  How far can the pull of these fields turn something with a spin and a charge, turn by turn, at the most?
(The pull summed over the turn, all three added: more than any turning that comes of it.)  A turn of space gives a plain spin pi/4 = 0.785.   python3 who_hears_a_charge.py"""
import numpy as np
from scipy.integrate import solve_ivp
P = np.array([1., 1.1, .9])
def rhs(t, y):
    x = y[:3]; e = np.exp(x); f = P * P * e; h = np.exp((x.sum() - x) / 2)                                                               # h: the product of the two other lengths
    return np.concatenate([y[3:6], [-f[0] + f[1] + f[2], f[0] - f[1] + f[2], f[0] + f[1] - f[2]], P * e, [np.abs(y[6:9]) @ h]])
def run(u, turns, deep):
    p = np.array([-u, 1 + u, u * (1 + u)]) / (1 + u + u * u); x = np.array([deep, 1.35 * deep, 1.8 * deep]); v = -2 * p; v[2] = (2 * np.sum(P * P * np.exp(x)) - v[0] * v[1]) / (v[0] + v[1])      # Einstein's law at the start: the rates two by two add up to twice the fields' weight
    y = np.concatenate([x, v, [.3, -.2, .5, 0.]]); out = []; who = []; held = []
    for _ in range(turns):
        v = np.abs(y[3:6]).max(); g = int(np.argmax(y[3:6])); who.append(g + 1); y[9] = 0; vg = y[3 + g]
        ev = lambda t, z, g=g: z[3 + g]; ev.terminal = True; ev.direction = -1
        r = solve_ivp(rhs, (0, (4 * abs(y[g]) + 40) / y[3 + g]), y, method="DOP853", rtol=1e-8, atol=1e-13, events=ev, max_step=.5 / y[3 + g]); y = r.y[:, -1]
        r = solve_ivp(rhs, (0, 8 / vg), y, method="DOP853", rtol=1e-8, atol=1e-13, max_step=.5 / vg); y = r.y[:, -1]; out.append(y[9]); held.append(abs(y[3] * y[4] + y[4] * y[5] + y[5] * y[3] - 2 * np.sum(P * P * np.exp(y[:3]))))
    return who, out, max(held)
for u, deep in ((1.7, -8.), (2.6, -8.), (1.35, -10.), (3.4, -14.), (2.6, -4.)): w, o, h = run(u, 4, deep); print("start %.2f, first wall at %3.0f: directions %s, the pull at the most: %s   (the law held to %.0e)" % (u, deep, w, "  ".join("%.0e" % x for x in o), h), flush=True)
print("for a charge of n in place of one: n times as much")
