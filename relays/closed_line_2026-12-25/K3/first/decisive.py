"""K3, first computation, the decisive script: the first cohomology of the group of a closed odd run with the bundles the line uses.

Standard library only; exact integers and fractions throughout. No data.

F2 = <a, b>.  L: a -> a, b -> b a.  P: a <-> b.  F = L P.  A run is a cyclic word in L and F with an odd number of F.
psi: x, y = a, b; for each letter c of the run (written in L and P): x, y = subst_c(x), subst_c(y); psi(a) = x, psi(b) = y.
Gamma(run, n) = <a, b, T | T a T^-1 = psi(a), T b T^-1 = psi(b), T^(2n) = 1>.
The common point: a -> i, b -> j in the unit quaternions; U is the run's lift, C the rotation v -> U v U^-1 of the imaginary
quaternions (a signed permutation matrix).  The least axis n is 1, 2, 3 for tr C = 3, 1, 0; tr C = -1 is a half turn (no hand).

The bundles (real representations of Gamma(run, n)):
  W0  the trivial line;   We  a, b -> 1, T -> -1;
  chi(p q)+ and chi(p q)-  a -> (-1)^p, b -> (-1)^q, T -> +1 and T -> -1, for each non-zero (p, q) that psi keeps;
  V   a -> diag(1,-1,-1), b -> diag(-1,1,-1), T -> -C;      S  the same with T -> +C;
  V*chi(p q), S*chi(p q)  the two tensored with chi(p q)+.

H^1(Gamma; W) by Fox calculus: a cocycle is (v_a, v_b, v_T) in W^3 killed by the Jacobian (rho(d r / d x)) of the relators;
dim H^1 = dim(cocycles) - dim W + dim W^Gamma.  Every matrix is integral, so every rank is exact.

The method is tested inside the run, and the script exits with status 1, after printing its lines, if a test of the method fails:
  - the order of the product that gives U is found by testing U rho(x) = rho(psi(x)) U, not assumed;
  - each bundle is tested on each relator;
  - each vector of the Jacobian's kernel is put into the affine group of W, g -> (rho(g), v_g), and the relators are multiplied
    out there, with matrix inverses and no Fox rule: they must give the identity;
  - each coboundary must lie in the Jacobian's kernel;
  - on three open runs (no relator T^(2n)) the trivial line must give 1, the rank of the first homology.
The results themselves are printed as they come out and are not asserted.
Every line the result rests on starts with DECISIVE: .
"""
import itertools
import sys
from fractions import Fraction
from math import gcd

A, B, T = 1, 2, 3                                   # the generators; -1, -2, -3 are their inverses
NAME = {1: "a", 2: "b", 3: "T"}
MAX_ADDS = 6
PARITIES = ((0, 1), (1, 0), (1, 1))                 # (p, q): a -> (-1)^p, b -> (-1)^q
TURN = {3: "nothing", 1: "a quarter", 0: "a third", -1: "a half"}
AXIS = {3: 1, 1: 2, 0: 3}
OPEN_RUNS = ("F", "LLF", "FFF")
REACH_ADDS = 10                                     # the same computation on every run up to here, as a test of the pattern
INVERSE_TERM_HAS_THE_LETTER = True                  # d(x^-1)/dx = -x^-1.  control.py sets this to False (the planted error: -1)

# ----------------------------------------------------------------------------------------------- words in a free group


def red(w):
    out = []
    for g in w:
        if out and out[-1] == -g:
            out.pop()
        else:
            out.append(g)
    return tuple(out)


def inv(w):
    return tuple(-g for g in reversed(w))


SUBST = {"L": {A: (A,), B: (B, A)}, "P": {A: (B,), B: (A,)}}


def subst(c, w):
    out = []
    for g in w:
        img = SUBST[c][abs(g)]
        out.extend(img if g > 0 else inv(img))
    return red(out)


def letters(run):
    return run.replace("F", "LP")


def psi(run):
    x, y = (A,), (B,)
    for c in letters(run):
        x, y = subst(c, x), subst(c, y)
    return x, y


def show(w):
    return " ".join(NAME[abs(g)] + ("" if g > 0 else "^-1") for g in w) if w else "1"


def all_runs(max_adds=MAX_ADDS):
    """cyclic words in L and F with an odd number of F, one for each class under rotation, written with L before F"""
    out = []
    for n in range(1, max_adds + 1):
        for w in itertools.product("LF", repeat=n):
            s = "".join(w)
            if s.count("F") % 2 == 0:
                continue
            least = min((s[i:] + s[:i] for i in range(n)), key=lambda r: [c == "F" for c in r])
            if least == s:
                out.append(s)
    return out


def relators(run, n=None):
    """T a T^-1 psi(a)^-1, T b T^-1 psi(b)^-1 and, if n is given, T^(2n)"""
    pa, pb = psi(run)
    rel = [red((T, A, -T) + inv(pa)), red((T, B, -T) + inv(pb))]
    if n is not None:
        rel.append((T,) * (2 * n))
    return rel

# ----------------------------------------------------------------------------------- quaternions with integer entries


def qmul(p, q):
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
            a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)


def qconj(p):
    return (p[0], -p[1], -p[2], -p[3])


def qnorm(p):
    return sum(x * x for x in p)


Q1, QI, QJ, QK = (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)
ULIFT = {"L": (1, -1, 0, 0), "P": (0, 1, 1, 0)}      # sqrt2 times the lifts: 1 - i and i + j


def qword(w):
    """the common point a -> i, b -> j on a word in a, b"""
    q = Q1
    for g in w:
        e = QI if abs(g) == A else QJ
        q = qmul(q, e if g > 0 else qconj(e))
    return q


def lift(run):
    """U (times a power of sqrt2) with U rho(x) = rho(psi(x)) U; both orders of the product are tested"""
    pa, pb = psi(run)
    first_left, last_left = Q1, Q1
    for c in letters(run):
        first_left = qmul(first_left, ULIFT[c])       # u_c1 u_c2 ... u_cm
        last_left = qmul(ULIFT[c], last_left)         # u_cm ... u_c2 u_c1

    def carries(u):
        return qmul(u, QI) == qmul(qword(pa), u) and qmul(u, QJ) == qmul(qword(pb), u)
    return last_left, carries(last_left), carries(first_left)


def rotation(u):
    """C: v -> U v U^-1 on the imaginary quaternions, in the basis i, j, k; None if it is not integral"""
    n = qnorm(u)
    cols = []
    for e in (QI, QJ, QK):
        v = qmul(qmul(u, e), qconj(u))
        if v[0] != 0 or any(x % n for x in v):
            return None
        cols.append([x // n for x in v[1:]])
    return [[cols[s][r] for s in range(3)] for r in range(3)]

# ------------------------------------------------------------------------------------------------- exact linear algebra


def eye(d):
    return [[int(r == s) for s in range(d)] for r in range(d)]


def mm(x, y):
    return [[sum(x[r][k] * y[k][s] for k in range(len(y))) for s in range(len(y[0]))] for r in range(len(x))]


def scal(c, x):
    return [[c * v for v in row] for row in x]


def tr(x):
    return sum(x[r][r] for r in range(len(x)))


def transpose(x):
    return [list(r) for r in zip(*x)]


def echelon(rows):
    """reduced row echelon form over the rationals: (the rows, the pivot columns)"""
    m = [[Fraction(v) for v in row] for row in rows]
    ncol = len(m[0]) if m else 0
    piv, rk = [], 0
    for col in range(ncol):
        p = next((r for r in range(rk, len(m)) if m[r][col] != 0), None)
        if p is None:
            continue
        m[rk], m[p] = m[p], m[rk]
        lead = m[rk][col]
        m[rk] = [x / lead for x in m[rk]]
        for r in range(len(m)):
            if r != rk and m[r][col] != 0:
                f = m[r][col]
                m[r] = [x - f * y for x, y in zip(m[r], m[rk])]
        piv.append(col)
        rk += 1
    return m[:rk], piv


def rank(rows):
    return len(echelon(rows)[1])


def kernel(rows, ncol):
    """a basis of the kernel, as integer vectors"""
    m, piv = echelon(rows)
    out = []
    for free in (c for c in range(ncol) if c not in piv):
        v = [Fraction(0)] * ncol
        v[free] = Fraction(1)
        for r, c in enumerate(piv):
            v[c] = -m[r][free]
        den = 1
        for x in v:
            den = den * x.denominator // gcd(den, x.denominator)
        out.append([int(x * den) for x in v])
    return out

# --------------------------------------------------------------------------------------------------- representations


def rep_word(rep, w):
    d = len(rep[A])
    x = eye(d)
    for g in w:
        x = mm(x, rep[abs(g)] if g > 0 else transpose(rep[abs(g)]))     # each matrix is tested to be orthogonal (study)
    return x


def is_orthogonal(rep):
    return all(mm(m, transpose(m)) == eye(len(m)) for m in rep.values())


def failed_relators(rep, rel):
    return [k for k, r in enumerate(rel) if rep_word(rep, r) != eye(len(rep[A]))]


def line(p, q, t):
    return {A: [[(-1) ** p]], B: [[(-1) ** q]], T: [[t]]}


def tensor_line(rep, ln):
    return {g: scal(ln[g][0][0], rep[g]) for g in (A, B, T)}


def kept_parities(run):
    pa, pb = psi(run)
    out = []
    for p, q in PARITIES:
        def val(w):
            return (-1) ** sum(p if abs(g) == A else q for g in w)
        if val(pa) == (-1) ** p and val(pb) == (-1) ** q:
            out.append((p, q))
    return out


def bundles(run, c):
    """every W of the task for this run, in a fixed order"""
    da, db = [[1, 0, 0], [0, -1, 0], [0, 0, -1]], [[-1, 0, 0], [0, 1, 0], [0, 0, -1]]
    v = {A: da, B: db, T: scal(-1, c)}
    s = {A: da, B: db, T: c}
    out = {"W0": line(0, 0, 1), "We": line(0, 0, -1)}
    kept = kept_parities(run)
    for p, q in kept:
        out["chi%d%d+" % (p, q)] = line(p, q, 1)
        out["chi%d%d-" % (p, q)] = line(p, q, -1)
    out["V"], out["S"] = v, s
    for p, q in kept:
        out["V*chi%d%d" % (p, q)] = tensor_line(v, line(p, q, 1))
    for p, q in kept:
        out["S*chi%d%d" % (p, q)] = tensor_line(s, line(p, q, 1))
    return out


COLUMNS = (["W0", "We"] + ["chi%d%d%s" % (p, q, e) for p, q in PARITIES for e in "+-"] + ["V", "S"]
           + ["V*chi%d%d" % pq for pq in PARITIES] + ["S*chi%d%d" % pq for pq in PARITIES])


def twisted_by_orientation(name):
    """the name of W tensored with We"""
    if name in ("W0", "We"):
        return "We" if name == "W0" else "W0"
    if name.startswith("chi"):
        return name[:-1] + ("-" if name.endswith("+") else "+")
    return ("S" if name[0] == "V" else "V") + name[1:]

# --------------------------------------------------------------------------------------------------------- cohomology


def fox(rep, r, x):
    """rho(d r / d x): a letter x gives + rho(what stands before it), a letter x^-1 gives - rho(what stands before it, and it)"""
    d = len(rep[A])
    total = [[0] * d for _ in range(d)]
    for k, g in enumerate(r):
        if abs(g) != x:
            continue
        if g > 0:
            pre, sg = rep_word(rep, r[:k]), 1
        else:
            pre, sg = rep_word(rep, r[:k + 1] if INVERSE_TERM_HAS_THE_LETTER else r[:k]), -1
        total = [[total[i][j] + sg * pre[i][j] for j in range(d)] for i in range(d)]
    return total


def jacobian(rep, rel):
    d = len(rep[A])
    rows = []
    for r in rel:
        blocks = [fox(rep, r, x) for x in (A, B, T)]
        for i in range(d):
            rows.append([blocks[x][i][j] for x in range(3) for j in range(d)])
    return rows


def coboundaries(rep):
    """the columns (rho(g) w - w)_g for w a basis vector, as rows of length 3 d"""
    d = len(rep[A])
    return [[rep[g][i][k] - int(i == k) for g in (A, B, T) for i in range(d)] for k in range(d)]


def h0(rep):
    d = len(rep[A])
    rows = [[rep[g][i][j] - int(i == j) for j in range(d)] for g in (A, B, T) for i in range(d)]
    return d - rank(rows)


def affine(rep, vec):
    """g -> the matrix (rho(g), v_g; 0, 1) and its inverse, written out"""
    d = len(rep[A])
    out = {}
    for k, g in enumerate((A, B, T)):
        v = vec[k * d:(k + 1) * d]
        m = [rep[g][i] + [v[i]] for i in range(d)] + [[0] * d + [1]]
        rt = transpose(rep[g])
        w = [-sum(rt[i][j] * v[j] for j in range(d)) for i in range(d)]
        mi = [rt[i] + [w[i]] for i in range(d)] + [[0] * d + [1]]
        out[g], out[-g] = m, mi
    return out


def affine_word(aff, w):
    x = eye(len(aff[A]))
    for g in w:
        x = mm(x, aff[g])
    return x


def cohomology(rep, rel):
    """h0, h1, and the two tests of the Jacobian: (kernel vectors that are not homomorphisms, coboundaries outside the kernel)"""
    d = len(rep[A])
    jac = jacobian(rep, rel)
    ker = kernel(jac, 3 * d)
    not_hom = sum(1 for v in ker if any(affine_word(affine(rep, v), r) != eye(d + 1) for r in rel))
    cob = coboundaries(rep)
    outside = sum(1 for c in cob if any(sum(x * y for x, y in zip(row, c)) != 0 for row in jac))
    z0 = h0(rep)
    return z0, len(ker) - rank(cob), not_hom, outside, (d - z0 == rank(cob))


def abelian_invariants(rel):
    """invariant factors of the group made abelian, from the exponent sums (gcds of minors); 0 stands for a free generator"""
    m = [[sum((1 if g > 0 else -1) for g in r if abs(g) == x) for x in (A, B, T)] for r in rel]
    while len(m) < 3:
        m.append([0, 0, 0])

    def det(sub):
        k = len(sub)
        if k == 1:
            return sub[0][0]
        return sum((-1) ** c * sub[0][c] * det([row[:c] + row[c + 1:] for row in sub[1:]]) for c in range(k))
    g = [1]
    for k in (1, 2, 3):
        gk = 0
        for rs in itertools.combinations(range(3), k):
            for cs in itertools.combinations(range(3), k):
                gk = gcd(gk, abs(det([[m[r][c] for c in cs] for r in rs])))
        g.append(gk)
    fac = []
    for k in (1, 2, 3):
        fac.append(0 if g[k] == 0 else g[k] // g[k - 1])
    return [f for f in fac if f != 1]

# ------------------------------------------------------------------------------------------------------------ one run


def study(run, closed=True, mult=1):
    """one run: its turn, its axis (mult times the least), its group made abelian, h0 and h1 of each bundle, and the method's faults"""
    u, last_left_ok, first_left_ok = lift(run)
    c = rotation(u)
    faults = []
    if not last_left_ok:
        faults.append("run %s: the product with the last letter on the left does not carry the common point along psi" % run)
    if c is None:
        faults.append("run %s: the lift does not give an integral rotation" % run)
        return {"run": run, "n": None, "faults": faults, "first_left_ok": first_left_ok, "h1": {}, "h0": {}, "dropped": {}, "kept": []}
    if Fraction(4 * u[0] * u[0], qnorm(u)) - 1 != tr(c):
        faults.append("run %s: (tr U)^2 - 1 is not tr C" % run)
    turn = tr(c)
    n = AXIS[turn] * mult if turn in AXIS else None
    rel = relators(run, n if closed else None)
    out = {"run": run, "U": u, "first_left_ok": first_left_ok, "C": c, "turn": turn, "n": n, "psi": psi(run), "rel": rel,
           "kept": kept_parities(run), "ab": abelian_invariants(rel) if (n or not closed) else None, "h0": {}, "h1": {},
           "dropped": {}, "faults": faults, "kernel_vectors": 0}
    if closed and n is None:
        return out
    for name, rep in bundles(run, c).items():
        if not is_orthogonal(rep):
            faults.append("run %s, %s: a matrix is not orthogonal" % (run, name))
            continue
        bad = failed_relators(rep, rel)
        if bad:
            out["dropped"][name] = bad
            continue
        z0, z1, not_hom, outside, cob_ok = cohomology(rep, rel)
        out["h0"][name], out["h1"][name] = z0, z1
        out["kernel_vectors"] += z1 + len(rep[A]) - z0
        if not_hom:
            faults.append("run %s, %s: %d vectors of the Jacobian's kernel do not give a homomorphism to the affine group" % (run, name, not_hom))
        if outside:
            faults.append("run %s, %s: %d coboundaries lie outside the Jacobian's kernel" % (run, name, outside))
        if not cob_ok:
            faults.append("run %s, %s: the coboundaries do not have the dimension dim W - h0" % (run, name))
    return out


def gauge_counts(st):
    """(i) the state's flat SU(2) bundle; (ii) the still SU(5) field; (iii) the sign of type 3 + 2 on a kept parity"""
    h = st["h1"]
    out = [("(i) the state, su(2) = S", h["S"]), ("(ii) the still SU(5) field, 24 W0", 24 * h["W0"])]
    for p, q in st["kept"]:
        out.append(("(iii) the sign 3+2 on chi%d%d, T -> +1, 12 W0 + 12 chi%d%d+" % (p, q, p, q), 12 * h["W0"] + 12 * h["chi%d%d+" % (p, q)]))
        out.append(("(iii) the sign 3+2 on chi%d%d, T -> the sign, 12 W0 + 12 chi%d%d-" % (p, q, p, q), 12 * h["W0"] + 12 * h["chi%d%d-" % (p, q)]))
    return out


def special_points_count(st, name):
    """(1/n) sum over odd m below 2n of tr_W(T^m), as a fraction"""
    rep = bundles(st["run"], st["C"])[name]
    return Fraction(sum(tr(rep_word(rep, (T,) * m)) for m in range(1, 2 * st["n"], 2)), st["n"])


def row_of_the_turn(st):
    """what the argument on RESULT.md gives for a run with a hand, from its turn and its kept parities alone"""
    unturned = st["turn"] == 3
    row = {"W0": 0, "We": 0, "V": 3 if unturned else 1, "S": 0}
    for p, q in st["kept"]:
        row["chi%d%d+" % (p, q)], row["chi%d%d-" % (p, q)] = 0, 1
        row["V*chi%d%d" % (p, q)], row["S*chi%d%d" % (p, q)] = (2 if unturned else 0), 0
    return row


def fmt_ab(ab):
    return "trivial" if not ab else " + ".join("Z" if f == 0 else "Z/%d" % f for f in ab)


def compute(max_adds=MAX_ADDS):
    """the decisive lines, and the faults of the method (empty if every test of the method passes)"""
    lines, faults = [], []
    say = lines.append
    # the conventions
    if psi("F") != ((B,), (A, B)):
        faults.append("the tick's psi is not a -> b, b -> a b")
    if not (qmul(ULIFT["L"], QI) == qmul(QI, ULIFT["L"]) and qmul(ULIFT["L"], QJ) == qmul(qmul(QJ, QI), ULIFT["L"])
            and qmul(ULIFT["P"], QI) == qmul(QJ, ULIFT["P"]) and qmul(ULIFT["P"], QJ) == qmul(QI, ULIFT["P"])):
        faults.append("the lifts 1 - i and i + j do not carry i, j along L and P")
    say("the tick: psi(a) = %s, psi(b) = %s; the lifts 1 - i (L) and i + j (P), up to sqrt2, carry a -> i, b -> j along L and P: %s"
        % (show(psi("F")[0]), show(psi("F")[1]), not faults))
    runs = all_runs(max_adds)
    studies = [study(r) for r in runs]
    for s in studies:
        faults.extend(s["faults"])
    say("%d odd runs of at most %d adds; U = u_(last letter) ... u_(first letter) carries the common point along psi on %d of them; the other order does on %d"
        % (len(runs), max_adds, sum(1 for s in studies if not any("last letter" in f for f in s["faults"])), sum(1 for s in studies if s["first_left_ok"])))
    hand = [s for s in studies if s["n"]]
    say("with a hand: %d (%s); a half turn, left out: %d (%s)" % (len(hand), " ".join(s["run"] for s in hand), len(studies) - len(hand), " ".join(s["run"] for s in studies if not s["n"])))
    # each bundle is a representation of Gamma(run, n); V is one of no smaller axis
    dropped = [(s["run"], k) for s in hand for k in s["dropped"]]
    small = [bool(failed_relators(bundles(s["run"], s["C"])["V"], relators(s["run"], m))) for s in hand for m in range(1, s["n"])]
    count = sum(len(s["h1"]) for s in hand)
    say("bundles that satisfy the three relators of Gamma(run, n), T^(2n) = 1 among them: %d on %d runs; dropped: %d%s; V fails T^(2m) = 1 for m below n in %d of %d cases"
        % (count, len(hand), len(dropped), (" (" + ", ".join("%s %s" % d for d in dropped) + ")") if dropped else "", sum(small), len(small)))
    not_kept = [bool(failed_relators(line(p, q, t), s["rel"])) for s in hand for p, q in PARITIES if (p, q) not in s["kept"] for t in (1, -1)]
    say("the lines of the parities a run does not keep: %d, of which %d fail a relator, so they are not bundles on the run and are left out" % (len(not_kept), sum(not_kept)))
    say("the Jacobian's kernel: %d basis vectors in all, each a homomorphism to the affine group of its W; each coboundary lies in the kernel: %s"
        % (sum(s["kernel_vectors"] for s in hand), not any(("affine group" in f or "coboundar" in f) for f in faults)))
    for s in hand:
        say("run %-7s turn %-9s n = %d  |ab| = %-18s h1: %s" % (s["run"], TURN[s["turn"]], s["n"], fmt_ab(s["ab"]), "  ".join("%s = %d" % (k, s["h1"][k]) for k in COLUMNS if k in s["h1"])))
    for s in hand:
        say("run %-7s h0: %s" % (s["run"], "  ".join("%s = %d" % (k, s["h0"][k]) for k in COLUMNS if k in s["h0"])))
    # the trivial line
    zero_trivial = [s["run"] for s in hand if s["h1"].get("W0") == 0 and 0 not in s["ab"]]
    say("the trivial line: h1 = 0 and the group made abelian is finite on %d of the %d closed runs" % (len(zero_trivial), len(hand)))
    # the decision
    free, still = [], []
    for s in hand:
        g = gauge_counts(s)
        (free if any(v for _, v in g) else still).append(s["run"])
        say("run %-7s %s" % (s["run"], "; ".join("%s: %d" % kv for kv in g)))
    say("every one of (i), (ii), (iii) is zero on %d runs: %s" % (len(still), " ".join(still) if still else "none"))
    say("some of (i), (ii), (iii) is not zero on %d runs: %s" % (len(free), " ".join(free) if free else "none"))
    for s in hand:
        for k, v in gauge_counts(s):
            if v:
                say("not zero: run %s, %s: dimension %d" % (s["run"], k, v))
    other = [(s["run"], k, s["h1"][k]) for s in hand for k in COLUMNS if k in s["h1"] and s["h1"][k] and (k == "We" or k[0] == "V" or k.startswith("S*"))]
    say("the other bundles with h1 not zero: %s" % ("; ".join("%s %s = %d" % t for t in other) if other else "none"))
    # two patterns, counted and not asserted
    pairs = [(s, k) for s in hand for k in s["h1"]]
    holds = sum(1 for s, k in pairs if s["h0"][k] - s["h1"][k] + s["h1"][twisted_by_orientation(k)] - s["h0"][twisted_by_orientation(k)] == special_points_count(s, k))
    say("h0(W) - h1(W) + h1(W*We) - h0(W*We) = (1/n) sum over odd m below 2n of tr_W(T^m): holds for %d of %d bundles" % (holds, len(pairs)))
    least = sum(1 for s, k in pairs if min(s["h1"][k], s["h1"][twisted_by_orientation(k)]) == 0)
    say("of each pair W, W*We the smaller h1 is 0: %d of %d bundles; h1(V) - h1(S) = the number of directions C keeps (3 unturned, 1 otherwise) on %d of %d runs"
        % (least, len(pairs), sum(1 for s in hand if s["h1"]["V"] - s["h1"]["S"] == (3 if s["n"] == 1 else 1)), len(hand)))
    # further than the stated list: every run up to REACH_ADDS adds against the row of its turn
    far = [study(r) for r in all_runs(REACH_ADDS) if len(r) > max_adds]
    for s in far:
        faults.extend(s["faults"])
    far_hand = [s for s in far if s["n"]]
    off = [s["run"] for s in hand + far_hand if s["h1"] != row_of_the_turn(s) or s["dropped"]]
    say("beyond the list: %d odd runs of %d to %d adds, %d with a hand (%s); with the %d of the list, runs whose h1 differ from the row of their turn: %d%s"
        % (len(far), max_adds + 1, REACH_ADDS, len(far_hand), ", ".join("%d turned by %s" % (sum(1 for s in far_hand if s["turn"] == t), TURN[t]) for t in (3, 1, 0)),
           len(hand), len(off), (" (" + " ".join(off) + ")") if off else ""))
    say("the row of a turn: W0 = We = chi+ = S = S*chi = 0, chi- = 1 for each kept parity (3 unturned, 1 a quarter, 0 a third), V = 3, 1, 1, V*chi = 2, 0")
    # another axis: three times the least, the next for which B2064 lets the state go over
    triple = [study(s["run"], mult=3) for s in hand]
    for s in triple:
        faults.extend(s["faults"])
    off3 = [s["run"] for s in triple if s["h1"] != row_of_the_turn(s) or s["dropped"]]
    say("with the axis 3 n in place of n on the %d runs of the list: bundles dropped: %d; runs whose h1 differ from the row of their turn: %d"
        % (len(triple), sum(len(s["dropped"]) for s in triple), len(off3)))
    # the open run: the method on a space whose answer is known
    good = 0
    for run in OPEN_RUNS:
        o = study(run, closed=False)
        faults.extend("open " + f for f in o["faults"])
        ok = (not o["dropped"]) and o["h1"].get("W0") == 1 and o["ab"].count(0) == 1
        good += ok
        if not ok:
            faults.append("open run %s: the trivial line does not give 1" % run)
        say("open run %-4s |ab| = %-14s h1: %s" % (run, fmt_ab(o["ab"]), "  ".join("%s = %d" % (k, o["h1"][k]) for k in COLUMNS if k in o["h1"])))
    say("open runs: the trivial line has h1 = 1 = the rank of the first homology on %d of the %d" % (good, len(OPEN_RUNS)))
    return lines, faults, studies


def main():
    lines, faults, _ = compute()
    for ln in lines:
        print("DECISIVE: " + ln)
    if faults:
        for f in faults[:12]:
            print("A TEST OF THE METHOD FAILED: " + f)
        print("tests of the method that failed: %d" % len(faults))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
