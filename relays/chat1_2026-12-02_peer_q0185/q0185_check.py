#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0185 (fam3-v1-high-02; refiles Q0178, which refiled Q0146: m004, m015 =
5_2 and s447; the same claims as Q0178, now with explicit replay data: the PGL(2, F_25)-orbit representatives of all
surjections onto SL(2, F_25), the parabolic ones, the 64 spin weights as a multiset and the register multisets). A
second computation in this seat's own code: V0 to V5 rerun this seat's PEER_Q0178 check, copied in as q0178_core.py
with the PEER_Q0146 core it imports (q0146_core.py; SHA-256 pinned below); W1 to W4 are new here. Nothing of the
producer's is read or run; main's census file is not opened (the card writes the presentations inline).

    python3 relays/chat1_2026-12-02_peer_q0185/q0185_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-02_peer_q0185/q0185_check.py --control    # each plant alone in turn; exits 1 if all
                                                                           # are caught
    python3 relays/chat1_2026-12-02_peer_q0185/q0185_check.py --plant W1   # one plant alone; exits 1 if caught

THE CARD, through the mask. Its effect line and its definitions up to "Explicit replay data" are, digit for digit
where unmasked, those of Q0178 (read unmasked then; PEER_Q0178's docstring restates them), and its decisive script,
output hash, control and failure list are Q0178's. New: the replay data, whose digits are all masked here. What can
be read: GL(2, F_25)-conjugation partitions the surjections onto SL(2, F_25) into free PGL(2, F_25)-orbits of size
|SL(2, F_25)|, each splitting into two SL(2, F_25)-orbits; (A) lists 16, 16 and 24 orbit representatives (m004, m015,
s447, the list lengths); (B) lists 4 parabolic representatives per root, each with a second SL-half, as (a, b, eps_m,
eps_l, r); (C) the spin weights as a multiset of 25 pairs, and for each root's chosen (r, eps_m) the register multisets
at sheet 0 with 25 even and 25 odd distinct pairs (m004, m015, s447) and at sheet 1 with 38 even and 50 odd (m004 and
s447), "all odd pm odd" at sheet 1; the Galois map d -> -d (r_1 -> 5 - r_1) preserves all counts.

READINGS. "Orbit representatives" count orbits, so the number of surjections onto SL(2, F_25) is (list length) x 15600
(|PGL(2, F_25)| = |SL(2, F_25)| = 15600). A parabolic surjection is one with tr rho(mer) = +-2 and rho(mer) != +-I.
The counts the card records are (lon_gauge, torus_gauge, lon_spin, periodic_spin, antiperiodic_spin) as in PEER_Q0178.

WHAT THIS SEAT KNEW BEFORE: PEER_Q0178 (V0 to V5 below, all True; on each root 200 parabolic surjections with rho(mer)
at the four class representatives, and their (eps_m, eps_l, r): m004 (+-1, -1, +-2d), m015 (+-1, -1, 2 +- d), s447
(+-1, -1, 4 +- d)); PEER_Q0146, Q0019, Q0157. By hand: a non-central parabolic class of SL(2, F_25) has 312
elements, so 200 x 312 / 15600 = 4 parabolic PGL-orbits per root (W2 expected); a free PGL-orbit of size 15600 splits
into two SL-orbits (the stabilizer in SL is +-I); at sheet 1 every odd pm is odd (forced). Not known: the SL(2, F_25)
census, the spin multiset's 25 and the register multisets' distinct counts. Not blind to the mass ratios (W-L1);
nothing here uses them.

THE CONDITION, written before this script's first run. The card holds where this seat checks it iff V0 to V5 and W1
to W4 hold:
  V0-V5. PEER_Q0178's conditions, as written in q0178_core.py's docstring, all True again.
  W1. Over the SL(2, F_25)-conjugacy classes (computed here; 29 expected), N = sum over classes of |class| x #{b :
      R(a, b) = I, <a, b> = SL(2, F_25)} with a the class representative, where <a, b> = SL(2, F_25) is decided by
      closure: a closure stopping at <= 600 elements is a proper subgroup, one passing 600 is closed in full and must
      reach 15600. N = 16 x 15600, 16 x 15600, 24 x 15600 for m004, m015, s447. For one surjection per trace triple
      (tr a, tr b, tr ab) the centralizer of {a, b} in M_2(F_25) is the scalars (so PGL acts freely, and the
      stabilizer in SL is +-I: two SL-orbits of 7800 per PGL-orbit).
  W2. Among them, N_par (rho(mer) parabolic) = 4 x 15600 for each root.
  W3. The 64 spin weights (PEER_Q0178's list) take exactly 25 distinct values, their multiplicities summing to 64.
  W4. For each root, some (eps_m, eps_l, r) of its parabolic surjections gives 25 distinct even and 25 distinct odd
      pairs at sheet 0, and (m004, s447) 38 and 50 at sheet 1, every odd pm at sheet 1 odd; for every such triple the
      five recorded counts are the same at r and at its conjugate r_0 - r_1 d.
  A failure is a fault in the card as this seat reads it, or in this seat's reading or code; the note says which.
Reported, not judged: the number of classes; N / 7800; the number of distinct trace triples among the surjections
(for absolutely irreducible pairs it should equal N / 15600); per parabolic trace triple its (eps_m, eps_l, r); the
spin multiplicity profile; the distinct counts for every triple; whether the conjugate's multisets equal the
original's, or its (pm, -pl) reflection.

PLANTS (--plant P runs that part alone, exits 1 if caught; --control runs each alone in turn): V0 to V5 the core's
own plants (PEER_Q0178); W1 every homomorphism counted, with no surjectivity test; W2 only trace +2 counted as
parabolic; W3 one plane dropped from the spin sum (32 weights); W4 the sheet's spinor shift 10 in place of 5.

NOT CHECKED HERE: the replay lists' entries themselves (masked here), the GL(2, F_25) generators gl_gens (masked), the
frozen census file, the self-adjoint domain theory, S02, S03, P-876, P-886, P-887, Q0008's branching, the card's
referee, control and seals.
"""
import collections
import hashlib
import itertools
import pathlib
import sys

_argv = sys.argv
sys.argv = sys.argv[:1]
import q0178_core as V  # noqa: E402  (this seat's PEER_Q0178 check, copied in; it imports q0146_core)
sys.argv = _argv

C = V.C
HERE = pathlib.Path(__file__).resolve().parent
SHAS = {"q0178_core.py": "11f9cba59ce5d6fbef5573d81750a3f12160f18cb09547cb8bfb95d0b4005ee6",
        "q0146_core.py": "aa3c22fece7b1b6af1569f5bc09744d67e0b7c3fd527098accddd57865d3b0d7"}
VPARTS = ["V0", "V1", "V2", "V3", "V4", "V5"]
WPARTS = ["W1", "W2", "W3", "W4"]
PARTS = VPARTS + WPARTS
PLANT = sys.argv[sys.argv.index("--plant") + 1] if "--plant" in sys.argv else None
CONTROL = "--control" in sys.argv
CARD = V.CARD
ORDER = 15600
WANT = {"m004": 16, "m015": 16, "s447": 24}


def say(text):
    print("DECISIVE: " + text, flush=True)


# ---------------------------------------------------------------- SL(2, F_25)
FINV = [None] + [next(y for y in range(1, 25) if C.FM[x][y] == 1) for x in range(1, 25)]
ONE, D_ = 1, C.FI[(0, 1)]
MINUS_I = (C.FN[1], 0, 0, C.FN[1])


def tr(A):
    return C.FA[A[0]][A[3]]


def classes():
    """SL(2, F_25)-conjugacy classes: union-find under conjugation by the four elementary generators."""
    els = C.SL25
    idx = {g: i for i, g in enumerate(els)}
    gens = [(1, ONE, 0, 1), (1, D_, 0, 1), (1, 0, ONE, 1), (1, 0, D_, 1)]
    assert len(C.closure(gens, C.mm, C.I2)) == ORDER
    parent = list(range(len(els)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for g in gens:
        gi = C.mi(g)
        for x in els:
            y = C.mm(C.mm(g, x), gi)
            a, b = find(idx[x]), find(idx[y])
            if a != b:
                parent[a] = b
    groups = collections.defaultdict(list)
    for i in range(len(els)):
        groups[find(i)].append(els[i])
    return [(min(v), len(v)) for v in groups.values()]


def compile_word(w):
    return [(ch.lower(), ch.isupper()) for ch in w]


def ev(cw, a, ai, b, bi):
    out = C.I2
    for g, inv in cw:
        out = C.mm(out, (ai if inv else a) if g == "a" else (bi if inv else b))
    return out


def generates(a, b, cap=600, full=True):
    """True iff <a, b> = SL(2, F_25): a closure ending at <= cap elements is proper; past cap, closed in full."""
    seen = {C.I2}
    frontier = [C.I2]
    while frontier:
        nxt = []
        for g in frontier:
            for h in (a, b):
                p = C.mm(g, h)
                if p not in seen:
                    seen.add(p)
                    nxt.append(p)
        frontier = nxt
        if len(seen) > cap:
            return len(C.closure([a, b], C.mm, C.I2)) == ORDER if full else True
    return False


def centralizer_dim(mats):
    """dim of {X in M_2(F_25) : X M = M X for M in mats}, by Gaussian elimination over F_25."""
    rows = []
    for M in mats:
        m = [[M[0], M[1]], [M[2], M[3]]]
        for i in range(2):
            for j in range(2):
                # (X M - M X)_{ij} = sum_k X_ik M_kj - M_ik X_kj; X = (x00, x01, x10, x11)
                row = [0, 0, 0, 0]
                for k in range(2):
                    row[2 * i + k] = C.FA[row[2 * i + k]][m[k][j]]
                    row[2 * k + j] = C.FA[row[2 * k + j]][C.FN[m[i][k]]]
                rows.append(row)
    rank, r = 0, [list(x) for x in rows]
    for col in range(4):
        piv = next((i for i in range(rank, len(r)) if r[i][col] != 0), None)
        if piv is None:
            continue
        r[rank], r[piv] = r[piv], r[rank]
        inv = FINV[r[rank][col]]
        r[rank] = [C.FM[inv][x] for x in r[rank]]
        for i in range(len(r)):
            if i != rank and r[i][col] != 0:
                f = r[i][col]
                r[i] = [C.FA[x][C.FN[C.FM[f][y]]] for x, y in zip(r[i], r[rank])]
        rank += 1
    return 4 - rank


def census(plant=None):
    cls = classes()
    two, mtwo = C.FI[(2, 0)], C.FN[C.FI[(2, 0)]]
    out = {}
    for n, (R, mer, lon) in CARD.items():
        cR, cM = compile_word(R), compile_word(mer)
        _, _, _, mu_hom, lon_hom = V.periph_words(n)
        cmu, clon = compile_word(mu_hom), compile_word(lon_hom)
        N = Npar = 0
        triples, par_triples, central_ok = set(), collections.defaultdict(set), True
        for a, size in cls:
            ai = C.mi(a)
            for b in C.SL25:
                bi = C.mi(b)
                if ev(cR, a, ai, b, bi) != C.I2:
                    continue
                if plant != "W1" and not generates(a, b):
                    continue
                N += size
                t3 = (tr(a), tr(b), tr(C.mm(a, b)))
                if t3 not in triples:
                    triples.add(t3)
                    central_ok = central_ok and centralizer_dim([a, b]) == 1
                M = ev(cM, a, ai, b, bi)
                trm = tr(M)
                if (trm == two or (trm == mtwo and plant != "W2")) and M not in (C.I2, MINUS_I):
                    Npar += size
                    um = V.unip(ev(cmu, a, ai, b, bi))
                    ul = V.unip(ev(clon, a, ai, b, bi))
                    r = V.ratio(ul[1], um[1]) if um and ul else None
                    par_triples[t3].add((um[0] if um else None, ul[0] if ul else None,
                                         C.FE[r] if r is not None else None))
        out[n] = {"N": N, "triples": len(triples), "central_ok": central_ok, "Npar": Npar,
                  "par": {str(k): sorted(v, key=str) for k, v in par_triples.items()}}
    return len(cls), out


def par_keys():
    """(eps_m, eps_l, r) over each root's parabolic surjections, unplanted, with the core's functions."""
    out = {}
    for n, (R, mer, lon) in CARD.items():
        _, _, _, mu_hom, lon_hom = V.periph_words(n)
        keys = set()
        for im in V.para_surj(R, mer):
            um = V.unip(C.ev(mu_hom, im, C.mm, C._Inv()))
            ul = V.unip(C.ev(lon_hom, im, C.mm, C._Inv()))
            if um and ul and um[1] != (0, 0, 0, 0):
                r = V.ratio(ul[1], um[1])
                if r is not None:
                    keys.add((um[0], ul[0], C.FE[r]))
        out[n] = sorted(keys)
    return out


def conj(r):
    return (r[0], (-r[1]) % 5)


def multisets(eps_m, eps_l, r, sheet, weil, spin, plant=None):
    def periph(y):
        return (8 * y[0]) % 20, (8 * ((r[0] * y[0] + 2 * r[1] * y[1]) % 5)) % 20
    sm_z = 10 if eps_m == -1 else 0
    sl_z = 10 if eps_l == -1 else 0
    vec = [periph(w) for w in weil] + [(0, 0), (10 * sheet, 0), (10 * sheet, 0)]
    even = [((vec[i][0] + vec[j][0]) % 20, (vec[i][1] + vec[j][1]) % 20) for i in range(16) for j in range(i + 1, 16)]
    shift = 10 if plant == "W4" else 5
    odd = [((periph(y)[0] + sm_z + sgn * shift * sheet) % 20, (periph(y)[1] + sl_z) % 20)
           for y in spin for sgn in (-1, 1)]
    return collections.Counter(even), collections.Counter(odd)


def counts5(even, odd):
    return (sum(v for k, v in even.items() if k[1] == 0), even[(0, 0)], sum(v for k, v in odd.items() if k[1] == 10),
            odd[(0, 10)], odd[(10, 10)])


def run(only, plant=None, rep=None):
    rep = {} if rep is None else rep
    res = {}
    vonly = [p for p in only if p in VPARTS]
    if vonly:
        cores = all(hashlib.sha256((HERE / f).read_bytes()).hexdigest() == h for f, h in SHAS.items())
        vrep = {}
        if plant in VPARTS:
            vres = V.run(plant, vrep)
        else:
            vres = V.run(None, vrep)
        for p in vonly:
            res[p] = bool(vres.get(p)) and cores
        rep["V"] = vrep
        rep["cores"] = cores
    if "W1" in only or "W2" in only:
        ncls, cen = census(plant)
        rep["classes"], rep["census"] = ncls, cen
        if "W1" in only:
            res["W1"] = all(cen[n]["N"] == WANT[n] * ORDER and cen[n]["central_ok"] for n in CARD)
        if "W2" in only:
            res["W2"] = all(cen[n]["Npar"] == 4 * ORDER for n in CARD)
    if "W3" in only or "W4" in only:
        w_reps, weil, planes, spin = V.weights()
        if plant == "W3":
            spin = [((3 * sum(s * y[0] for s, y in zip(ss, planes[:5]))) % 5,
                     (3 * sum(s * y[1] for s, y in zip(ss, planes[:5]))) % 5)
                    for ss in itertools.product((-1, 1), repeat=5)]
        sm = collections.Counter(spin)
        rep["spin profile"] = sorted(sm.values(), reverse=True)
        if "W3" in only:
            res["W3"] = len(sm) == 25 and sum(sm.values()) == 64
        if "W4" in only:
            # the parabolic triples, by PEER_Q0178's enumeration (rho(mer) at the four class representatives)
            keys = {n: rep["V"]["V4"][n][1] for n in CARD} if "V" in rep and "V4" in rep["V"] else par_keys()
            ok, table = True, {}
            for n in CARD:
                sheets = (0, 1) if n != "m015" else (0,)
                hit = False
                for (em, el, r) in keys[n]:
                    row = {}
                    good = True
                    for sh in sheets:
                        ev_, od_ = multisets(em, el, r, sh, weil, spin, plant)
                        ce, co = multisets(em, el, conj(r), sh, weil, spin, plant)
                        refl_e = collections.Counter({(k[0], (-k[1]) % 20): v for k, v in ev_.items()})
                        refl_o = collections.Counter({(k[0], (-k[1]) % 20): v for k, v in od_.items()})
                        want = (25, 25) if sh == 0 else (38, 50)
                        good = good and (len(ev_), len(od_)) == want
                        if sh == 1:
                            good = good and all(k[0] % 2 == 1 for k in od_)
                        ok = ok and counts5(ev_, od_) == counts5(ce, co)
                        row[sh] = {"distinct": (len(ev_), len(od_)), "counts": counts5(ev_, od_),
                                   "conj equal": (ce, co) == (ev_, od_),
                                   "conj = reflection": (ce, co) == (refl_e, refl_o)}
                    hit = hit or good
                    table["%s %s" % (n, (em, el, r))] = row
                ok = ok and hit
            res["W4"] = ok
            rep["W4"] = table
    return res


def main():
    if PLANT:
        held = run([PLANT], PLANT)[PLANT]
        print("plant %s alone, its check holds: %s" % (PLANT, held))
        sys.exit(1 if not held else 0)
    if CONTROL:
        caught = {p: not run([p], p)[p] for p in PARTS}
        print("CONTROL: each planted check fails: %s (%s)" % (all(caught.values()), caught))
        sys.exit(1 if all(caught.values()) else 0)
    rep = {}
    res = run(PARTS, None, rep)
    v = rep["V"]
    say("V0-V2 cores pinned %s; windings and mu_hom %s; Delta, |Delta(-1)|, Mahler %s; Brown %s: %s" % (
        rep["cores"], v["V0"], v["V1"], v["V2"], all(res[p] for p in ("V0", "V1", "V2"))))
    say("V3 surjections (count, orbits, orders of rho(lon_hom)) %s: %s" % (v["V3"], res["V3"]))
    say("V4 parabolic (count at the four class representatives, (eps_m, eps_l, r)) %s; V5 registers %s: %s" % (
        v["V4"], v["V5"], res["V4"] and res["V5"]))
    say("W1 SL(2, F_25): %d classes; surjections N, N / 15600 %s; distinct trace triples %s; centralizers scalar %s: %s"
        % (rep["classes"], {n: (c["N"], c["N"] / ORDER, c["N"] / 7800) for n, c in rep["census"].items()},
           {n: c["triples"] for n, c in rep["census"].items()},
           {n: c["central_ok"] for n, c in rep["census"].items()}, res["W1"]))
    say("W2 parabolic N_par / 15600 %s; per trace triple (eps_m, eps_l, r) %s: %s" % (
        {n: c["Npar"] / ORDER for n, c in rep["census"].items()}, {n: c["par"] for n, c in rep["census"].items()},
        res["W2"]))
    say("W3 spin multiset: %d distinct, multiplicities %s: %s" % (len(rep["spin profile"]), rep["spin profile"],
                                                                   res["W3"]))
    say("W4 register multisets per (root, (eps_m, eps_l, r)) {sheet: distinct (even, odd), counts, conjugate}: %s: %s"
        % (rep["W4"], res["W4"]))
    say("VERDICT: the card holds where this seat checks it (V0-V5, W1-W4): %s; %s" % (all(res.values()), res))


if __name__ == "__main__":
    main()
