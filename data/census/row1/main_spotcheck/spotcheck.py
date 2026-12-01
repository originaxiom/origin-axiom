"""Main's spot-check, part two: c5 and fill mismatches printed; knots' Alexander polynomials by main's own Fox calculus
(sympy) on presentations from main's own SnapPy calls, compared with chat1's up to units."""
import json, random, sys
import snappy, sympy as sp
snappy.set_rand_seed(2026)
rng = random.Random(20261201)
bad = []
c5 = json.load(open("c5.json"))["members"]
for d in rng.sample(c5, 40):
    M = snappy.Manifold(d["name"])
    if M.num_tetrahedra() != d["tets"] or M.num_cusps() != d["cusps"]:
        bad.append(("c5 tets/cusps", d["name"]))
    if d.get("hyperbolic") and "volume" in d:
        if abs(float(M.volume()) - float(d["volume"])) > 1e-9:
            bad.append(("c5 volume", d["name"], d["volume"], float(M.volume())))
        cv = d.get("cusp_volume")
        if cv and not str(cv).startswith("failed") and M.num_cusps() == 1:
            C = M.cusp_neighborhood(); C.set_displacement(C.stopping_displacement(0), 0)
            if abs(float(C.volume(0)) - float(cv)) > 1e-8:
                bad.append(("c5 cusp volume", d["name"], cv, float(C.volume(0))))
fill = json.load(open("fill.json"))["members"]
for d in rng.sample(fill, 25):
    M = snappy.Manifold(d["name"])
    sl = sorted(tuple(int(x) for x in s) for s in M.short_slopes(length=6 + 1e-6)[0])
    if sl != sorted(tuple(s[0]) for s in d["slopes"]):
        bad.append(("fill slopes", d["name"]))
print("c5 and fill checked; mismatches so far:", len(bad))
t = sp.Symbol("t")
def alexander(G):
    gens = [str(g) for g in G.generators()]; rels = [str(r) for r in G.relators()]
    n = len(gens)
    def letter(ch): return (ch.lower(), 1 if ch.islower() else -1)
    E = sp.zeros(len(rels), n)
    for i, r in enumerate(rels):
        for ch in r:
            g, s = letter(ch); E[i, gens.index(g)] += s
    ns = E.nullspace()
    if len(ns) != 1: return None
    v = ns[0]; den = sp.ilcm(*[sp.fraction(x)[1] for x in v]); v = [int(x * den) for x in v]
    g0 = 0
    for x in v: g0 = sp.igcd(g0, x)
    e = [x // g0 for x in v]
    phi = {gens[k]: t ** e[k] for k in range(n)}
    A = sp.zeros(len(rels), n)
    for i, r in enumerate(rels):
        pref = sp.Integer(1)
        for ch in r:
            g, s = letter(ch); j = gens.index(g)
            if s == 1:
                A[i, j] += pref; pref = pref * phi[g]
            else:
                pref = pref / phi[g]; A[i, j] -= pref
    j = next(k for k in range(n) if e[k] != 0)
    minor = A[:, [k for k in range(n) if k != j]]
    num = sp.cancel(minor.det() * (t - 1) / (t ** e[j] - 1))
    p = sp.Poly(sp.factor(sp.cancel(num * t ** 200)), t)
    co = [int(c) for c in p.all_coeffs()]
    while co and co[-1] == 0: co.pop()
    while co and co[0] == 0: co.pop(0)
    return co
n = 0
for f in ("knots_0.json", "knots_3.json"):
    ks = [d for d in json.load(open(f))["knots"] if d.get("alexander")]
    for d in rng.sample(ks, 30):
        M = snappy.Manifold(d["name"])
        co = alexander(M.fundamental_group())
        mine = d["alexander"]
        if co is None or not any(x == mine for x in (co, co[::-1], [-c for c in co], [-c for c in co[::-1]])):
            bad.append(("knot alexander", d["name"], mine, co))
        n += 1
print("knots: %d sampled" % n)
print("MISMATCHES:", len(bad))
for b in bad[:20]: print("  ", b)

# Part three (run separately on 2026-12-01, the same seeds' machine): the exceptional flags of fill.json, by A94 § 2.2's
# rule in main's own code, on 15 members drawn with random.Random(7): 123 fillings, 0 differ.
POS = "all tetrahedra positively oriented"
def hyp(M):
    for a in range(21):
        try:
            if M.solution_type() == POS and float(M.volume()) > 0.5:
                return True
        except Exception:
            pass
        M.randomize()
    return False
rng3 = random.Random(7); n3 = 0; bad3 = 0
for d in rng3.sample(fill, 15):
    for s, h, att in d["slopes"]:
        N = snappy.Manifold(d["name"]); N.dehn_fill(tuple(s)); n3 += 1
        bad3 += hyp(N) != h
print("fillings checked: %d, differ: %d" % (n3, bad3))
