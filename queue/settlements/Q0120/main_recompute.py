"""Main's recomputation for Q0120's settlement (2026-12-03; P-885). Data-free.

Q0120 (chat1, P-630 at V = 0) split: sm2 ACCEPT, sm3 RETURN. sm3's point: the comparison that carries the verdict
rests on main's B1788 code and Q0109's definition, so it is "not decidable from the card". Those premises are on main,
pinned by hash in the card; reading main's committed code is not barred (M16). So main recomputes the decisive
statements with its own code. The only code shared with the card is B1788's own functions, the card's premise:
tropical.polys and predict, classify.torsion_deg and domain.zero_theta, imported from main's tree after the file
hashes are checked against the card's pins.

Part A, the spectrum, uses main's own enumeration:
- the torus solutions of M^p v = +-v mod Z^2, generated as a group from the columns of (M^p -+ I)^-1;
- the Jacobian of T_m, by sympy from the card's formula;
- y = ln|mu| / (q ln lambda_m) at every point of minimal period q.

Part B, the lines, uses main's own comparison: B1785's 662 lines, B1788's per-line domain, and the sets E of positive
exponents, tested against u {1, 2} and u {1, 2, 3, 6}.

Plain run: prints DECISIVE lines and exits 0. Control (--control): the torus map uses m + 1 while T_m stays, and the
domain's 1/2 is made 1/3. A check then fails and it exits 1.
    python3 -B queue/settlements/Q0120/main_recompute.py [--control]"""
import sys, json, math, hashlib, pathlib, importlib.util
from fractions import Fraction as Fr
import sympy as sp
import mpmath as mp

mp.mp.dps = 40
CTRL = "--control" in sys.argv
ROOT = next(q for q in pathlib.Path(__file__).resolve().parents if (q / "frontier").is_dir() and (q / "GENESIS.md").is_file())
V = ROOT / "frontier/B1788_the_closed_form_of_the_exponents/verification"
PINS = {"tropical.py": "82a0da54bb122908", "classify.py": "dad9bc54cd9f7c0e", "domain.py": "97757824082084dc"}
EXP = ROOT / "frontier/B1785_the_slope_sets_the_exponents/verification/exponents.json"
bad = []


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


for f, h in PINS.items():
    if not sha(V / f).startswith(h):
        bad.append("pin " + f)
if not sha(EXP).startswith("541552c89269f6bc"):
    bad.append("pin exponents.json")
sys.path.insert(0, str(V))


def load(name):
    spec = importlib.util.spec_from_file_location("b1788_" + name, V / (name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


T = load("tropical"); C = load("classify"); D = load("domain")

# ---------------- part A: the spectrum ----------------
PMAX = {1: 6, 2: 6, 3: 6, 4: 5, 5: 4, 6: 4, 7: 3, 8: 3}   # the card's cutoffs; recomputed below from the 3000-point rule


def mul(A, B):
    return [[A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]],
            [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]]]


def mpow(M, p):
    R = [[1, 0], [0, 1]]
    for _ in range(p):
        R = mul(R, M)
    return R


def solutions(M, p, sign):
    """the group {v in R^2/Z^2 : (M^p - sign I) v in Z^2}, generated from the columns of the inverse"""
    P = mpow(M, p)
    A = [[P[0][0] - sign, P[0][1]], [P[1][0], P[1][1] - sign]]
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    if det == 0:
        return None, 0
    inv = [[Fr(A[1][1], det), Fr(-A[0][1], det)], [Fr(-A[1][0], det), Fr(A[0][0], det)]]
    gens = [(inv[0][0] % 1, inv[1][0] % 1), (inv[0][1] % 1, inv[1][1] % 1)]
    seen = {(Fr(0), Fr(0))}
    frontier = [(Fr(0), Fr(0))]
    while frontier:
        nxt = []
        for v in frontier:
            for g in gens:
                w = ((v[0] + g[0]) % 1, (v[1] + g[1]) % 1)
                if w not in seen:
                    seen.add(w); nxt.append(w)
        frontier = nxt
    return seen, abs(det)


def canon(v):
    """v up to +-"""
    a, b = v
    na, nb = (-a) % 1, (-b) % 1
    return min((a, b), (na, nb))


x_, y_, z_ = sp.symbols("x y z")


def U(n, y):
    if n == -1:
        return sp.Integer(0)
    a, b = sp.Integer(0), sp.Integer(1)
    for _ in range(n):
        a, b = b, 2 * y * b - a
    return b


spectra, counts, cutoffs, notper = {}, {}, {}, 0
for m in range(1, 9):
    Tm = sp.Matrix([y_, U(m - 1, y_) * z_ - U(m - 2, y_) * x_, U(m, y_) * z_ - U(m - 1, y_) * x_])
    J = sp.lambdify((x_, y_, z_), Tm.jacobian([x_, y_, z_]), "mpmath")
    F = sp.lambdify((x_, y_, z_), list(Tm), "mpmath")
    Mtor = [[0, 1], [1, m + 1 if CTRL else m]]
    lam = (m + math.sqrt(m * m + 4)) / 2
    pts = set(); pm = 0
    for p in range(1, 7):
        s1, d1 = solutions(Mtor, p, 1); s2, d2 = solutions(Mtor, p, -1)
        if d1 + d2 > 3000:
            break
        pm = p
        for S_ in (s1, s2):
            if S_:
                pts |= {canon(v) for v in S_}
    cutoffs[m] = pm
    counts[m] = len(pts)
    ys_smooth, ys_cone = set(), set()
    for (a, b) in pts:
        P0 = [mp.cos(2 * mp.pi * a), mp.cos(2 * mp.pi * b), mp.cos(2 * mp.pi * (a + b))]
        # minimal period q under T_m
        Pt, q, Jt = list(P0), 0, mp.eye(3)
        while True:
            Jt = mp.matrix(J(*Pt)) * Jt
            Pt = [mp.mpf(t) for t in F(*Pt)]
            q += 1
            if max(abs(Pt[i] - P0[i]) for i in range(3)) < mp.mpf(10) ** -30:
                break
            if q > 400:
                notper += 1
                break
        if q > 400:
            continue
        cone = all(abs(abs(t) - 1) < mp.mpf(10) ** -30 for t in P0) and abs(P0[0] * P0[1] * P0[2] - 1) < mp.mpf(10) ** -30
        ev = mp.eig(Jt)[0]
        ys = set()
        for mu in ev:
            yv = float(mp.log(abs(mu)) / (q * mp.log(lam)))
            ys.add(round(yv, 9) + 0.0)
        (ys_cone if cone else ys_smooth).update(ys)
    spectra[m] = (sorted(ys_smooth), sorted(ys_cone))
print("DECISIVE: A cutoffs p by m (the 3000-point rule):", cutoffs, "against the card's", PMAX, "->",
      cutoffs == PMAX)
print("DECISIVE: A torus points up to +- by m:", counts)
print("DECISIVE: A points not periodic within 400 steps:", notper)
print("DECISIVE: A spectra y (smooth; cone) by m:", spectra)
CARD_COUNTS = {1: 32, 2: 306, 3: 1796, 4: 1754, 5: 862, 6: 1670, 7: 408, 8: 594}
print("DECISIVE: A counts equal the card's:", counts == CARD_COUNTS)
spec_ok = (notper == 0 and counts == CARD_COUNTS and cutoffs == PMAX
           and all(spectra[m] == ([-1.0, 0.0, 1.0], [-2.0, 0.0, 2.0]) for m in spectra))

# ---------------- part B: the lines ----------------
HALF = Fr(1, 3) if CTRL else Fr(1, 2)
P = {rd: T.polys(rd) for rd in ("S", "St")}
rows = json.load(open(EXP))


def line_set(a, b, with_m1, domain=True):
    E = set()
    for sec, (lf, rf) in T.SECTORS.items():
        ql, qr = T.SIXY[lf], T.SIXY[rf]
        if domain and C.torsion_deg(a, b, ql, qr):
            E.add(HALF); continue
        if domain and (D.zero_theta(a, b, ql) or D.zero_theta(a, b, qr)):
            continue
        mu = T.E(ql * a, qr * a)
        for rd in ("S", "St"):
            e2, e3 = T.predict(P[rd], mu)
            E.add(Fr(e2))
            if with_m1:
                E.add(Fr(e3))
    return {e for e in E if e > 0}


def fits(E, Y):
    if not E:
        return False
    for e in E:
        for y in Y:
            u = e / y
            if all((f / u) in Y for f in E):
                return True
    return False


ONE, TOG = {Fr(1), Fr(2)}, {Fr(1), Fr(2), Fr(3), Fr(6)}
res, sets = {}, {}
for with_m1 in (False, True):
    for domain in (True, False):
        one = tog = 0; tog_lines = []
        for r in rows:
            a, b = Fr(r["alpha"]), Fr(r["b"])
            E = line_set(a, b, with_m1, domain)
            if fits(E, ONE):
                one += 1
            if fits(E, TOG):
                tog += 1; tog_lines.append((r["alpha"], r["b"]))
            if with_m1 and domain:
                sets[(r["alpha"], r["b"])] = E
        res[(with_m1, domain)] = (one, tog, tog_lines)
empty = sum(1 for E in sets.values() if not E)
print("DECISIVE: B lines:", len(rows), "; lines with no positive exponent:", empty)
print("DECISIVE: B counts (one direction, together): m2/m3 alone", res[(False, True)][:2], "; with m1/m3",
      res[(True, True)][:2], "; per slope with no domain", res[(False, False)][:2], res[(True, False)][:2])
lines96 = res[(True, True)][2]
slopes = sorted({a for a, _ in lines96}, key=Fr)
by_slope = {a: sum(1 for r in rows if r["alpha"] == a) for a in slopes}
every = all(sum(1 for (a, _) in lines96 if a == s_) == by_slope[s_] for s_ in slopes)
print("DECISIVE: B the lines that pass together: their slopes", slopes, "with", by_slope, "lines; every line of each:",
      every)
allE = set().union(*sets.values())
print("DECISIVE: B one unit for all lines (the union of every line's set in u {1, 2, 3, 6}):", fits(allE, TOG))
lines_ok = (res[(False, True)][:2] == (207, 358) and res[(True, True)][:2] == (46, 96) and slopes == ["0", "1/4", "1/2"]
            and every and not fits(allE, TOG) and empty == 0)
print("DECISIVE: pins", "hold" if not bad else bad)
print("RESULT: spectrum", "holds" if spec_ok else "fails", "; lines", "hold" if lines_ok else "fail")
sys.exit(0 if (spec_ok and lines_ok and not bad) else 1)
