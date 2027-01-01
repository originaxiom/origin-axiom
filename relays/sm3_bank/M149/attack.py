#!/usr/bin/env python3
"""M149: the attacks A to G on the physical seat's ANSWER.md @ e7c3d823b, by my own programs of this morning.
   python3 attack.py            all
   python3 attack.py --control  D with the second history's way in turned round; must fail (exit 1)"""
import sys, os, math, cmath, itertools
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'thoughts'))
from what_a_meeting_keeps import I, mul, det, inv, conj, word, ends, cross, meetings, rows, ends_mult, along, reduce, where, name, move

def group(out):
    by = {}
    for C, (z, m) in out.items(): by.setdefault(m, []).append((C, z))
    return by
def histories(sizes=(1, 3, 5)):
    hs = []
    for n in sizes:
        for ds in itertools.product(range(1, 7), repeat=n):
            if sum(ds) <= 6 and ds == min(ds[i:] + ds[:i] for i in range(n)) and not any(ds == ds[:k] * (n // k) for k in range(1, n) if n % k == 0): hs.append(ds)
    return hs
def pairs(hs):
    for p, q in itertools.combinations(hs, 2):
        if not any(q[::-1][i:] + q[::-1][:i] == p for i in range(len(q))): yield p, q
def lines(ms, n):
    """rows mod n kept by every m up to a sign of its own, themselves counted up to sign"""
    c = 0
    for v in itertools.product(range(n), repeat=2):
        if v == (0, 0): continue
        ok = all(any(all((v[0] * m[0][j] + v[1] * m[1][j] - s * v[j]) % n == 0 for j in (0, 1)) for s in (1, -1)) for m in ms); c += ok
    return c // (2 if n > 2 else 1)
def at(m, s):
    """the point of the line of m at the place s along it"""
    p, q = ends(m)
    for w in (1j * math.exp(s), -1j * math.exp(s)):
        z = (q - p * w) / (1 - w)
        if z.imag > 0: return z
def room(z):
    """the move that brings z into the room 0 < x < 1/2, |z| > 1, up to sign"""
    g = I
    for _ in range(1000):
        n = round(z.real); g = mul(((1, -n), (0, 1)), g); z -= n
        if z.real < 0: g = mul(((-1, 0), (0, 1)), g); z = -z.conjugate()
        if abs(z) < 1: g = mul(((0, 1), (1, 0)), g); z = 1 / z.conjugate()
        else: break
    return max(g, tuple(tuple(-x for x in r) for r in g))
def together(A, C, z, turned=False, out=False):
    """do both come to z through one and the same room? (out: do both leave into one room?)"""
    ans = set()
    for e in (1e-5, 3e-6):
        d = e if out else -e
        ans.add(room(at(A, along(A, z) + d)) == room(at(C, along(C, z) + (-d if turned else d))))
    assert len(ans) == 1; return ans.pop()
def stay(A, N=3000):
    """the rooms one turn of A goes through: the return as read in the room's own two shortest records -> share of the time"""
    L = math.log(abs(ends_mult(A))); c = Counter(); x = 0.1234567
    for k in range(N): c[conj(room(at(A, x + L * (k + .5) / N)), A)] += 1 / N
    return c
def turns(ds):
    s = []; side = 0
    for d in ds * (1 if len(ds) % 2 == 0 else 2): s += [side] * d; side ^= 1
    return s
def phases(t, ds): return [t] if len(ds) % 2 else [t, [1 - u for u in t]]      # an even history has two beginnings, an odd one is run twice
def raw(a, b):
    """the occurrences a W b facing b W a, both readings of the second history; number by length of W, for each reading"""
    x0 = turns(a); res = []
    for y in (turns(b), [1 - t for t in reversed(turns(b))]):
        c = Counter()
        for x, y, i, j in [(X, Y, i, j) for X in phases(x0, a) for Y in phases(y, b) for i in range(len(X)) for j in range(len(Y))]:
                if x[i] == y[j]: continue
                k = 1
                while x[(i + k) % len(x)] == y[(j + k) % len(y)] and k < 4 * len(x) * len(y): k += 1
                if k < 4 * len(x) * len(y) and x[(i + k) % len(x)] != x[i]: c[k - 1] += 1
        res.append(c)
    return res

def main(control):
    bad = 0; a, b = (3,), (1, 3, 2); A, B = word(a), word(b); out = meetings(A, B); hs = histories(); ps = list(pairs(hs))
    print('A. Same two positions, different number of shared fixed rows')
    allm = {p: group(meetings(word(p[0]), word(p[1]))) for p in ps}; npos = sum(len(g) for g in allm.values())
    print(f'   {len(hs)} histories, {len(ps)} pairs, {npos} pairs of positions, {sum(len(l) for g in allm.values() for l in g.values())} placements')
    union = set()
    for n in (2, 3, 5, 7):
        c = Counter(); q = set()
        for p, g in allm.items():
            for m, l in g.items():
                if len({rows((word(p[0]), C), n) for C, z in l}) > 1: union.add((p, m)); c[where(reduce(l[0][1]))] += 1; q.add(p)
        print(f'   mod {n}: {sum(c.values())} of {npos} {dict(c)}, in {len(q)} pairs of histories')
    print(f'   mod 2, 3, 5 or 7 taken together: {len(union)}'); bad += len(union) != 10
    k = n = 0
    for p, g in allm.items():
        for l in g.values():
            if where(reduce(l[0][1])) == 'in a corner':
                n += 1; k += all(sum(abs(sum(sorted(ends(C))) - sum(sorted(ends(D)))) + abs(max(ends(C)) - max(ends(D))) < 1e-7 for D, _ in l) == 2 for C, _ in l)
    print(f'   at the square: {k} of {n} positions have two lines, each gone both ways (4 placements)')
    print('\nB. Rows up to sign: kept, or turned over (mod 3)')
    f = lambda C: (rows((A, C), 3), lines((A, C), 3))
    print('   small case, (shared rows left alone, shared lines) -> placements:', dict(sorted(Counter(f(C) for C in out).items())))
    for l in group(out).values():
        if len(l) > 1: print('   a doubled position:', [(f(C), 'trace test', 2 * sum(mul(A, C)[i][i] for i in (0, 1)) - 36) for C, z in l])
    c = sum(len({lines((word(p[0]), C), 3) for C, z in l}) > 1 for p, g in allm.items() for l in g.values()); print(f'   positions where the number of shared lines changes: {c} of {npos}')
    c = [rows((A, tuple(tuple(-x for x in r) for r in C)), 3) for C in out]; print('   the same placements with the second return taken with the other sign:', dict(Counter(c)))
    print('\nC. An odd history run twice, as the count of crossings takes it')
    print('   small case, shared fixed rows mod 3:', dict(Counter(rows((mul(A, A), mul(C, C)), 3) for C in out)), '(all there are: 8)')
    for n in (3, 5):
        full = [h for h in hs if rows((mul(word(h), word(h)),), n) == n * n - 1]
        ch = sum(len({rows((mul(word(p[0]), word(p[0])), mul(C, C)), n) for l in g.values() for C, z in l}) > 1 for p, g in allm.items()); on = sum(len({rows((word(p[0]), C), n) for l in g.values() for C, z in l}) > 1 for p, g in allm.items())
        print(f'   mod {n}: run twice, every row stays for {len(full)} of 13: {" ".join(map(name, full))}; pairs whose meetings differ: {on} of 77 run once, {ch} of 77 run twice')
    odd = sum(1 for p in (3, 5, 7, 11) for m in itertools.product(range(p), repeat=4) if (m[0] * m[3] - m[1] * m[2] + 1) % p == 0 and rows((mul(((m[0], m[1]), (m[2], m[3])), ((m[0], m[1]), (m[2], m[3]))),), p) not in (0, p * p - 1))
    print(f'   any table with determinant -1, mod 3, 5, 7, 11: those that run twice keep some rows but not all: {odd}'); bad += odd != 0
    ev = histories((2, 4)); ep = list(pairs(ev)); hit = []
    for p, q in ep:
        c = Counter(rows((word(p), C), 3) for C in meetings(word(p), word(q)))
        if len(c) > 1: hit.append((p, q, dict(c)))
    print(f'   even histories (they keep the hand, and are run once): {len(ev)} with sum up to 6, {len(ep)} pairs; meetings differ mod 3 in {len(hit)}:', '; '.join(f'{name(p)} with {name(q)} {c}' for p, q, c in hit[:4]))
    print('\nD. Do both come in through the same room?' + (' (control: the second turned round)' if control else ''))
    c = Counter(); ok2 = 0; pick = {}
    for p, g in allm.items():
        P = word(p[0])
        for m, l in g.items():
            t = [C for C, z in l if together(P, C, z, turned=control)]; c[where(reduce(l[0][1])), len(l), len(t)] += 1; pick[p, m] = t
            ok2 += t == [C for C, z in l if together(P, C, z, out=True)]
    for (w, k, n), v in sorted(c.items()): print(f'   {w}: {v} positions with {k} placement(s), of which {n} come in together')
    print(f'   going out together picks the same placement at {ok2} of {npos}'); bad += any(n != 1 for (w, k, n) in c) or ok2 != npos
    for m, l in group(out).items():
        if len(l) > 1: print('   small case, doubled position:', [(rows((A, C), 3), 'together' if together(A, C, z) else 'one in, one out') for C, z in l])
    print('   small case, those coming in together, by shared rows mod 3:', dict(Counter(rows((A, C), 3) for l in group(out).values() for C, z in l if together(A, C, z))))
    print('\nE. Any moment of the one with any moment of the other: shortest record with shortest')
    sA, sB = stay(A), stay(B); d = Counter()
    for x, u in sA.items():
        for y, v in sB.items(): d[rows((x, y), 3)] += u * v
    print(f'   small case: {len(sA)} x {len(sB)} rooms, so {len(sA) * len(sB)} matchings with no meeting; share of the time by shared rows mod 3:', {k: round(v, 3) for k, v in sorted(d.items())})
    same = tot = 0
    for (p, m), t in pick.items():
        if p != (a, b) and p != (b, a): continue
        P, Q = word(p[0]), word(p[1])
        for C in t:
            z = dict((C2, z2) for C2, z2 in allm[p][m])[C]; g = room(at(P, along(P, z) - 1e-5)); tot += 1; same += conj(g, P) in stay(P, 6000) and conj(g, C) in stay(Q, 6000)
    print(f'   at the {tot} meetings the matching of D is one of these: {same}'); bad += same != tot and not control
    S = Counter(); M = Counter(); st = {h: stay(word(h), 1500) for h in hs}
    for p in ps:
        for x, u in st[p[0]].items():
            for y, v in st[p[1]].items(): S[rows((x, y), 3) > 0] += u * v
    for (p, m), t in pick.items():
        for C in t: M[rows((word(p[0]), C), 3) > 0] += 1
    print(f'   77 pairs, share with a shared row mod 3: any two moments {S[True] / sum(S.values()):.3f}; meetings {M[True] / sum(M.values()):.3f} ({M[True]} of {sum(M.values())})')
    print('\nF. Round a loop of three: (3), (1,3,2), (2)')
    D = word((2,)); mD = meetings(A, D); n = k0 = 0
    for C in out:
        for E in mD:
            for k in range(-3, 4):
                P = I
                for _ in range(abs(k)): P = mul(P, A if k > 0 else inv(A))
                if cross(C, conj(P, E)): n += 1; k0 += k == 0
    print(f'   triples of lines that all cross each other in one plane, so that the three comparisons give the identity: {n} found'); bad += n == 0
    print('\nG. The raw list, by length of the shared stretch')
    for p, q in ((a, b), ((1,), (3,)), ((1,), (1, 1))):
        r = raw(p, q); print(f'   {name(p)} with {name(q)}: {[dict(sorted(c.items())) for c in r]}, {sum(sum(c.values()) for c in r)} in all, weight {sum(sum(c.values()) for c in r) / 4}')
    print('\n' + ('all as it should be' if not bad else f'{bad} thing(s) not as they should be')); return 1 if bad else 0
if __name__ == '__main__': sys.exit(main('--control' in sys.argv))
