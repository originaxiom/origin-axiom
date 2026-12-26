"""the family that stands alone, on a history that reads the same backwards: does what goes round keep it alone (the program does not know that it must), and how much does it add to its e-kind over its d-kind, by time"""
import sys, numpy as np
from final import *
def turn_in(z):
    td = z["out"]["d"][0]; C0 = td[1:, 1:].T.imag; p = td[1:, 0].real; b1 = p / np.linalg.norm(p); b2 = np.array([-b1[1], b1[0]]); a2 = C0 @ b2; a2 = a2 / np.linalg.norm(a2); a1 = np.array([a2[1], -a2[0]]); a1 = a1 * np.sign(a1 @ C0 @ b1); return C0, p, np.array([a1, a2]), np.array([b1, b2])
def look(fd, fe, l0, l1, los=(.09, .105, .125), loud=True):
    z = load(fd, fe); Ts = np.array(z["Ts"]); C0, p, A, B = turn_in(z); td, md, hd = split(z, "d"); te, me, he = split(z, "e"); t0 = A @ C0 @ B.T; loud and print("the table on the two directions, alone and not:", np.round(t0, 4).tolist())
    m, h = [np.einsum("ai,tij,bj->tab", A, (-x[:, 1:, 1:] - y[:, 1:, 1:].transpose(0, 2, 1)).imag, B) for x, y in ((me, md), (he, hd))]; HA, HB = z["HA"], z["HB"]; lg = 7 / 64 * 6 / 5 * (A @ (C0 @ HB - HA @ C0) @ B.T); res = {}
    names = {(1, 1): "alone", (0, 0): "not alone", (0, 1): "across", (1, 0): "across too"}
    for k, nm in names.items():
        c = t0[k] if k[0] == k[1] else 1.; R = (m + h)[:, k[0], k[1]] / c; loud and print("%-10s R by time %s" % (nm, " ".join("%7.3f" % x for x in R)))
        if k[0] == k[1]:
            v = []
            for lo in los: q, below, chk = integral(Ts, m[:, k[0], k[1]] / c, h[:, k[0], k[1]] / c, -3., lg[k] / c, l0, l1, lo); v.append(q + 3 * GE); loud and print("     fit from %.3f: whole %.2f (of it below %.2f) | at the points %.3f | not in the fit: %s" % (lo, q + 3 * GE, below, lg[k] / c, " ".join("%.3f: %.2f for %.2f" % x for x in chk)))
            res[nm] = v
            # and the logarithm left free in the fit
            for lo, hi in ((.075, .25), (.09, .29)): T = Ts[(Ts >= lo * .999) & (Ts <= hi)]; s = (Ts >= lo * .999) & (Ts <= hi); g = lambda l: T[:, None] ** (np.arange(3) - 1.5) * np.exp(-l * l / 4 / T)[:, None]; M = np.hstack([np.ones((len(T), 1)), g(l0)]); r0 = np.linalg.lstsq(M, m[s, k[0], k[1]] / c, rcond=None)[0][0]; loud and print("     the value at no time at all, left free in the fit (%.3f to %.2f): %.3f, expected %.3f; one leg by itself would be %.2f" % (lo, hi, r0, lg[k] / c, 7 / 64 * 18 / 5 * 3.4))
    return Ts, res
if __name__ == "__main__": look(sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
