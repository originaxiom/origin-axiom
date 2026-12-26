"""Can what gives mass choose between forward and backward? Own code. Part 1 exact modulo a prime; parts 2 to 4 floating numbers, by descent.
python3 relays/sm3_bank/thoughts/can_it_choose.py [--control]   (the control asks of three kinds and two families what is proved for two kinds and three: exit 1)"""
import itertools, random, sys
import numpy as np
from scipy.optimize import minimize

CONTROL = "--control" in sys.argv[1:]
P = 2 ** 31 - 1
ok = True


def say(name, good, note=""):
    global ok
    if __name__ != "__main__":
        return
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


# ---------------------------------------------------------------- 1. exact
rng = random.Random(8)
TEN = ["a", "b", "aa", "ab", "bb", "aaa", "aab", "abb", "bbb", "aabb"]


def mul(A, B):
    return [[sum(x * y for x, y in zip(r, c)) % P for c in zip(*B)] for r in A]


def grad(w, m, n):
    """the change of tr w with every entry of the matrices, as one row"""
    out = {k: [[0] * n for _ in range(n)] for k in m}
    for i, c in enumerate(w):
        M = [[int(x == y) for y in range(n)] for x in range(n)]
        for d in w[i + 1:] + w[:i]:
            M = mul(M, m[d])
        for x in range(n):
            for y in range(n):
                out[c][y][x] = (out[c][y][x] + M[x][y]) % P
    return [v for k in sorted(m) for r in out[k] for v in r]


def rank(rows):
    M, r = [list(x) for x in rows], 0
    for c in range(len(M[0])):
        p = next((j for j in range(r, len(M)) if M[j][c]), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        k = pow(M[r][c], P - 2, P)
        M[r] = [x * k % P for x in M[r]]
        for j in range(len(M)):
            if j != r and M[j][c]:
                f = M[j][c]
                M[j] = [(x - f * y) % P for x, y in zip(M[j], M[r])]
        r += 1
        if r == len(M):
            break
    return r


rnd = lambda n: [[rng.randrange(P) for _ in range(n)] for _ in range(n)]
symm = lambda A: [[(x + y) % P for x, y in zip(r, c)] for r, c in zip(A, zip(*A))]
gen = {"a": rnd(3), "b": rnd(3)}
mir = {k: symm(v) for k, v in gen.items()}
add = lambda *R: [sum(x) % P for x in zip(*R)]
print("1. The ten numbers, for three families and two kinds of mass")
r1, r2 = rank([grad(w, gen, 3) for w in TEN]), rank([grad(w, mir, 3) for w in TEN])
say("good coordinates where the state is not its own mirror, and one short where it is", (r1, r2) == (10, 9), "%d and %d" % (r1, r2))
odd = add(grad("aababb", gen, 3), [(-x) % P for x in grad("bbabaa", gen, 3)])
say("J is no eleventh direction there: ten numbers and a sign are all", rank([grad(w, gen, 3) for w in TEN] + [odd]) == 10)
g2 = add(grad("abab", gen, 3), grad("aabb", gen, 3), grad("aabb", gen, 3))
say("tr abab + 2 tr aabb is made of the first nine", rank([grad(w, gen, 3) for w in TEN[:9]] + [g2]) == 9)
say("tr aabb is not", rank([grad(w, gen, 3) for w in TEN[:9]] + [grad("aabb", gen, 3)]) == 10)
g4 = {k: rnd(4) for k in "ab"}
say("for four families abab and aabb are two different numbers", rank([grad(w, g4, 4) for w in TEN + ["abab", "aaaa", "bbbb", "aaab", "abbb"]]) == 15)


# ---------------------------------------------------------------- 2. random laws of degree four
def words(kinds, deg):
    """rings of letters up to turning round and reading backwards"""
    out = []
    for w in itertools.product(kinds, repeat=deg):
        w = "".join(w)
        ring = [w[i:] + w[:i] for i in range(deg)] + [w[::-1][i:] + w[::-1][:i] for i in range(deg)]
        if w == min(ring):
            out.append(w)
    return out


class Law:
    def __init__(self, n, kinds, rs, hears=0.0):
        self.n, self.kinds = n, kinds
        self.w = {d: words(kinds, d) for d in (1, 2, 3, 4)}
        self.all = [w for d in self.w for w in self.w[d]]
        self.terms = []
        for part in ((1,), (2,), (1, 1), (3,), (1, 2), (4,), (1, 3), (2, 2)):
            for combo in itertools.product(*[self.w[d] for d in part]):
                self.terms.append((rs.normal() * (3.0 if sum(part) == 2 else 1.0), combo))
        for p, q in itertools.combinations(kinds, 2):    # push the kinds apart: minus the size of what does not commute
            push = rs.uniform(4, 12)
            self.terms += [(-push, (p + p + q + q,)), (push, (p + q + p + q,))]
        self.terms += [(-rs.uniform(4, 10), (k + k,)) for k in kinds]
        self.c = 0.0
        self.hears = hears
        # large enough to hold the state in: the worst direction of the part of degree four, by descent
        every, self.terms, self.hears = self.terms, [t for t in self.terms if sum(map(len, t[1])) == 4], 0.0
        worst, k = 0.0, len(kinds) * n * n

        def ratio(x):
            v, g = self.fun(x)
            m = self.mats(x)
            z = self.size(x)
            gs = np.concatenate([((lambda H: ((H + H.T) / 2).real - ((H - H.T) / 2).imag)((2 * m[q]).T)).ravel() for q in kinds])
            return v / z ** 2, g / z ** 2 - 2 * v * gs / z ** 3
        for _ in range(20):
            x = rs.normal(size=k)
            worst = min(worst, minimize(ratio, x / np.linalg.norm(x), jac=True, method="BFGS", options={"gtol": 1e-6, "maxiter": 400}).fun)
        self.terms, self.hears = every, hears
        self.c = abs(worst) + rs.uniform(0.5, 1.5)

    def mats(self, x):
        n, out = self.n, {}
        for i, k in enumerate(self.kinds):
            r = x[i * n * n:(i + 1) * n * n].reshape(n, n)
            s, t = (r + r.T) / 2, (r - r.T) / 2
            out[k] = s + 1j * t
        return out

    def size(self, x):
        return sum(np.trace(m @ m).real for m in self.mats(x).values())

    def tr(self, m, w):
        M = m[w[0]]
        for c in w[1:]:
            M = M @ m[c]
        return np.trace(M)

    def quartic(self, x):
        m = self.mats(x)
        v = {w: self.tr(m, w).real for w in self.all}
        return sum(c * np.prod([v[w] for w in t]) for c, t in self.terms if sum(map(len, t)) == 4)

    def fun(self, x):
        n, m = self.n, self.mats(x)
        v, g = {}, {}
        val, d = 0.0, {w: 0.0 for w in self.all}
        for w in self.all:
            v[w] = self.tr(m, w).real
        for c, t in self.terms:
            val += c * np.prod([v[w] for w in t])
            for i, w in enumerate(t):
                d[w] += c * np.prod([v[u] for j, u in enumerate(t) if j != i])
        G = {k: np.zeros((n, n), complex) for k in self.kinds}
        for w in self.all:
            for i, k in enumerate(w):
                M = np.eye(n, dtype=complex)
                for c in w[i + 1:] + w[:i]:
                    M = M @ m[c]
                G[k] += d[w] * M
        s = self.size(x)
        val += self.c * s * s
        for k in self.kinds:
            G[k] = (G[k] + G[k].conj().T) / 2 + 4 * self.c * s * m[k]
        if self.hears:
            w = "aababb" if len(self.kinds) == 2 else "abc"
            val += self.hears * self.tr(m, w).imag
            for i, k in enumerate(w):
                M = np.eye(n, dtype=complex)
                for c in w[i + 1:] + w[:i]:
                    M = M @ m[c]
                G[k] += self.hears * (M - M.conj().T) / 2j
        # d/dr of tr(G dm): dm = sym + i anti
        out = []
        for k in self.kinds:
            H = G[k].T
            S, A = (H + H.T) / 2, (H - H.T) / 2
            out.append((S.real - A.imag).ravel())
        return val, np.concatenate(out)

    def raw(self, x):
        """the greatest difference of a word and its reverse, as it stands"""
        m = self.mats(x)
        test = ["abc", "aabac", "aabbc", "aabcb"] if len(self.kinds) == 3 else ["aababb", "aaababb", "aababbb", "aabbab"]
        return max(abs(self.tr(m, w).imag) for w in test)

    def arrow(self, x):
        """how far the state is from its mirror: the greatest difference of a word and its reverse, sizes put to one"""
        m = self.mats(x)
        m = {k: v - np.trace(v) / self.n * np.eye(self.n) for k, v in m.items()}
        m = {k: v / max(np.linalg.norm(v), 1e-9) * (np.linalg.norm(v) > 1e-5) for k, v in m.items()}
        test = ["aababb"] if len(self.kinds) == 2 else ["abc", "aabac", "aabbc"]
        if len(self.kinds) == 2 and self.n > 3:
            test += ["aabaabb"[:6], "aaabab" + "b", "aabbab", "aaabbab"]
        return max(abs(self.tr(m, w).imag) for w in test)


def polish(law, x):
    """Newton's steps on the slope, leaving out what does not change the law; until the slope is at the last digits"""
    for _ in range(40):
        g = law.fun(x)[1]
        if np.linalg.norm(g) < 1e-13 * (1 + law.c):
            break
        k = len(x)
        h = 1e-5
        H = np.array([(law.fun(x + h * e)[1] - law.fun(x - h * e)[1]) / (2 * h) for e in np.eye(k)])
        w, U = np.linalg.eigh((H + H.T) / 2)
        keep = abs(w) > 1e-7 * abs(w).max()
        step = U[:, keep] @ ((U[:, keep].T @ g) / w[keep])
        x = x - step * min(1.0, 0.3 / (1e-12 + np.linalg.norm(step)))
    return x


def lowest(law, rs, starts):
    best = None
    for _ in range(starts):
        x = rs.normal(size=len(law.kinds) * law.n ** 2) * 0.3
        r = minimize(law.fun, x, jac=True, method="BFGS", options={"gtol": 1e-7, "maxiter": 1500})
        if np.isfinite(r.fun) and (best is None or r.fun < best[0]):
            best = (r.fun, r.x)
    x = polish(law, best[1])
    return x if law.fun(x)[0] <= best[0] + 1e-9 else best[1]


def case(job):
    n, kinds, laws, starts, seed, hears = job
    rs = np.random.default_rng(seed)
    out = []
    for _ in range(laws):
        law = Law(n, kinds, rs, hears)
        x = lowest(law, rs, starts)
        if np.linalg.norm(x) > 50:                   # a law without a floor: its worst direction was missed
            continue
        m = law.mats(x)
        t = {k: v - np.trace(v) / n * np.eye(n) for k, v in m.items()}
        comm = max(np.linalg.norm(t[p] @ t[q] - t[q] @ t[p]) for p, q in itertools.combinations(kinds, 2))
        out.append((comm, law.raw(x), np.linalg.norm(law.fun(x)[1]) / (1 + law.c)))
    return job, out


rs = np.random.default_rng(5)
L0 = Law(3, "ab", rs)
x0 = rs.normal(size=18)
v0, g0 = L0.fun(x0)
num = np.array([(L0.fun(x0 + 1e-6 * e)[0] - L0.fun(x0 - 1e-6 * e)[0]) / 2e-6 for e in np.eye(18)])
assert np.allclose(num, g0, rtol=1e-4, atol=1e-3 * abs(g0).max())
JOBS = [(3, "ab", 40, 4, 11), (3, "ab", 40, 4, 12), (4, "ab", 40, 4, 13), (5, "ab", 25, 4, 14), (2, "abc", 40, 4, 15), (3, "abc", 25, 4, 16)]
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    print("2. Laws of degree four that push the masses apart, the same for a state and its mirror; is the least state its own mirror?")
    with ProcessPoolExecutor(4) as ex:
        res = {}
        for job, out in ex.map(case, [j + (0.0,) for j in JOBS]):
            res.setdefault((job[0], len(job[1])), []).extend(out)
    got = {}
    for (n, k), out in res.items():
        apart = [o for o in out if o[0] > 1e-3]
        broken = [o for o in apart if o[1] > 1e-6]
        got[n, k] = len(broken)
        print("   %d families, %d kinds of mass: %d laws; the masses do not go together in %d; in %d of these the mirror is broken (greatest %.1e, greatest slope left %.0e)" % (n, k, len(out), len(apart), len(broken), max([o[1] for o in apart] or [0]), max(o[2] for o in out)))
    ask = (2, 3) if CONTROL else (3, 2)
    say("three families, two kinds: never, as proved", got[ask] == 0 and any(o[0] > 1e-3 for o in res[ask]))

    # ---------------------------------------------------------------- 3. degree eight
    print("3. A law of degree eight: the sum of (each of the ten less a value) squared, the values those of one state that is not its own mirror")


    def ten(x):
        m = L0.mats(x)
        return np.array([L0.tr(m, w).real for w in TEN])


    hit = []
    for _ in range(5):
        x1 = rs.normal(size=18) * 0.7
        aim = ten(x1)
        f = lambda x: float(np.sum((ten(x) - aim) ** 2))
        r = min((minimize(f, rs.normal(size=18) * 0.7, method="BFGS", options={"gtol": 1e-10, "maxiter": 3000}) for _ in range(6)), key=lambda q: q.fun)
        hit.append((r.fun < 1e-8, L0.arrow(r.x) > 1e-4, abs(L0.arrow(r.x) - L0.arrow(x1)) < 1e-3))
    say("its least states are that state and its mirror, and the mirror is broken", all(all(h) for h in hit))
    print("ALL AS SAID" if ok else "SOMETHING IS NOT AS SAID")
    sys.exit(0 if ok else 1)
