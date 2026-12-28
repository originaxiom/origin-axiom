"""M96: is the place of the step's L with a bending's L empty, and what fills it (EXPECT_M96).  Tables at random, no measured number.
python3 a_sign_is_left.py [--control]      the control gives the own weights an entry that joins a size with a bending"""
import sys
from itertools import product
import numpy as np

CONTROL = "--control" in sys.argv[1:]
rng = np.random.default_rng(96)
ok = True


def say(t, good):
    global ok
    ok &= bool(good)
    print(("holds   " if good else "FAILS   ")+t)


# ---------------------------------------- the breakings: (count of leptons by, charge by); n of each, less those undone
kinds = {"M1": (2, 2), "M3": (2, -2), "a sheet": (0, -4)}
if CONTROL:
    kinds["a size with a bending"] = (2, 0)
B = 12
reach = set()
for n in product(range(-B, B+1), repeat=len(kinds)):
    reach.add(tuple(sum(k*v[i] for k, v in zip(n, kinds.values())) for i in (0, 1)))
want = {"step's L with step's L": (2, 2), "bending's L with bending's L": (2, -2), "step's L with a bending's L": (2, 0),
        "a bending's L into the step's L": (0, 2), "third of d, e, u (3/2 with 3/2)": (0, -2)}
for k, v in want.items():
    print(f"   {k}: {'can be made' if v in reach else 'cannot be made'}")
say("no product of the breakings, sheets with them, joins the step's L with a bending's, or turns one into the other",
    want["step's L with a bending's L"] not in reach and want["a bending's L into the step's L"] not in reach)
say("the charge less the count of leptons is kept by fours", all((r-l) % 4 == 0 for l, r in reach))

# ---------------------------------------- whole tables with heavy waves: every entry that the charge allows is drawn, so whatever goes round is in it
cn = lambda *s: (rng.normal(size=s)+1j*rng.normal(size=s))/np.sqrt(2)


def turning(X=.01, ratio=1., extra=0., heavy=4, alike=False):
    """share of the heaviest e-kind's L that is not on one neutral state alone; the L are step, bending, bending, then heavy ones"""
    la = np.array([1, -1, -1]+[1, -1]*(heavy//2))          # labels of L and of N alike: size, bending, bending, ...
    n = len(la)
    allowed = la[:, None] != la[None]
    e = np.where(allowed, X*cn(n, n), 0)
    d = np.where(allowed, X*cn(n, n), 0)
    e[0, 1:3], d[0, 1:3] = cn(2), cn(2)                     # the row that is there at once; the corner by X
    M = np.zeros((n, n), complex)
    for s, w in ((1, 1.), (-1, ratio)):
        i = np.where(la == s)[0]
        a = cn(len(i), len(i))*.3+np.eye(len(i))
        M[np.ix_(i, i)] = w*(a+a.T)/2
    if CONTROL:
        M[0, 1] = M[1, 0] = .3
    m = -(d @ np.linalg.inv(M) @ d.T)
    # heavy L are taken out: they mix with the light ones by terms that keep the label
    mix = np.where((la[:, None] == la[None]) & ((np.arange(n)[:, None] < 3) != (np.arange(n)[None] < 3)), .2*cn(n, n), 0)
    S = (np.eye(n)+mix)[:3]
    m, e3 = S @ m @ S.T, (S @ e)[:, :]
    if extra:
        t = np.abs(m).max()*extra
        k = cn(3, 3)*t
        m = m+(k+k.T)/2
    U = np.linalg.svd(e3)[0]
    w, V = np.linalg.eigh(m @ m.conj().T)
    row = np.abs(U.conj().T @ V)**2                         # e-kinds against neutral states
    off = 1-row.max(1)
    return off[0], np.abs(U[0, 0])**2, off.min()


z = np.array([turning(X=x, ratio=r) for x in (.003, .03) for r in (1e-3, 1, 1e3) for _ in range(300)])
print("   heaviest e-kind's L off its own neutral state, largest of 1800 tables with heavy waves: %.0e" % z[:, 0].max())
say("the place stays empty with heavy waves, unlike own weights and a stronger force", z[:, 0].max() < 1e-6)
z = np.array([turning(X=1.) for _ in range(2000)])
print("   with X = 1 the heaviest e-kind is the step's in %.0f of a hundred tables, and else it is turned (largest %.2f); one of the three e-kinds stands alone in all: largest %.0e" % (100*(z[:, 1] > .5).mean(), z[:, 0].max(), z[:, 2].max()))
say("that one e-kind stands alone is exact; that it is the heaviest is not", z[:, 2].max() < 1e-6 and z[:, 0].max() > .1)

print("3. the law's own term with two L's, t beside the largest entry of the neutral table:")
mid = []
for t in (1e-3, 1e-2, .1, .3, 1.):
    v = np.array([turning(X=.03, extra=t)[0] for _ in range(1500)])
    mid.append(np.median(v))
    print(f"   t = {t:g}: turned by {mid[-1]:.4f} in the middle, nine in ten below {np.quantile(v, .9):.3f}")
say("it turns the heaviest e-kind as soon as it is like the rest", mid[0] < 1e-4 and mid[-1] > .1 and all(a < b for a, b in zip(mid, mid[1:])))


# ---------------------------------------- powers of the shortest length a, size R; seven directions: matter 3, what gives mass 5/2
F, H = 3, 2.5
need = lambda fields: fields-7                              # the number before a term goes as a to this
y, k2, four = need(2*F+H), need(2*F+2*H), need(4*F)
print("powers of the shortest length before the terms: matter twice with a letter %.1f, two L's with two letters %.0f, matter four times %.0f" % (y, k2, four))
print("   in four directions: the neutral ones give a^(%.0f)/(R^3 M), the law's own term a^%.0f/R^3: the second over the first is M a" % (2*y, k2))
say("the law's own term beside what the neutral ones give: once M times a", 2*y == 3 and k2-2*y == 1)
say("matter four times goes as the fifth power of a over R", four == 5)

# a label with four matters: can one label 1/2 turn into 3/2 with nothing else changed?
spins = lambda a, b: set(np.arange(abs(a-b), a+b+1))
say("matter four times may turn one label: (1/2 1/2) and (1/2 3/2) have a spin in common", bool(spins(.5, .5) & spins(.5, 1.5)))
sys.exit(0 if ok else 1)
