"""R11: Einstein's law in seven directions, three flat of ours (size a) and three flat further ones (sizes L1, L2, L3), with light, with dust, or empty.  No data.
In the time of the outside clock t: H = a'/a, K_i = L_i'/L_i, G = 3 H + K1 + K2 + K3;
    K_i' = - G K_i + (p_i - T/5),   H' = - G H + (p - T/5),   and the first law: 3 H H + 3 H sum K + sum_{i<j} K_i K_j = rho.
light: p = rho/3, p_i = 0, T = 0;   dust: p = p_i = 0, T = - rho."""
import numpy as np
from scipy.integrate import solve_ivp
def run(light, dust, until=1e12, K0=(0.9, -0.35, -0.5), H0=0.5):
    """start at t = 1 with rates H0, K0; the emptier part is fixed by the first law: light and dust share what is left, in the proportion asked for"""
    K = np.array(K0, float); s = K.sum(); kin = 3 * H0 ** 2 + 3 * H0 * s + K[0] * K[1] + K[0] * K[2] + K[1] * K[2]
    if light + dust == 0:                                                                                 # empty: choose H0 so that the first law holds with nothing there
        e2 = K[0] * K[1] + K[0] * K[2] + K[1] * K[2]; H0 = (-3 * s + np.sqrt(9 * s * s - 12 * e2)) / 6; rl = rd = 0.
    else: assert kin > 0; rl, rd = kin * light / (light + dust), kin * dust / (light + dust)
    def f(x, y):                                                                                          # x = ln t
        t = np.exp(x); la, l1, l2, l3, H, k1, k2, k3 = y; k = np.array([k1, k2, k3]); V = 3 * la + l1 + l2 + l3; r, d = rl * np.exp(-4 * la - l1 - l2 - l3), rd * np.exp(-V); G = 3 * H + k.sum()
        return t * np.concatenate([[H], k, [-G * H + r / 3 + d / 5], -G * k + d / 5])
    xs = np.linspace(0, np.log(until), 7); s = solve_ivp(f, (0, xs[-1]), [0, 0, 0, 0, H0, *K], t_eval=xs, method="LSODA", rtol=1e-10, atol=1e-14); return np.exp(xs), s.y
def show(name, light, dust):
    t, y = run(light, dust); print(name); print("    time            :", "  ".join("%8.0e" % x for x in t)); 
    for i in range(3): print("    further one %d   :" % (i + 1), "  ".join("%8.3g" % np.exp(v) for v in y[1 + i]))
    print("    how fast, K t   :", "  ".join("%8.1e" % np.max(np.abs(y[5:8, j]) * t[j]) for j in range(len(t))), "| ours: H t", "%.3f" % (y[4, -1] * t[-1]))
    return y
if __name__ == "__main__":
    show("empty", 0, 0); show("with light", 1, 0); y = show("with light and a millionth of dust", 1, 1e-6); show("with dust alone", 0, 1)
