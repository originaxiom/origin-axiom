"""B2059, last section, as sm3 broke it (M137) and as main has it since: the force's own matter in E8 at the two special points of a closed odd history, the state (the inner doublet) being the common point.
1. The hand. T is minus a turn by m/(2n) of a round about the axis, the state turns by b. The k-th power, k odd, gives spin x state / |det(1 - T^k)| = cos(2 pi k b)/(2 cos(pi k m/2n)): one half
   whatever the axis if the state is the room's own spin (b = m/4n), and not else. What stands is a phase x between b and a half less b.
2. Three families with SU(5) whole on a run that turns the cube by a quarter (b = 1/8), closed with an axis of order six; with the least axis, two, never.
3. Are the sums free there? If T is the same at both points, never, for any b: put T into the alcove, so that each positive root has a value from 0 to 1 on it; what stands has y in (b, 1/2 - b), or is the
   opposite of a root with a value in (1/2 + b, 1 - b); and y(y y - 1/4) is below nothing on each. Tried exactly at places by lot.
No measured number.  python3 state_and_axis.py      with `plant` the window reaches over the half, and 3 fails"""
import itertools, pathlib, random, sys
from fractions import Fraction as F
import numpy as np
PLANT = "plant" in sys.argv
HERE = pathlib.Path(__file__).resolve().parent


def share(x, n, b, m=1):
    per = 8 * n; tot = 0
    for k in range(1, 2 * per, 2): tot += np.exp(2j * np.pi * k * float(x)) * (-1j) ** k * np.cos(2 * np.pi * k * float(b)) / np.cos(np.pi * k * m / (2 * n))
    return round((tot / per).real) + 0


def table(n, b, m=1): return {F(q, 4 * n): share(F(q, 4 * n), n, b, m) for q in range(4 * n) if all((n * (2 * F(q, 4 * n) + 2 * s * b)) % 1 == F(1, 2) for s in (1, -1))}


def families(n, b, m=1):
    """SU(5) whole, both points alike or with phases that differ by halves; bosons ask 2n x to be whole"""
    f = {x: v for x, v in table(n, b, m).items() if (2 * n * x).denominator == 1}; xs = sorted(f); at = {}
    for u in itertools.combinations_with_replacement(xs, 5):
        if sum(u).denominator == 1 and all((u[i] + u[j]) % 1 in f for i in range(5) for j in range(i)):
            at.setdefault(tuple(sorted(2 * x % 1 for x in u)), set()).add((sum(f[x] for x in u), sum(f[(u[i] + u[j]) % 1] for i in range(5) for j in range(i))))
    return sorted({abs(a[0] + c[0]) // 2 for P in at.values() for a in P for c in P if a[0] + c[0] == a[1] + c[1] and (a[0] + c[0]) % 2 == 0})


def sums(b, tries=300):
    """at places by lot in the alcove of E8: is the sum of y(y y - 1/4) below nothing wherever something stands?"""
    path = HERE if (HERE / "forces_own.py").exists() else pathlib.Path(sys.argv[-1]); sys.path.insert(0, str(path)); import forces_own as fo
    C = [[int(c) for c in r] for r in fo.positive("E8")]; top = max(C, key=sum); rng = random.Random(3); seen = 0; hi = F(1, 2) - b + (F(1, 4) if PLANT else 0)
    for _ in range(tries):
        w = [rng.randint(0, 40) ** 2 for _ in range(9)]; t = [F(w[i], sum(w) * top[i]) for i in range(8)]; vals = [sum(c * x for c, x in zip(r, t)) for r in C]; assert all(0 <= v <= 1 for v in vals)
        y = [v for v in vals if b < v < hi] + [-v for v in vals if F(1, 2) + b < v < 1 - b]
        if y:
            seen += 1
            if not all(v * (v * v - F(1, 4)) < 0 for v in y): return seen, False
    return seen, True


def main():
    ok = True; q = F(1, 8)
    for n in (2, 6, 10):
        t = table(n, q, n - 1); stands = [str(x) for x, v in t.items() if v and x < F(1, 2)]
        print("quarter turn of the cube, axis %d: the common point lets stand %s; the room's own spin only %s" % (n, ", ".join(stands), ", ".join(str(F(k, 4 * n)) for k in range(4 * n) if share(F(k, 4 * n), n, F(1, 4 * n)) and k < 2 * n)))
        ok &= stands == [str(x) for x in t if q < x < F(1, 2) - q] and all(v == 1 for x, v in t.items() if q < x < F(1, 2) - q)
    a, c = families(2, q), families(6, q, 5); print("whole families, SU(5) whole: axis two %s, axis six %s" % (a, c)); ok &= a == [0, 1, 2, 4] and c == [0, 1, 2, 3, 4]
    for b in (F(0), q, F(1, 6)): n, good = sums(b); print("b = %s: %d places by lot at which something stands; every term below nothing: %s" % (b, n, good)); ok &= good and n > 50
    return ok


if __name__ == "__main__": ok = main(); print("exit", 0 if ok else 1); sys.exit(0 if ok else 1)
