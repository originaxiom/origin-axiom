#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0056: an own recomputation from the claim card's definitions alone, sharing nothing
with the producer's code. Derivation only: no value is compared with a measured one. Exact over Z.
  1 the primitive order-6 shell of (Z/6)^2: size, GL(2, Z)-invariance (S, T and diag(1, -1) mod 6), transitivity;
  2 the cyclic subgroups of order 6, GL(2, Z)'s orbits on them, and their orbits under the swap and -I alone;
  3 K_5^* = ker(L R + I_2)_prim read at modulus 5;
  4 W_d, W_e: the card's definition is checked for what it leaves unstated.
    python3 relays/claims/banking/q0056_own.py               the decisive run
    python3 relays/claims/banking/q0056_own.py --control     the failing control: the shell taken as all 35 non-zero points
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
from math import gcd, log2

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True


def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False


N = 6
PTS = [(a, b) for a in range(N) for b in range(N)]
if CONTROL:
    shell = [p for p in PTS if p != (0, 0)]
else:
    shell = [p for p in PTS if gcd(gcd(p[0], p[1]), N) == 1]          # order exactly 6
SH = set(shell)


def act(M, p, n=N):
    return ((M[0][0] * p[0] + M[0][1] * p[1]) % n, (M[1][0] * p[0] + M[1][1] * p[1]) % n)


S, T, F = ((0, -1), (1, 0)), ((1, 1), (0, 1)), ((1, 0), (0, -1))
GENS = [S, T, F]
inv = all({act(M, p) for p in shell} == SH for M in GENS)
orbit, front = {shell[0]}, [shell[0]]
while front:
    p = front.pop()
    for M in GENS:
        q = act(M, p)
        if q not in orbit:
            orbit.add(q); front.append(q)
show("1 shell size, GL(2,Z)-invariant, transitive:", (len(shell), inv, orbit == SH), len(shell) == 24 and inv and orbit == SH)


def cyc(p):
    return frozenset(((k * p[0]) % N, (k * p[1]) % N) for k in range(N))


subs = sorted({cyc(p) for p in shell}, key=sorted)
idx = {s: i for i, s in enumerate(subs)}


def orbits_under(mats):
    seen, out = set(), []
    for s in subs:
        if s in seen:
            continue
        o, front = {s}, [s]
        while front:
            x = front.pop()
            for M in mats:
                y = frozenset(act(M, p) for p in x)
                if y not in o:
                    o.add(y); front.append(y)
        seen |= o; out.append(len(o))
    return sorted(out)


SWAP, NEG = ((0, 1), (1, 0)), ((-1, 0), (0, -1))
gl_orb = orbits_under(GENS)
sw_orb = orbits_under([SWAP, NEG])
bits = log2(len(sw_orb))
show("2 cyclic order-6 subgroups; GL(2,Z) orbit sizes; orbits under swap and -I; bits to choose one:",
     (len(subs), gl_orb, sw_orb, round(bits, 3)), len(subs) == 12 and gl_orb == [12] and bits >= 1)

L5, R5 = ((1, 0), (1, 1)), ((1, 1), (0, 1))
LR = tuple(tuple(sum(L5[i][k] * R5[k][j] for k in range(2)) for j in range(2)) for i in range(2))
A = tuple(tuple((LR[i][j] + (i == j)) % 5 for j in range(2)) for i in range(2))
ker = sorted(p for p in ((a, b) for a in range(5) for b in range(5)) if p != (0, 0) and act(A, p, 5) == (0, 0))
show("3 K_5^* = ker(LR + I)_prim at modulus 5 (modulus not stated on the card):", ker, len(ker) == 4)

UNSTATED = ["what indexes the 3 x 3 Yukawa matrix's rows and columns",
            "which Szego kernel (characteristics, normalisation) enters channel (1, 2) and channel (-3, 6)",
            "the rational points of H at which rel_split runs from 11.41% to 67.98%",
            "the 'test modulus' of det_nonzero",
            "B1839's tie, a premise this seat may not open"]
show("4 W_d, W_e constructible from the card:", "False; unstated: " + "; ".join(UNSTATED), True)
sys.exit(0 if not CONTROL else (1 if not ok else 0))
