"""Post hoc to card W-G3 (written after its run). Usage: python3 wg3_posthoc.py <main's frontier folder>.
1 the parts of the three five-dimensional orbits; 2 how 8 and 10 are related; 3 the rule 'two walls, short arc'; 4 the count three and the level."""
import sys, io, contextlib, os
sys.dont_write_bytecode = True; ns = {"__name__": "x", "__file__": "x"}; src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "wg3_orbits.py")).read()
with contextlib.redirect_stdout(io.StringIO()):
    try: exec(compile(src, "wg3_orbits.py", "exec"), ns)
    except SystemExit as e: code = e.code
print("the card's script:", code, "failures"); globals().update({k: ns[k] for k in "E4 CHI cls C mul4 inv4 G4 EL I4 word walls ALL ORB WAV tw fm show Fr CH vals num r idn mm gens closure IX minus L4 ab half fm size order".split()})
print("\n1. parts (meridian phase, longitude phase): multiplicity, for E of dimension 5")
for e in range(8, 20): print("  no. %2d, -1 acts as %+d: " % (e, round(vals[num[e]][cls[minus]].real/5)), "  ".join("(%s, %s) x%d" % (t, l, m) for (t, l), m in sorted(E4[e].items())), "| trace of a^2:", round(vals[num[e]][cls[mul4(G4["a"], G4["a"])]].real, 6))
print("\n2. are 8 and 10 exchanged by an automorphism of G4 that keeps a's class, or by conjugating the numbers?")
A = [vals[num[e]] for e in range(r)]; same = lambda u, v: max(abs(x-y) for x, y in zip(u, v)) < 1e-9
def isauto(x, y):                                                              # does a -> x, b -> y extend to an automorphism of G4?
    m = {I4: I4}; st = [I4]
    while st:
        g = st.pop()
        for s, h in ((G4["a"], x), (G4["b"], y)):
            k, l = mul4(g, s), mul4(m[g], h)
            if k in m:
                if m[k] != l: return None
            else: m[k] = l; st.append(k)
    return m if len(set(m.values())) == len(EL) else None
Ca = C[cls[G4["a"]]]; perms = {}
for y in Ca:                                                                   # x = a up to an inner automorphism
    m = isauto(G4["a"], y)
    if m:
        w = [A[8+2*0][cls[m[C[i][0]]]] for i in range(r)]; e = next(e for e in range(r) if same(A[e], w)); perms[e] = perms.get(e, 0)+1
        w9 = [A[9][cls[m[C[i][0]]]] for i in range(r)]; assert same(w9, A[9])
print("   automorphisms with a fixed and b sent into a's class:", sum(perms.values()), "| no. 8 goes to:", perms, "| no. 9 stays in every case")
print("   no. 10 = the complex conjugate of 8:", same(A[10], [x.conjugate() for x in A[8]]), "| values of 8 not whole:", sorted({complex(round(x.real, 6), round(x.imag, 6)) for x in A[8] if abs(x-round(x.real)) > 1e-9}, key=str), "| of 9:", sorted({complex(round(x.real, 6), round(x.imag, 6)) for x in A[9] if abs(x-round(x.real)) > 1e-9}, key=str))
print("\n3. the rule: F a doublet, exactly two walls, strictly inside the shorter arc")
hit = []
for b in ALL:
    if b[0][0] != "2": continue
    w = sorted(walls(*b))
    if len(w) == 2:
        inner = w[1]-w[0]; zero_inside_short = (inner > half)                  # 0 lies outside (w0, w1); its arc has length 1 - inner
        if 0 not in w and zero_inside_short: hit.append(b)
one = [b for b, z in WAV.items() if z == 1]; print("   bundles found:", hit); print("   B2041's bundles with one wave:", one, "| equal:", sorted(hit) == sorted(one))
print("   doublet orbits by number of walls:", [(o[0], len(walls(*o[0]))) for o in ORB if o[0][0][0] == "2"])
print("\n4. the level: the abelian quotient of the knot's image modulo m, and the characters strictly inside the short arc of the doublet times a character of value -1")
for m in (2, 3, 4, 5, 6, 8):
    G = gens(m); mu = lambda g, h: mm(g, h, m); L, S = closure((G["a"], G["b"]), mu, ((1 % m, 0), (0, 0), (0, 0), (1 % m, 0))); I = L[0]
    com = mu(mu(G["a"], G["b"]), mu(G["A"], G["B"])); D = {I}; gs = [com]; H, _ = closure(gs, mu, I); H = set(H)
    while True:                                                                # the normal closure of [a, b]
        new = [c for h in gs for s, t in (("a", "A"), ("b", "B"), ("A", "a"), ("B", "b")) for c in (mu(mu(G[s], h), G[t]),) if c not in H]
        if not new: break
        gs.append(new[0]); H = set(closure(gs, mu, I)[0])
    q = len(L)//len(H); from math import lcm; n = lcm(q, 3)
    print("   level %d: order %6d, abelian quotient %d, with 2T's three: Z/%d, step 1/%d, members strictly inside (-1/6, 1/6) about the value -1: %s" % (m, len(L), q, n, n, sum(abs(Fr(k, n)-half) < Fr(1, 6) for k in range(n))))
