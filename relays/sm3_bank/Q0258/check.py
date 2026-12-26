"""sm3 (fam1-v1-unset-06): banking recomputation for Q0258 (P-589 (c)): four rows of the law map at the exact horoball
norms, from the card's written definitions, own code (norms.py beside this file).
python3 relays/sm3_bank/Q0258/check.py [--control]    the control moves c by 0.001 and gives the tie the wrong unit: exit 1
"""
import sys
import numpy as np
from norms import *

CONTROL = "--control" in sys.argv[1:]
rng = np.random.default_rng(258)
ok = True


def say(text, good):
    global ok
    ok = ok and bool(good)
    print("DECISIVE: %s: %s" % (text, bool(good)))


def info(*a):
    print("  ", *a, flush=True)


DC = 1e-3 if CONTROL else 0.0
LV = ("L2", "Lmax")


def tori(tau):
    T = follow(tau, DC)
    return T, {lv: Grid(T, T.levels[lv]) for lv in LV}, {lv: Grid(T, T.levels[lv], 20, 28) for lv in LV}


def spec(g, sector, a, b, S, shift=None):
    R, N = g.channels(*twists(sector, a, b))
    return masses(np.sqrt(N) * R, S)


# ------------------------------------------------ the horoball itself
sound, parts = True, {}
for tau in (0.35 + 2.75j, -0.45 + 3.05j, 3.5j, 3.1j, 1.6j, 0.5 + 2.4j):
    parts[tau] = tori(tau)
    T = parts[tau][0]
    fits = all((T.cell(T.levels[lv], 8, 8), T.fits)[1] for lv in LV)
    info("tau %s: c %.8f%+.1ei, beta %.9f, m %.9f, L_2 %.6f, L_max %.6f; traces real to %.0e, Re A(inf) - Re B(inf) %.0e, the horoball inside the cell %s"
         % (tau, T.c.real, T.c.imag, T.beta.real, T.m, T.levels["L2"], T.levels["Lmax"], T.left, abs(T.beta.real - T.beta2.real), fits))
    sound &= fits and abs(T.beta.real - T.beta2.real) < 1e-6
say("at the six tau the monodromy has one real line at infinity, and both horoballs lie inside the Dirichlet cell", sound)
# the norms by another way of summing: a plain grid over the parallelogram, the horoball left out by its own inequality
T, g, _ = parts[0.35 + 2.75j]
s, u = np.meshgrid((np.arange(500) + 0.5) / 500 - 0.5, (np.arange(1400) + 0.5) / 1400 - 0.5)
z = (s + u * T.tau).ravel()
z = z - np.round(z.real)
keep = np.ones(len(z), bool)
near = abs(z) < 0.95
keep[near] = -T.reW(z[near]) <= T.levels["Lmax"]
h = Grid.__new__(Grid)
h.__dict__.update(g["Lmax"].__dict__)
h.z, h.w = z[keep], np.full(keep.sum(), T.tau.imag / len(z))
h.E = np.exp(2j * PI * np.outer(h.z, h.n))
k = np.arange(-12, 12) + 0.5
h.iw = h.w / abs((np.exp(1j * PI * T.tau * k ** 2 + 1j * PI * (k - 0.5)) * np.exp(2j * PI * np.outer(h.z, k))).sum(axis=1)) ** 2
n1, n2 = h.channels(*twists("down", 3 / 13, 5 / 13))[1], g["Lmax"].channels(*twists("down", 3 / 13, 5 / 13))[1]
info("one line, norms by a plain grid over the parallelogram and by the cell:", np.round(n1, 4), np.round(n2, 4))
say("the norms agree with a plain sum over the parallelogram to 3 in 1000", np.allclose(n1, n2, rtol=3e-3))

# ------------------------------------------------ row 324
count, r2, r1, o5 = 0, {}, {}, 0.0
for tau in (0.35 + 2.75j, -0.45 + 3.05j):
    T, g, _ = parts[tau]
    SS = [higgs(tau, "S"), higgs(tau, "S~")]
    for N in [5, 10] + list(range(13, 31)):
        L = lines(N)
        count += len(L) if tau.real > 0 else 0
        for lv in LV:
            for j, kk in L:
                Rd, Nd = g[lv].channels(*twists("down", j / N, kk / N))
                Rl, Nl = g[lv].channels(*twists("lepton", j / N, kk / N))
                ud, ul = np.sqrt(Nd) * Rd, np.sqrt(Nl) * Rl
                for S in SS:
                    d, l = masses(ud, S), masses(ul, S)
                    assert min(d[0] / d[2], l[0] / l[2]) > 1e-12
                    r2.setdefault(N, []).append(np.log(l[1] / l[2] / (d[1] / d[2])))
                    r1.setdefault(N, []).append(np.log(d[0] / d[2] / (l[0] / l[2])))
o5 = max(abs(np.array(r2[5])).max(), abs(np.array(r1[5])).max())
say("3672 lines of exact order 5, 10 and 13 to 30, up to sign", count == 3672)
say("on order 5 both ratios are 1 to 1e-8", o5 < 1e-8)
three = np.sort(np.concatenate([r2[N] for N in r2 if N % 3 == 0]))
other = np.sort(np.concatenate([r2[N] for N in r2 if N % 3 and N != 5]))
t1, o1 = (np.concatenate([r1[N] for N in r1 if c(N)]) for c in (lambda N: N % 3 == 0, lambda N: N % 3 and N != 5))
GJ = np.log(3)
allv = np.concatenate([three, other])
gap = abs(np.searchsorted(three, allv, "right") / len(three) - np.searchsorted(other, allv, "right") / len(other)).max()
near3 = [100 * (abs(v - GJ) < 0.1).mean() for v in (three, other)]
above = [100 * (v > GJ).mean() for v in (three, other)]
info("log R2, with 3 | N and without: %d and %d values, medians %.4f and %.4f, within 0.1 of log 3 %.2f and %.2f %%, above it %.2f and %.2f %%, largest gap %.4f"
     % (len(three), len(other), np.median(three), np.median(other), *near3, *above, gap))
say("row 324: 9600 and 19680 values; medians 0.129 and 0.026; 5.0 and 4.0 % near log 3; 21.5 and 19.7 % above it; largest gap 0.066",
    (len(three), len(other)) == (9600, 19680) and abs(np.median(three) - 0.129) < 6e-4 and abs(np.median(other) - 0.026) < 6e-4
    and np.allclose(near3, [5.0, 4.0], atol=0.06) and np.allclose(above, [21.5, 19.7], atol=0.06) and abs(gap - 0.066) < 6e-4)
wid = {N: np.subtract(*np.percentile(r2[N], [95, 5])) for N in r2 if N != 5}
info("what row 324 says beside that: median log R1 %.4f with 3 | N, %.4f without; the middle nine tenths of log R2 are between %.2f and %.2f wide, by order"
     % (np.median(t1), np.median(o1), min(wid.values()), max(wid.values())))
by = {nm: {N: np.median(r[N]) for N in r if N != 5} for nm, r in (("R2", r2), ("R1", r1))}
info("medians by order, R2: " + ", ".join("%d %.2f" % q for q in by["R2"].items()))
info("medians by order, R1: " + ", ".join("%d %.2f" % q for q in by["R1"].items()))
for nm, r in (("R2", r2), ("R1", r1)):
    m3, m0 = ([by[nm][N] for N in by[nm] if (N % 3 == 0) == w3 and N != 10] for w3 in (True, False))
    # how far the pooled medians wander by chance: whole lines drawn again, eight readings kept together
    A, B = (np.concatenate([np.array(r[N]).reshape(2, 2, -1, 2).transpose(2, 0, 1, 3).reshape(-1, 8) for N in r if N != 5 and (N % 3 == 0) == w3]) for w3 in (True, False))
    boot = [np.median(A[rng.integers(len(A), size=len(A))]) - np.median(B[rng.integers(len(B), size=len(B))]) for _ in range(400)]
    info("log %s as B1729 has it, the mean of the medians by order from 13 on: %.3f with 3 | N, %.3f without, moved by %+.3f; pooled it moves by %+.3f, give or take %.3f"
         % (nm, np.mean(m3), np.mean(m0), np.mean(m3) - np.mean(m0), np.median(A) - np.median(B), np.std(boot)))
info("the whole range of log R2, by order: between %.2f and %.2f" % (min(np.ptp(r2[N]) for N in wid), max(np.ptp(r2[N]) for N in wid)))

# ------------------------------------------------ rows 313 and 316
def lowest(tau, N):
    T, _, g = parts[tau]
    return [min((m[0] / m[2] for lv in LV for j, kk in lines(N) for S in (higgs(tau), higgs(tau, "S~")) for m in [spec(g[lv], "lepton", j / N, kk / N, S)]), default=0),
            max((m[0] / m[2] for lv in LV for j, kk in lines(N) for S in (higgs(tau), higgs(tau, "S~")) for m in [spec(g[lv], "lepton", j / N, kk / N, S)]), default=0)]


e9 = lowest(3.5j, 9)
info("order 9 at 3.5i: %d lines, the lepton's m1/m3 from %.3e to %.3e" % (len(lines(9)), *e9))
say("row 313: on all 36 lines of order 9 at 3.5i the electron is above 1e-8", len(lines(9)) == 36 and e9[0] > 1e-8)
e12 = lowest(3.1j, 12)
info("order 12 at 3.1i: %d lines, m1/m3 at most %.1e" % (len(lines(12)), e12[1]))
say("row 316: on all 48 lines of order 12 at 3.1i the electron is nothing to 1e-12", len(lines(12)) == 48 and e12[1] < 1e-12)
lift = {(N, tau): lowest(tau, N)[0] for N in (8, 9, 10, 11) for tau in (3.1j, 3.5j)}
info("what row 316 says beside that, the least m1/m3 of the leptons:", "; ".join("order %d at %s %.2e" % (N, t, v) for (N, t), v in lift.items()))
LIFTED = min(lift.values()) > 1e-12

# ------------------------------------------------ row 315
tied = []
for j in range(6):
    for kk in range(6):
        p = ((-3 * j) % 6, (3 * kk) % 6)
        if p != (0, 0):
            tied.append((j / 6, kk / 6, {(3, 0): 2, (0, 3): 1, (3, 3): 3}[p]))
worst, untied = 0.0, 9.0
for tau in (1.6j, 0.5 + 2.4j):
    for a, b, p in tied:
        for sec in SECT:
            for lv in LV:
                R, N = parts[tau][2][lv].channels(*twists(sec, a, b))
                for q in (1, 2, 3):
                    m = masses(np.sqrt(N) * R, UNITS[q])
                    miss = max(m[0] / m[2], abs(m[1] / m[2] - 1))
                    if q == (p % 3 + 1 if CONTROL else p):
                        worst = max(worst, miss)
                    else:
                        untied = min(untied, miss)
info("27 points: %d; the tied unit misses 0 : 1 : 1 by at most %.1e; the untied units miss it by at least %.3e" % (len(tied), worst, untied))
say("row 315: at the 27 tied points, two tau, three sectors, 0 : 1 : 1 to 1e-10", len(tied) == 27 and worst < 1e-10)
sg = {min((round(6 * a), round(6 * b)), ((-round(6 * a)) % 6, (-round(6 * b)) % 6)) for a, b, _ in tied}
say("they are 15 lines up to sign", len(sg) == 15)

# ------------------------------------------------ the identities with norms by chance and a Higgs by chance
bad = [0.0, 0.0, 0.0]
for _ in range(40):
    tau = complex(rng.uniform(-0.5, 0.5), rng.uniform(0.9, 3.0))
    t2, t3, t4 = consts(tau)
    g = Grid.__new__(Grid)
    g.tau, g.n, g.d1 = tau, np.arange(-16, 17) / 2, PI * t2 * t3 * t4
    g.whole = np.abs(g.n - np.round(g.n)) < 0.1
    res = lambda sec, a, b: np.array([g.v(twists(sec, a, b)[0], True)[1][0] @ (e @ C) @ g.v(twists(sec, a, b)[1], True)[1][0] for C in UNITS]) / g.d1
    S = sum((rng.normal() + 1j * rng.normal()) * C for C in UNITS[1:])
    n = rng.uniform(0.2, 5, 4)
    j, kk = lines(5)[rng.integers(12)]
    x, y = masses(np.sqrt(n) * res("down", j / 5, kk / 5), S), masses(np.sqrt(n) * res("lepton", j / 5, kk / 5), S)
    bad[0] = max(bad[0], abs(x / y - 1).max())
    a, b, p = tied[rng.integers(27)]
    x = masses(np.sqrt(n) * res(list(SECT)[rng.integers(3)], a, b), UNITS[p])
    bad[1] = max(bad[1], x[0] / x[2], abs(x[1] / x[2] - 1))
    L = lines(12) if rng.integers(2) else lines(4)
    M = 12 if len(L) == 48 else 4
    j, kk = L[rng.integers(len(L))]
    r = res("lepton", j / M, kk / M)
    # the half turn exchanges the channels in the two pairs whose residues agree up to a phase: equal norms there
    c2 = (round(2 * 3 * 2 * j / M) % 2, round(2 * 3 * 2 * kk / M) % 2)
    unit = {(1, 0): 2, (0, 1): 1, (1, 1): 3}[c2]
    rest = [q for q in (1, 2, 3) if q != unit]
    pn = np.zeros(4)
    pn[0] = pn[unit] = n[0]
    pn[rest[0]] = pn[rest[1]] = n[1]
    x = masses(np.sqrt(pn) * r, S)
    bad[2] = max(bad[2], x[0] / x[2])
info("norms and Higgs by chance, tau by chance: order 5 %.1e, tied %.1e, orders 4 and 12 with equal norms in two pairs %.1e" % tuple(bad))
say("the three identities hold for norms, tau and a Higgs by chance", max(bad) < 1e-9)
# and the two pairs do have equal norms, for the true norms
pair = 0.0
for j, kk in lines(12):
    N = parts[3.1j][2]["Lmax"].channels(*twists("lepton", j / 12, kk / 12))[1]
    unit = {(1, 0): 2, (0, 1): 1, (1, 1): 3}[(j % 2, kk % 2)]
    rest = [q for q in (1, 2, 3) if q != unit]
    if min(N) > 0:
        pair = max(pair, abs(N[0] / N[unit] - 1), abs(N[rest[0]] / N[rest[1]] - 1))
say("on order 12 the norms are equal in the two pairs", pair < 1e-10)
info("the clauses of the rows that the card does not name: lifted on orders 8 to 11 at these two tau: %s; the untied units not 0 : 1 : 1: %s" % (LIFTED, untied > 1e-6))
print("ALL:", ok)
sys.exit(0 if ok else 1)
