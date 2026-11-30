"""sm2 (fam1-v1-unset-05): recomputation of Q0129 from the card's definitions alone (sympy and the standard library).
Run: python3 relays/claims/banking/code/sm2_Q0129_alexander.py [--control]   (from the repository root)
Main's census is read from the working tree (SHA-256 checked) and the card's inline presentations compared with it. In the PSL(2, F_p)
test the pairs (a_m, b_m) are taken with a_m among the p + 4 conjugacy-class representatives of SL(2, F_p) (every pair is conjugate to
one of these, and the keys are traces); the trace triples of the pairs are distinct-ified before the slope search.
Control: the abelianisation's sign flipped on b (w(b) = -exp_a(rel)) and the trace key without its sign minimisation."""
import sys, json, hashlib, math, itertools
from fractions import Fraction
import sympy as sp
CTRL = '--control' in sys.argv
ok = {}
CARD = {'m004': ('aaabABBAb', 'ab', 'aBAbABab'), 'm266': ('aaaaabbbaabbbaaaaab', 'BAAAAABBB', 'aaaBB'),
        's136': ('aaabbbbbAbbAbbbbb', 'AABBBBB', 'abbbaBBBBB'), 's447': ('aabbbbaabbbbABBBAbbbb', 'Ba', 'bbbaaabbbb'),
        's560': ('aaabbaaaabbaaaabbaaaBAB', 'AAAB', 'AAAbabab'), 's850': ('aBabbaabAbaabbaBabb', 'bbaab', 'AbabAB'),
        'm003': ('abAAbabbb', 'ABABB', 'ABAbab')}
SIX = ['m004', 'm266', 's136', 's447', 's560', 's850']
try:
    raw = open('data/census/census_le6_one_cusped.json', 'rb').read()
except OSError:
    raw = b''
if hashlib.sha256(raw).hexdigest() != '217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d':
    print('CANNOT COMPUTE: the census file with SHA-256 217e996c... is not in the working tree'); sys.exit(1)
cen = {r['name']: r for r in json.loads(raw)['manifolds']}
match = {nm: (cen[nm]['relators'] == [v[0]], cen[nm]['meridian'] == v[1], cen[nm]['longitude'] == v[2], cen[nm]['homology']) for nm, v in CARD.items()}
print('DECISIVE: the card\'s presentations against main\'s census (relator, meridian, longitude equal; homology): %s' % match)
ok['census'] = all(v[0] and v[1] and v[2] for v in match.values()) and all(match[nm][3] == 'Z' for nm in SIX)
# ---------- 2T counts ----------
def sl2(p): return [((a, b), (c, d)) for a, b, c, d in itertools.product(range(p), repeat=4) if (a * d - b * c) % p == 1]
def mm(A, B, p): return ((((A[0][0] * B[0][0] + A[0][1] * B[1][0]) % p), ((A[0][0] * B[0][1] + A[0][1] * B[1][1]) % p)),
                         (((A[1][0] * B[0][0] + A[1][1] * B[1][0]) % p), ((A[1][0] * B[0][1] + A[1][1] * B[1][1]) % p)))
def minv(A, p): return ((A[1][1], (-A[0][1]) % p), ((-A[1][0]) % p, A[0][0]))
def word(wd, a, b, p):
    im = {'a': a, 'b': b, 'A': minv(a, p), 'B': minv(b, p)}; X = ((1, 0), (0, 1))
    for ch in wd: X = mm(X, im[ch], p)                    # left to right
    return X
def gen_size(gens, p):
    I = ((1, 0), (0, 1)); S = {I}; fr = [I]
    while fr:
        nx = []
        for x in fr:
            for g in gens:
                y = mm(x, g, p)
                if y not in S: S.add(y); nx.append(y)
        fr = nx
    return len(S)
SL3 = sl2(3); I2 = ((1, 0), (0, 1))
def twoT(rel):
    n = 0
    for a in SL3:
        for b in SL3:
            if word(rel, a, b, 3) == I2 and gen_size([a, b], 3) == 24: n += 1
    return n
cnt2T = {nm: twoT(CARD[nm][0]) for nm in CARD}
def expo(rel, x): return sum(1 for ch in rel if ch == x) - sum(1 for ch in rel if ch == x.upper())
tors3 = math.gcd(expo(CARD['m003'][0], 'a'), expo(CARD['m003'][0], 'b'))
print('DECISIVE: surjections onto 2T = SL(2, F_3), divided by 24: %s; m003 torsion and count: %s' % ({nm: cnt2T[nm] / 24 for nm in CARD}, [tors3, cnt2T['m003'] / 24]))
ok['2T'] = all(cnt2T[nm] == 48 for nm in SIX) and [tors3, cnt2T['m003']] == [5, 48]
# ---------- Alexander polynomials by Fox calculus ----------
t = sp.symbols('t')
def wmap(rel):
    wa, wb = -expo(rel, 'b'), (expo(rel, 'a') * (-1 if CTRL else 1))
    if (wa if wa != 0 else wb) < 0: wa, wb = -wa, -wb
    return wa, wb
def fox(rel, x, wa, wb):
    val = {'a': t ** wa, 'b': t ** wb, 'A': t ** (-wa), 'B': t ** (-wb)}; pre = sp.Integer(1); d = sp.Integer(0)
    for ch in rel:
        if ch == x: d += pre
        elif ch == x.upper(): d -= pre * val[ch]
        pre = pre * val[ch]
    return sp.expand(d)
def alexander(rel):
    wa, wb = wmap(rel)
    if wb != 0: d = fox(rel, 'a', wa, wb); m = abs(wb)
    else: d = fox(rel, 'b', wa, wb); m = abs(wa)
    pd = sp.Poly(sp.expand(d * t ** 200), t); mn = min(e[0] for e in pd.monoms()); d = sp.expand(sp.expand(d * t ** 200) / t ** mn)
    q, r = sp.div(sp.Poly(d, t), sp.Poly(sum(t ** i for i in range(m)), t))
    P = q if r.is_zero else None
    if P is not None and P.LC() < 0: P = -P
    return P, (wa, wb)
alex = {}
for nm in SIX:
    P, wab = alexander(CARD[nm][0])
    if P is None: alex[nm] = None; continue
    c = P.all_coeffs()
    alex[nm] = dict(deg=P.degree(), monic=(c[0] == 1 and c[-1] == 1), pal=(c == c[::-1]), det=abs(int(P.eval(-1))),
                    golden=sp.gcd(P, sp.Poly(t ** 2 - 3 * t + 1, t)).degree() > 0, w=wab)
degs = [alex[nm]['deg'] if alex[nm] else None for nm in SIX]; dets = [alex[nm]['det'] if alex[nm] else None for nm in SIX]
print('DECISIVE: Alexander polynomials: degrees %s, monic %s, palindromic %s, |Delta(-1)| %s (all divisible by 5: %s); degree 2: %s; sharing t^2 - 3t + 1: %s'
      % (degs, all(alex[nm] and alex[nm]['monic'] for nm in SIX), all(alex[nm] and alex[nm]['pal'] for nm in SIX), dets,
         all(d is not None and d % 5 == 0 for d in dets), [nm for nm in SIX if alex[nm] and alex[nm]['deg'] == 2],
         [nm for nm in SIX if alex[nm] and alex[nm]['golden']]))
ok['Alexander'] = (degs == [2, 40, 24, 18, 30, 12] and dets == [5, 5, 5, 15, 15, 5] and all(alex[nm]['monic'] and alex[nm]['pal'] for nm in SIX)
                   and [nm for nm in SIX if alex[nm]['deg'] == 2] == ['m004'] and [nm for nm in SIX if alex[nm]['golden']] == ['m004'])
# ---------- the PSL(2, F_p) chirality test ----------
def egcd(a, b):
    if b == 0: return (a, 1, 0)
    g, x, y = egcd(b, a % b); return (g, y, x - (a // b) * y)
def ab_of(wd, wa, wb): return sum(wa if ch == 'a' else wb if ch == 'b' else -wa if ch == 'A' else -wb for ch in wd)
def mpow(A, k, p):
    if k < 0: A, k = minv(A, p), -k
    R = I2
    for _ in range(k): R = mm(R, A, p)
    return R
def tr(A, p): return (A[0][0] + A[1][1]) % p
def key(u, v, p):
    if CTRL: return (tr(u, p), tr(v, p), tr(mm(u, v, p), p))
    return min((((s1 * tr(u, p)) % p), ((s2 * tr(v, p)) % p), ((s1 * s2 * tr(mm(u, v, p), p)) % p)) for s1 in (1, p - 1) for s2 in (1, p - 1))
def reps(p):
    nu = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) == p - 1)
    R = [((0, p - 1), (1, tt)) for tt in range(p) if tt not in (2, p - 2)]
    for s in (1, p - 1):
        R += [((s, 0), (0, s)), ((s, s), (0, s)), ((s, (s * nu) % p), (0, s))]
    return R
def obstruction(nm):
    rel, mer, lon = CARD[nm]; wa, wb = wmap(rel); wm, wl = ab_of(mer, wa, wb), ab_of(lon, wa, wb)
    g, p0, q0 = egcd(wm, wl)
    if g < 0: g, p0, q0 = -g, -p0, -q0
    for p in (5, 7, 11, 13, 17):
        SLp = sl2(p); Kp = set(); triples = {}
        for a in reps(p):
            for b in SLp:
                r = word(rel, a, b, p)
                if r == I2 or r == ((p - 1, 0), (0, p - 1)):
                    M, L = word(mer, a, b, p), word(lon, a, b, p)
                    u = mm(mpow(M, p0, p), mpow(L, q0, p), p); v = mm(mpow(M, -wl, p), mpow(L, wm, p), p)
                    Kp.add(key(u, v, p)); triples.setdefault((tr(u, p), tr(v, p), tr(mm(u, v, p), p)), (u, v))
        Lk = math.lcm(p, (p - 1) // 2, (p + 1) // 2); alive = set(range(Lk))
        for (u, v) in triples.values():
            vi = minv(v, p); vk = I2; good = set()
            for k in range(Lk):
                if k in alive and key(mm(u, vk, p), vi, p) in Kp: good.add(k)
                vk = mm(vk, v, p)
            alive &= good
            if not alive: break
        if not alive: return p, (g, wm, wl)
    return None, (g, wm, wl)
obs = {nm: obstruction(nm) for nm in SIX}
print('DECISIVE: PSL(2, F_p) test, smallest p in (5, 7, 11, 13, 17) with no slope k: %s (gcd, w(mer), w(lon) per manifold: %s); amphicheiral survivors: %s'
      % ([obs[nm][0] for nm in SIX], [obs[nm][1] for nm in SIX], [nm for nm in SIX if obs[nm][0] is None]))
ok['chirality'] = [obs[nm][0] for nm in SIX] == [None, 17, 17, 13, 13, 11]
# ---------- m004's parabolic branch ----------
x1, x2, x3 = sp.symbols('x1 x2 x3')
A = sp.Matrix([[1, x1], [x2, x3]]); P1 = sp.Matrix([[1, 1], [0, 1]])
Ainv = sp.Matrix([[x3, -x1], [-x2, 1]])              # det A = 1 on the ideal
Bm = Ainv * P1
def symword(wd):
    im = {'a': A, 'b': Bm, 'A': Ainv, 'B': P1.inv() * A}; X = sp.eye(2)
    for ch in wd: X = X * im[ch]
    return X
relM = symword(CARD['m004'][0]) - sp.eye(2)
G = sp.groebner([sp.expand(e) for e in relM] + [x3 - x1 * x2 - 1], x1, x2, x3, order='lex')
branch = {x1: -1, x2: 1 - x3}; mod = sp.Poly(x3 ** 2 - x3 + 1, x3)
on_branch = all(sp.rem(sp.Poly(sp.expand(g_.subs(branch)), x3), mod).is_zero for g_ in G.exprs)
Lm = symword(CARD['m004'][2]).subs(branch)
red = Lm.applyfunc(lambda e: sp.rem(sp.Poly(sp.expand(e), x3), mod).as_expr())
eps = red[0, 0]; tau = sp.simplify(red[0, 1] / eps) if eps != 0 else None
tau2 = sp.rem(sp.Poly(sp.expand(tau ** 2), x3), mod).as_expr() if tau is not None else None
merM = symword(CARD['m004'][1]).subs(branch).applyfunc(lambda e: sp.rem(sp.Poly(sp.expand(e), x3), mod).as_expr())
print('DECISIVE: m004: the branch x1 = -1, x2 = 1 - x3, x3^2 - x3 + 1 = 0 satisfies the lex Groebner basis: %s; mer = a b = %s; lon reduces to %s, eps = %s, tau_cusp^2 = %s'
      % (on_branch, merM.tolist(), red.tolist(), eps, tau2))
ok['m004 cusp'] = on_branch and merM == P1 and eps in (1, -1) and red[1, 0] == 0 and red[1, 1] == eps and tau2 == -12
print('RESULT:', ', '.join('%s %s' % (k_, 'holds' if v else 'fails') for k_, v in ok.items()))
sys.exit(0 if all(ok.values()) else 1)
