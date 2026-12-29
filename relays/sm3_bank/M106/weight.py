"""M106: a weight at the points multiplies, a term along the history adds.  Own tables of the page's form, no measured number.
python3 weight.py [--control]    (the control adds the same table in place of multiplying: exit 1)"""
import sys
import numpy as np
CONTROL = "--control" in sys.argv
rng = np.random.default_rng(106)
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


c = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)
sv = lambda M: np.linalg.svd(M, compute_uv=False)


def table(small):
    """the step first, then the two bendings: any row and column, the block a rank-one piece away from one mass as light as one likes; the block of the e-kinds is minus the other turned over"""
    a = c(2, 2); a[1] = a[0] * c(1)[0] + small * a[1]
    d, e = np.zeros((3, 3), complex), np.zeros((3, 3), complex)
    B = 0.03 * a
    d[0], e[0] = c(3), c(3)
    d[1:, 0], e[1:, 0] = 0, 0
    d[1:, 1:], e[1:, 1:] = B, -B.T
    return d, e


def weight(eps):
    """one plus a weight, brought to one: the factor that a table gets"""
    h = c(3, 3); h = h @ h.conj().T; h *= eps / np.linalg.norm(h, 2)
    w, v = np.linalg.eigh(np.eye(3) + h)
    return v @ np.diag(w ** -0.5) @ v.conj().T


eps = 0.05
print("a weight of %.2f at the most, unlike for Q, d, L, e; 2,000 tables for each row" % eps)
print("lightest d-kind over heaviest | largest move of any mass, over the bound | typical move of l3/m3, in units of the weight | the same move if a table of that size is added")
worst = 0
for small in (1, 1e-2, 1e-4, 1e-6):
    r, move, add, light = 0, [], [], []
    for _ in range(2000):
        d, e = table(small)
        Q, D, L, E = (weight(eps) for _ in range(4))
        if CONTROL:
            d2, e2 = d + (Q - np.eye(3)) * sv(d)[0], e + (L - np.eye(3)) * sv(e)[0]
        else:
            d2, e2 = Q @ d @ D, L @ e @ E
        s, t = sv(d), sv(d2)
        r = max(r, np.abs(np.log(t / s)).max() / -np.log(1 / (1 + eps)))
        move.append(abs(np.log(sv(e2)[2] / t[2] / (sv(e)[2] / s[2]))) / eps)
        h = c(3, 3); h *= eps * s[0] / np.linalg.norm(h, 2)
        add.append(abs(np.log(sv(d + h)[2] / s[2])) / eps)
        light.append(s[2] / s[0])
    worst = max(worst, r)
    print("   %.1e | %.3f | %.2f | %.1f" % (np.median(light), r, np.median(move), np.median(add)))
say("each mass stays within the factor, however light it is", worst <= 1 + 1e-6)


# shares: how the light kinds lie in the heavy u-kind; tables in steps (1, x, x x)
def steps(x):
    f = np.diag([1, x, x * x])
    return f @ c(3, 3) @ f


x = 0.05
u, d = steps(x), steps(x)
rel = []
for _ in range(2000):
    u, d = steps(x), steps(x)
    Q, D, U = weight(eps), weight(eps), weight(eps)
    sh = lambda u, d: np.abs(np.linalg.svd(d)[0].conj().T @ np.linalg.svd(u)[0][:, 0]) ** 2
    a, b = sh(u, d), sh(Q @ u @ U, Q @ d @ D)
    rel.append(np.abs(np.log(b / a))[1:] / eps)
rel = np.array(rel)
print("the two small shares move by, in units of the weight (typical; nine in ten): t2 %.2f, %.2f; t1 %.2f, %.2f" % (np.median(rel[:, 0]), np.quantile(rel[:, 0], .9), np.median(rel[:, 1]), np.quantile(rel[:, 1], .9)))
say("the shares move by a factor of the order of the weight as well", np.quantile(rel, .9) < 5)
print("ALL:", ok)
sys.exit(0 if ok else 1)
