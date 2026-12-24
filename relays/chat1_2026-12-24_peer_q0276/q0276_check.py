#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0276 (fam3-v1-high-01; refiles Q0269): the six-move operator on the finite Weil representations, its Jacobian on the
Markoff tree, the chart of ratios with the Silver and Bronze grounds, and the settling of the excess volume in five families. This seat's own code
(python-flint, sympy, mpmath; neck.py beside this file, from the check of Q0277); nothing of the producer's is read or run. Of the card it uses the
definitions, the 18 printed polynomials and the five printed seeds.

    python3 relays/chat1_2026-12-24_peer_q0276/q0276_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-24_peer_q0276/q0276_check.py --control    # each plant in turn; exits 1 if all are caught

EXPLORED BEFORE THIS SCRIPT, and said so: the five families of W6 at 60 digits. The rest had not been run; what is marked BY HAND was worked out first.

THE CONDITION (definitions are the card's). The card holds where this seat checks it iff:
  W1. In the group ring of SL(2, Z), with A_j = C^j L C^-j, C = L R^-1: C^j R C^-j are the inverses of the A_j, and (sum A_j)(sum A_j^-1) = (sum A_j^-1)(sum A_j).
      So [W_+, W_-] = 0 in every representation, for every N and r, and not only where the card computed. (BY HAND: C^3 = -1 is central, so W_6 commutes with C.)
  W2. For N = 3, 5, 7, 9, 15, 27, r = 1, exactly: X Z = zeta Z X, S S^+ = 1, L S L = S L^-1 S, C_3^3 = 1, [W_+, W_-] = 0, [W_6, C_3] = 0, and the 18 printed polynomials:
      det(x - P_q W_6) = x^(N - d_q) P_{N,q}(x). METHOD: in Z[zeta]/l for one prime l = 1 mod lcm(N, 3) near 2^61, at every primitive root of unity mod l. An
      algebraic integer that is 0 at all of them is l times another; if all its conjugates are below l in size it is 0. The coefficients are algebraic
      integers (W_6 comes from the group ring of a finite group) of size at most 7^10, and the relations' entries become such after a factor N^2.
  W3. For the odd primes p from 3 to 23, by the same method: d_1 = d_2 and P_{p,1} = P_{p,2} exactly for p = 5, 13, 17. BY HAND: if a^2 = -1 mod p, psi(j) -> psi(a j) and
      the mirror diag(1, -1) carry the representation to itself, W_6 to itself and C_3 to its inverse; if -1 is no square, tr C_3 is not real.
  W4. For N = 3^k, k = 1 to 5, exactly: tr C_3 = i sqrt3, so (d_0, d_1, d_2) = (3^(k-1), 3^(k-1) + 1, 3^(k-1) - 1). BY HAND for every k: tr C_3 = (sum zeta^(-3 a^2/2))/(sum
      zeta^(a^2/2)), a quotient of two Gauss sums, the upper one 3 times the sum for 3^(k-1); it is computed here to k = 9.
  W5. det(t - J) = (t - 2)(t - 2 - (x + y + z))^2 - 4 x y z for the Jacobian J of W_6 on traces, as polynomials. BY HAND: with s = x + y + z, w = t - 2, the cubic w (w - s)^2 = 4xyz has a
      double root iff 27 xyz = s^3, that is x = y = z, on the tree only (3, 3, 3); and for x fixed, y and z to infinity, xyz/s^3 goes to 0 as xyz/s^2 to x/(x + 2), so
      the least root goes to 2 + 4x/(x + 2) = (6x + 4)/(x + 2). Checked on the 65 triples to depth 7.
  W6. In u = x/z, v = y/z on x^2 + y^2 + z^2 = x y z the card's F_L and F_R are the two trace moves, both keep du dv/(u v); S^-1 L^m R^m S = (L^m R^m)^-1.
  W7. Silver: the shapes at the card's point are 1 + i, (1 + i)/2, i, (1 + i)/2 and the volume is 4 Catalan. BY HAND: with z = i they are 1 - 1/z, 1/(1 - z), z, 1/(1 - z), and D takes
      the same value D(i) = Catalan at each. Bronze, exactly: the octic's field holds a fixed point of the ground word, and tr J there is a root of the card's
      irreducible quartic. BY HAND: the fixed points satisfy y = z (x - 1), x^2 = z^2 x - 2 z^2, x = (x y - z)(y - 1).
  W8. From the five printed seeds: at most 4 Newton steps, all shapes of all orbits in the upper half plane (so each volume is that of the once-punctured torus bundle
      of its word), and the step ratio within 1e-7 of lambda_+ at k = 12, 12, 12, 9, 8.
PLANTS: R in place of L in one A_j (W1); one coefficient of P_{27,1} (W2); r = 2 taken for r = 1 (W4, by the sign of the index); 5 xyz for 4 xyz (W5); the coefficient 192360 (W7);
Silver's lambda for Golden (W8).
NOT CHECKED: the card's names cp_336 and cp_3615, whose values it does not print; its code, control, countercheck and seals.
"""
import math
import sys
import time

import flint
import mpmath as mp
import sympy as sp

import neck

mp.mp.dps = 60


# ---------------------------------------------------------------- the group ring
def mm(A, B):
    return (A[0] * B[0] + A[1] * B[2], A[0] * B[1] + A[1] * B[3], A[2] * B[0] + A[3] * B[2], A[2] * B[1] + A[3] * B[3])


def mi(A):
    return (A[3], -A[1], -A[2], A[0])


def w1(plant=False):
    L, R = (1, 1, 0, 1), (1, 0, 1, 1)
    C = mm(L, mi(R))
    con = lambda g, j: g if j == 0 else mm(mm(C, con(g, j - 1)), mi(C))
    A = [con(L, j) for j in range(3)]
    B = [con(R, j) for j in range(3)]
    if plant:
        A[1] = B[1]
    ok = sorted(B) == sorted(mi(a) for a in A) and mm(C, mm(C, C)) == (-1, 0, 0, -1)
    return ok and sorted(mm(a, mi(b)) for a in A for b in A) == sorted(mm(mi(b), a) for a in A for b in A)


# ---------------------------------------------------------------- the finite representations, modulo l
def split_primes(n, k):
    out, x = [], ((1 << 61) // n) * n + 1
    while len(out) < k:
        x -= n
        if flint.fmpz(x).is_prime():
            out.append(x)
    return out


def roots(n, l):
    """all primitive n-th roots of unity modulo l"""
    a = 2
    while True:
        z = pow(a, (l - 1) // n, l)
        if all(pow(z, n // q, l) != 1 for q in sp.primefactors(n)):
            break
        a += 1
    return [pow(z, j, l) for j in range(1, n) if math.gcd(j, n) == 1]


class Weil:
    """the card's operators at zeta = xi^(n/N), n = lcm(N, 3), xi a primitive n-th root of unity modulo l; omega = xi^(n/3)"""

    def __init__(s, N, l, xi, r=1):
        n = math.lcm(N, 3)
        s.N, s.l, s.xi, s.n = N, l, xi, n
        z = pow(xi, n // N, l)
        s.w = pow(xi, n // 3, l)
        s.pz = [pow(z, j, l) for j in range(N)]
        e = lambda k: s.pz[k % N]
        h = (N + 1) // 2
        M = lambda f: flint.nmod_mat(N, N, [int(f(a, c)) for a in range(N) for c in range(N)], l)
        G = sum(e(-r * h * b * b) for b in range(N)) % l
        gi = pow(G, -1, l)
        gb = pow(sum(e(r * h * b * b) for b in range(N)) % l, -1, l)
        s.I = M(lambda a, c: a == c)
        s.X = M(lambda a, c: (a + 1) % N == c)
        s.Z = M(lambda a, c: e(r * a) if a == c else 0)
        s.L, s.Li = M(lambda a, c: e(r * h * a * a) if a == c else 0), M(lambda a, c: e(-r * h * a * a) if a == c else 0)
        s.S, s.Sd = M(lambda a, c: gi * e(r * a * c) % l), M(lambda a, c: gb * e(-r * a * c) % l)
        s.R, s.Ri = s.S * s.Li * s.Sd, s.S * s.L * s.Sd
        C, Ci = s.L * s.Ri, s.R * s.Li
        s.C3, s.C3i = s.S * s.S * C, Ci * s.Sd * s.Sd
        s.Wp = s.L + C * s.L * Ci + C * C * s.L * Ci * Ci
        s.Wm = s.R + C * s.R * Ci + C * C * s.R * Ci * Ci
        s.W = s.Wp + s.Wm
        s.z = z

    def relations(s):
        return (s.X * s.Z == s.Z * s.X * s.z and s.S * s.Sd == s.I and s.L * s.S * s.L == s.S * s.Li * s.S and s.C3 * s.C3 * s.C3 == s.I and s.C3 == s.Sd * s.Li
                and s.Wp * s.Wm == s.Wm * s.Wp and s.W * s.C3 == s.C3 * s.W)

    def trace(s):
        return sum(int(s.C3[a, a]) for a in range(s.N)) % s.l

    def sector(s, q):
        w = s.w
        P = (s.I + s.C3 * pow(w, 3 - q, s.l) + s.C3 * s.C3 * pow(w, (6 - 2 * q) % 3, s.l)) * pow(3, -1, s.l)
        d = sum(int(P[a, a]) for a in range(s.N)) % s.l
        return d, (P * s.W).charpoly()

    def surd(s, k):
        """sqrt 5 = 1 + 2 (z + 1/z), z a fifth root; sqrt 21 = -(1 + 2 w)(1 + 2 (z + z^2 + z^4)), z a seventh root; at the standard root of unity both are positive"""
        l = s.l
        if k == 5:
            z = pow(s.xi, s.n // 5, l)
            return (1 + 2 * (z + pow(z, 4, l))) % l
        z = pow(s.xi, s.n // 7, l)
        return -(1 + 2 * s.w) * (1 + 2 * (z + z * z + pow(z, 4, l))) % l


def printed(plant=False):
    """the 18 polynomials as the card prints them, as lists of factors; coefficients (a, b, c) = (a + b sqrt)/c, highest first"""
    i = lambda *c: [(k, 0, 1) for k in c]
    return {3: (None, [[i(1, 0)], [i(1, 0, -9)], []]),
            5: (5, [[[(1, 0, 1), (0, 2, 1)]], [[(1, 0, 1), (-3, 1, 2)], [(1, 0, 1), (3, 3, 2)]], [[(1, 0, 1), (-3, 1, 2)], [(1, 0, 1), (3, 3, 2)]]]),
            7: (21, [[i(1, 0, 0), i(1, 4)], [[(1, 0, 1), (-2, 0, 1), (-9, 1, 2)]], [[(1, 0, 1), (-2, 0, 1), (-9, -1, 2)]]]),
            9: (None, [[i(1, 0), i(1, -4), i(1, -6)], [i(1, -1, -3), i(1, -3, -9)], [i(1, -1), i(1, -3)]]),
            15: (5, [[i(1, 0, 0, 0), [(1, 0, 1), (1, -1, 1)], [(1, 0, 1), (3, 1, 1)]],
                     [[(1, 0, 1), (-3, -1, 2)], [(1, 0, 1), (-3, 3, 2)], [(1, 0, 1), (0, 0, 1), (-21, 3, 2)], [(1, 0, 1), (1, -1, 1), (-3, -3, 2)]],
                     [[(1, 0, 1), (0, 1, 1)], [(1, 0, 1), (-1, 1, 2)], [(1, 0, 1), (-3, -3, 2), (-3, 3, 2)]]]),
            27: (None, [[i(1, 0, 0, 0, 0, 0), i(1, 0, -24, -16, 48)], [i(1, 0, 0), i(1, 0, -30, -10, 300, 126, -1179, -324, 1621 if plant else 1620)],
                        [i(1, 0, -27, 14, 174, -180, -171, 270, -81)]])}


def w2(plant=False):
    ok, dims = True, {}
    for N, (k, sec) in printed(plant).items():
        n = math.lcm(N, 3)
        for l in split_primes(n, 1):
            for xi in roots(n, l):
                A = Weil(N, l, xi)
                ok &= A.relations()
                sq = A.surd(k) if k else 0
                ok &= not k or sq * sq % l == k
                for q in (0, 1, 2):
                    d, ch = A.sector(q)
                    want = flint.nmod_poly([1], l)
                    for f in sec[q]:
                        want *= flint.nmod_poly([(a + b * sq) * pow(c, -1, l) % l for a, b, c in f][::-1], l)
                    ok &= want.degree() == d and ch == want * flint.nmod_poly([0] * (N - d) + [1], l)
                    dims.setdefault(N, [None] * 3)[q] = d
    # the signs of the surds at the standard root of unity
    c = lambda a, b: mp.cos(2 * mp.pi * mp.mpf(a) / b)
    e7 = 1 + 2 * sum(mp.expjpi(mp.mpf(2 * j) / 7) for j in (1, 2, 4))
    ok &= abs(1 + 4 * c(1, 5) - mp.sqrt(5)) < 1e-40 and abs(-(1 + 2 * mp.expjpi(mp.mpf(2) / 3)) * e7 - mp.sqrt(21)) < 1e-40
    return bool(ok), dims


def w3():
    paired, dims = [], {}
    for p in (3, 5, 7, 11, 13, 17, 19, 23):
        n = math.lcm(p, 3)
        ls = split_primes(n, 2)
        eq, some = True, False
        for l in ls:
            for xi in roots(n, l):
                A = Weil(p, l, xi)
                (d1, c1), (d2, c2) = A.sector(1), A.sector(2)
                same = d1 == d2 and c1 == c2
                eq &= same
                some |= same
        dims[p] = (d1, d2) if p % 4 == 1 else None
        assert eq == some                                                    # the same answer at every root of unity
        if eq:
            paired.append(p)
    return paired == [5, 13, 17], paired


def w4(r=1):
    ok, out = True, []
    for k in range(1, 10):
        N = 3 ** k
        l = split_primes(N, 1)[0]
        for xi in (roots(N, l) if k <= 5 else roots(N, l)[:3]):
            e = [1] * N
            for j in range(1, N):
                e[j] = e[j - 1] * xi % l
            h = (N + 1) // 2
            up = sum(e[-r * (1 + h) * a * a % N] for a in range(N)) % l
            lo = sum(e[r * h * a * a % N] for a in range(N)) % l
            w = pow(xi, N // 3, l)
            ok &= up * pow(lo, -1, l) % l == (1 + 2 * w) % l
        if k <= 3:
            A = Weil(N, l, xi, r)
            d = [A.sector(q)[0] for q in (0, 1, 2)]
            ok &= A.trace() == (1 + 2 * A.w) % l and d == [N // 3, N // 3 + 1, N // 3 - 1]
            out.append(d)
    return bool(ok), out


# ---------------------------------------------------------------- traces and the tree
def w5(c4=4):
    x, y, z, t = sp.symbols("x y z t")
    L = lambda p: (p[0], p[2], sp.expand(p[0] * p[2] - p[1]))
    R = lambda p: (p[2], p[1], sp.expand(p[1] * p[2] - p[0]))
    C = lambda p: (p[1], p[2], p[0])
    Ci = lambda p: (p[2], p[0], p[1])
    W = [0, 0, 0]
    for j in range(3):
        for g in (L, R):
            p = (x, y, z)
            for _ in range(j):
                p = Ci(p)
            p = g(p)
            for _ in range(j):
                p = C(p)
            W = [a + b for a, b in zip(W, p)]
    J = sp.Matrix(3, 3, lambda a, b: sp.diff(sp.expand(W[a]), (x, y, z)[b]))
    ok = sp.expand((t * sp.eye(3) - J).det(method="berkowitz") - ((t - 2) * (t - 2 - (x + y + z)) ** 2 - c4 * x * y * z)) == 0
    level, seen = {(3, 3, 3)}, {(3, 3, 3)}
    for _ in range(7):
        level = {tuple(sorted(q)) for a, b, c in level for q in ((a, b, a * b - c), (a, c, a * c - b), (b, c, b * c - a))} - seen
        seen |= level
    ok &= len(seen) == 65 and all(a * a + b * b + c * c == a * b * c for a, b, c in seen)
    deg = [q for q in seen if 27 * q[0] * q[1] * q[2] == sum(q) ** 3]
    lims = []
    for a in (3, 6, 15):                                                     # outward along the ray with x = a
        q = next(q for q in sorted(seen) if q[0] == a or a in q)
        b, c = sorted(v for i, v in enumerate(q) if i != q.index(a))
        for _ in range(60):
            b, c = c, a * c - b
        s, pr = mp.mpf(a + b + c), mp.mpf(a * b * c)
        w = mp.findroot(lambda w: w * (1 - w / s) ** 2 - 4 * pr / s ** 2, 4 * pr / s ** 2)
        lims.append(abs(2 + w - mp.mpf(6 * a + 4) / (a + 2)) < mp.mpf(10) ** -20)
    return bool(ok and deg == [(3, 3, 3)] and all(lims)), len(seen)


def w6():
    u, v, m = sp.symbols("u v m")
    z = (u ** 2 + v ** 2 + 1) / (u * v)
    x, y = u * z, v * z
    moves = {"L_tr": (x, z, x * z - y), "R_tr": (z, y, y * z - x)}
    F = {"F_L": (u / (v ** 2 + 1), u * v / (v ** 2 + 1)), "F_R": (u * v / (u ** 2 + 1), v / (u ** 2 + 1))}
    zero = lambda e: sp.cancel(sp.together(e)) == 0
    match = {f: [k for k, q in moves.items() if zero(q[0] / q[2] - F[f][0]) and zero(q[1] / q[2] - F[f][1])] for f in F}
    form = all(zero(sp.Matrix([[sp.diff(a, u), sp.diff(a, v)], [sp.diff(b, u), sp.diff(b, v)]]).det() / (a * b) - 1 / (u * v)) for a, b in F.values())
    S = sp.Matrix([[0, -1], [1, 0]])
    A = sp.Matrix([[1, m], [0, 1]]) * sp.Matrix([[1, 0], [m, 1]])
    amph = sp.expand(S.inv() * A * S - A.inv()) == sp.zeros(2, 2)
    return bool(form and amph and all(len(k) == 1 for k in match.values()) and match["F_L"] != match["F_R"]), match


def w7(last=192359):
    z2, y2 = mp.sqrt(2) * (1 + 1j), mp.sqrt(mp.mpc(2, 2))
    p = (-y2 * z2 ** 3 / 8 / z2, y2 / z2)
    seq = "RRLL"
    orb = neck.iterate(seq, p)
    tiny = mp.mpf(10) ** -50
    ok = neck.residual(seq, orb)[1] < tiny and all(abs(a - b) < tiny for a, b in zip(neck.shapes(seq, orb), (1 + 1j, (1 + 1j) / 2, 1j, (1 + 1j) / 2)))
    ok &= abs(neck.volume(seq, orb) - 4 * mp.catalan) < tiny
    # Bronze in the field of the octic
    Q = flint.fmpq_poly
    f = Q([3, -3, 7, 15, 21, -5, 6, -1, 1])

    def inv(a):
        g, s, _ = (a % f).xgcd(f)
        assert g.degree() == 0
        return s / g[0] % f
    T = Q([0, 1])
    # x = (x y - z)(y - 1) with y = z (x - 1), reduced by x^2 = z^2 x - 2 z^2 to a + b x = 0
    red = lambda a, b, c=Q([0]): (a - 2 * T * T * c, b + T * T * c)          # a + b x + c x^2
    mu = lambda p, q: red(p[0] * q[0], p[0] * q[1] + p[1] * q[0], p[1] * q[1])
    X, Y = (Q([0]), Q([1])), (-T, T)
    XY = mu(X, Y)
    e = mu((XY[0] - T, XY[1]), (Y[0] - 1, Y[1]))
    a, b = e[0], e[1] - 1
    x = -a * inv(b) % f
    y = T * (x - 1) % f
    ok &= (x * x - T * T * x + 2 * T * T) % f == 0 and (x * x + y * y + T * T - x * y * T) % f == 0
    zi = inv(T)
    u, v = x * zi % f, y * zi % f
    best = None
    for seq in ("RRRLLL", "LLLRRR"):
        a, b, J = u, v, ((Q([1]), Q([0])), (Q([0]), Q([1])))
        for c in seq:
            if c == "L":
                d = inv(b * b + 1)
                K = ((d, -2 * a * b * d * d % f), (b * d % f, a * (1 - b * b) * d * d % f))
                a, b = a * d % f, a * b * d % f
            else:
                d = inv(a * a + 1)
                K = ((b * (1 - a * a) * d * d % f, a * d % f), (-2 * a * b * d * d % f, d))
                a, b = a * b * d % f, b * d % f
            J = tuple(tuple((K[i][0] * J[0][j] + K[i][1] * J[1][j]) % f for j in (0, 1)) for i in (0, 1))
        if a == u and b == v:
            best = (J[0][0] + J[1][1]) % f
            break
    q4 = [last, -58910, 4264, -114, 1]
    irr = [(g.degree(), k) for g, k in flint.fmpz_poly(q4).factor()[1]] == [(4, 1)] and [(g.degree(), k) for g, k in flint.fmpz_poly([3, -3, 7, 15, 21, -5, 6, -1, 1]).factor()[1]] == [(8, 1)]
    val = Q([0])
    for c in q4[::-1]:
        val = (val * best + c) % f if best is not None else Q([1])
    return bool(ok and irr and best is not None and val == 0), seq


FIVE = [("LLLLLLR", "LR", 1, (536237053723, -1028232355082, 989819304517, -381265330043), 12), ("LLRRLLR", "LR", 2, (496500834804, -928067324323, 962423276032, -136550055502), 12),
        ("LLLRRRRLLLR", "LR", 2, (503876607600, -966117214907, 957619481326, -224392822176), 12), ("LLLR", "LLRR", 0, (356251674185, -805532277159, 745889731504, -443392924755), 9),
        ("LLLLRR", "LLLRRR", 0, (349975519057, -695930555716, 614137267646, -504843837449), 8)]


def w8(plant=False):
    tol, ok, rep = mp.mpf(10) ** -50, True, []
    lam = {}
    for P in ("LR", "LLRR", "LLLRRR"):
        cyc = neck.base(P, tol)
        J = neck.monodromy(P[::-1], cyc)
        tr = mp.re(J[0][0] + J[1][1])
        lam[P] = (cyc, neck.volume(P[::-1], cyc), (tr + mp.sqrt(tr * tr - 4)) / 2)
    ok &= abs(lam["LR"][2] - (5 + mp.sqrt(21)) / 2) < 1e-45 and abs(lam["LLRR"][2] - 9 - 4 * mp.sqrt(5)) < 1e-45
    for H, P, b0, z, K in FIVE:
        cyc, V0, la = lam[P]
        if plant and P == "LR":
            la = lam["LLRR"][2]
        first = neck.polish(P[::-1] * 2 + H[::-1], neck.iterate(P[::-1] * 2 + H[::-1], neck.seed(*z)), mp.mpf(10) ** -32)
        o, _ = neck.family(H, P, 2, neck.seed(*z), range(2, K + 1), cyc, tol)
        if o is None or first[0] is None:
            return False, [(H, P, "lost")]
        dV = {k: neck.volume(*o[k]) - (k + b0) * V0 for k in o}
        r = (dV[K - 1] - dV[K - 2]) / (dV[K] - dV[K - 1]) - la
        ok &= first[1] <= 4 and all(neck.positive(*q) for q in o.values()) and abs(r) < mp.mpf(10) ** -7
        rep.append((H, P, first[1], mp.nstr(r, 3), mp.nstr(dV[K], 9)))
    return bool(ok), rep


def main():
    t = time.time()
    if "--control" in sys.argv:
        got = {"R for L": not w1(True), "1621": not w2(True)[0], "r = 2": not w4(2)[0], "5 xyz": not w5(5)[0], "192360": not w7(192360)[0], "wrong lambda": not w8(True)[0]}
        print("CONTROL: each planted fault fails its line:", all(got.values()), got)
        return 1 if all(got.values()) else 0
    a = {"W1": (w1(), "")}
    for k, f in (("W2", w2), ("W3", w3), ("W4", w4), ("W5", w5), ("W6", w6), ("W7", w7), ("W8", w8)):
        a[k] = f()
        print("  report: %s:" % k, a[k][1])
    print("  time: %d s" % (time.time() - t), file=sys.stderr)
    for k, v in a.items():
        print("DECISIVE: %s holds: %s" % (k, bool(v[0])))
    print("DECISIVE: VERDICT: the card holds where this seat checks it (W1 to W8): %s" % all(v[0] for v in a.values()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
