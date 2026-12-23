"""Third post hoc to card W-G3, after the cold reading. Usage: python3 wg3_posthoc3.py <main's frontier folder>.
7 the members of each arc over all twelve turns (wg3_orbits.py counted k = 0..size-1 only, which is wrong for the orbits of size 6, 4 and 2);
(The first run stopped at an assertion that every u keeps a part counted, which is false; kept as wg3_posthoc3_first_*.)
8 the rule without 'F a doublet'; 9 the lemma: exactly two walls for a doublet bundle puts them at whole twelfths, at every level tried."""
import sys, io, contextlib, os
sys.dont_write_bytecode = True; ns = {"__name__": "x", "__file__": "x"}; src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "wg3_orbits.py")).read()
with contextlib.redirect_stdout(io.StringIO()):
    try: exec(compile(src, "wg3_orbits.py", "exec"), ns)
    except SystemExit as e: code = e.code
globals().update({k: ns[k] for k in "ALL ORB WAV walls fm show Fr size half isa".split() if k in ns}); bad = []
print("7. members strictly inside each arc, all twelve turns, starting from the arc round 0")
for o in ORB:
    ws = sorted(walls(*o[0]))
    if not ws: continue
    arcs = [(ws[-1]-1, ws[0])]+list(zip(ws, ws[1:])); c = [sum(any(lo < Fr(k, 12)+s < hi for s in (-1, 0)) for k in range(12)) for lo, hi in arcs]
    print("   %-2s x %2d, size %2d (each bundle stands at %d turns): %s" % (*o[0], size(o), 12//size(o), ", ".join("(%s, %s): %d" % (lo, hi, n) for (lo, hi), n in zip(arcs, c))))
hit = []
for b in ALL:
    w = sorted(walls(*b))
    if len(w) == 2:
        d = w[1]-w[0]; inside = w[0] < 0 < w[1]
        if 0 not in w and 1-d < half: hit.append(b)                              # 0 is outside (w0, w1), so in the arc of length 1 - d
one = sorted(b for b, z in WAV.items() if z == 1); print("\n8. all 140 bundles: exactly two walls, strictly inside the strictly shorter arc:", sorted(hit), "| the six single waves:", sorted(hit) == one)
print("\n9. characters psi of the translations by Z + 4w Z (all that the cusp has), psi(1) = e(t), psi(4w) = e(r); counted: 2t + r = 0 or 1/2;")
print("   carried by diag(u, 1/u), u = +-1 mod 4 and a unit at the other primes; is 12 t whole whenever all counted parts of the orbit have one t?")
from math import gcd
for N in (4, 8, 16, 32, 3, 9, 27, 5, 7, 11, 13, 12, 24, 48):
    S = set(); m = 4*N
    for x in range(N):
        for y in range(N):
            for e in (1, -1):
                p, q = e+4*x, 4*y
                if gcd(p*p-p*q+q*q, N) == 1: S.add(((p*p-q*q) % m, (2*p*q-q*q) % m))
    fixed = set()
    for s in (0, 1):
        if s and N % 2: continue
        for k in range(N):
            t, r = k, (s*N//2-2*k) % N                                           # in units of 1/N
            orb = set()
            for P, Q in S:
                t2, r2 = (P*t+(Q//4)*r) % N, (-4*Q*t+(P-Q)*r) % N
                if (2*t2+r2) % N == s*N//2 % N: orb.add(t2)                      # only the counted parts give walls; not every u keeps a part counted
            if orb == {t}: fixed.add(Fr(t, N))
    ok = all((12*t).denominator == 1 for t in fixed); print("   modulus %2d: %4d squares, fixed t: %s | twelfths: %s" % (N, len(S), " ".join(map(str, sorted(fixed))), ok)); (None if ok else bad.append(N))
print("\n%d moduli against the lemma" % len(bad)); sys.exit(1 if bad else 0)
