"""Q0201, banking seat V1 (fam1-v1-unset-04): this seat's own check of the complete-cusp Dirac operator.

1. The Dirac operator of dt^2 + exp(-2t)(dx^2 + dy^2), built from the Levi-Civita connection of the frame (d_t, e^t d_x,
   e^t d_y) by the Koszul formula, the spin connection fixed by compatibility with Clifford multiplication, gamma_a = i
   sigma_a (gamma^2 = -1); on psi = e^t u exp(2 pi i xi.x) w it becomes e^t C (d_t + e^t A) u with C = gamma_0; its square.
2. The tail bound for a gap a. 3. Weyl sequences on a zero mode. 4. The figure-eight group's H_1 and peripheral words.
--control freezes the warp (e^t -> 1) in the conjugated operator; the square's linear term and the tail bound fail: exit 1.
"""
import sys
import itertools
import sympy as sp

CONTROL = "--control" in sys.argv[1:]
fails = []
I = sp.I


def check(ok, what):
    if not ok:
        fails.append(what)


t, x, y = sp.symbols("t x y", real=True)
xi1, xi2 = sp.symbols("xi1 xi2", real=True)
coords = (t, x, y)
# frame vector fields as component lists on (t, x, y)
E = [[1, 0, 0], [0, sp.exp(t), 0], [0, 0, sp.exp(t)]]


def bracket(a, b):
    return [sp.simplify(sum(E[a][k] * sp.diff(E[b][m], coords[k]) - E[b][k] * sp.diff(E[a][m], coords[k]) for k in range(3)))
            for m in range(3)]


def in_frame(vec):
    """components of a vector field in the frame (the frame is diagonal)"""
    return [sp.simplify(vec[m] / E[m][m]) for m in range(3)]


C = [[[in_frame(bracket(a, b))[c] for c in range(3)] for b in range(3)] for a in range(3)]   # [e_a, e_b] = C_ab^c e_c
# Koszul, orthonormal frame: G[a][b][c] = g(nabla_{e_a} e_b, e_c) = (C_abc - C_bca + C_cab) / 2
G = [[[sp.simplify((C[a][b][c] - C[b][c][a] + C[c][a][b]) / 2) for c in range(3)] for b in range(3)] for a in range(3)]
check(all(sp.simplify(G[a][b][c] + G[a][c][b]) == 0 for a in range(3) for b in range(3) for c in range(3)),
      "connection not metric")
s = [sp.Matrix([[1, 0], [0, -1]]), sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -I], [I, 0]])]
gam = [I * m for m in s]                                             # gamma_0, gamma_1, gamma_2 with gamma^2 = -1
check(all((gam[a] * gam[b] + gam[b] * gam[a] + 2 * (1 if a == b else 0) * sp.eye(2)).is_zero_matrix
          for a in range(3) for b in range(3)), "Clifford relations")


def Omega(a, sign):
    return sign * sp.Rational(1, 4) * sum((G[a][b][c] * gam[b] * gam[c] for b in range(3) for c in range(3)), sp.zeros(2))


# compatibility [Omega_a, gamma_b] = sum_c G_abc gamma_c fixes the sign of the spin connection
good = [sg for sg in (1, -1) if all(sp.simplify(Omega(a, sg) * gam[b] - gam[b] * Omega(a, sg)
                                                - sum((G[a][b][c] * gam[c] for c in range(3)), sp.zeros(2))).is_zero_matrix
                                    for a in range(3) for b in range(3))]
check(len(good) == 1, "spin connection sign not fixed: %s" % good)
sg = good[0] if good else 1

u1, u2 = sp.Function("u1")(t), sp.Function("u2")(t)
uvec = sp.Matrix([u1, u2])
phase = sp.exp(2 * sp.pi * I * (xi1 * x + xi2 * y))
psi = sp.exp(t) * uvec * phase


def D(f):
    out = sp.zeros(2, 1)
    for a in range(3):
        deriv = sp.Matrix([sum(E[a][k] * sp.diff(f[r], coords[k]) for k in range(3)) for r in range(2)])
        out += gam[a] * (deriv + Omega(a, sg) * f)
    return out


warp = sp.exp(t) if not CONTROL else sp.Integer(1)
Cm = gam[0]
A = sp.simplify(-Cm * (gam[1] * 2 * sp.pi * I * xi1 + gam[2] * 2 * sp.pi * I * xi2))   # C^-1 = -C
target = sp.exp(t) * Cm * (uvec.diff(t) + sp.exp(t) * A * uvec) * phase
check(sp.simplify(D(psi) - target).is_zero_matrix, "D(e^t u) != e^t C (d_t + e^t A) u")
check((Cm * Cm + sp.eye(2)).is_zero_matrix and sp.simplify(Cm * A + A * Cm).is_zero_matrix and
      sp.simplify(A - A.H).is_zero_matrix, "C^2 = -1, CA + AC = 0, A Hermitian")
check(sp.simplify(A * A - 4 * sp.pi ** 2 * (xi1 ** 2 + xi2 ** 2) * sp.eye(2)).is_zero_matrix, "A^2")


def Dc(f):
    return Cm * (f.diff(t) + warp * A * f)


sq = sp.simplify(Dc(Dc(uvec)) - (-uvec.diff(t, 2) + sp.exp(2 * t) * A * A * uvec - sp.exp(t) * A * uvec))
check(sq.is_zero_matrix, "square != -d_t^2 + e^{2t} A^2 - e^t A")

# 2. tail bound: with s = e^t |mu| >= 2, s^2 - s >= s^2 / 2, so e^{2t} mu^2 - e^t |mu| >= (a^2 / 2) e^{2t} for |mu| >= a
S = sp.symbols("S", positive=True)
check(sp.factor(S ** 2 - S - S ** 2 / 2) == S * (S - 2) / 2, "tail algebra")
a = sp.Rational(1, 20)
R = sp.log(2 / a)                                                    # a e^R = 2
mus = [a, 2 * a, sp.Rational(1, 3), 1, 5]
w = sp.exp(R) if not CONTROL else sp.Integer(1)
tail_ok = all(sp.simplify(w ** 2 * mu ** 2 - w * mu - a ** 2 / 2 * sp.exp(2 * R)) >= 0 for mu in mus)
check(tail_ok, "tail bound (a^2/2) e^{2R} fails at R = log(2/a)")

# 3. Weyl sequences on A v = 0, C v = s i v: u_n = chi((t - c_n)/n) exp(-s i lam t) v; (C d_t - lam) u_n = s i chi' ... v
lam, n, cn = sp.symbols("lam n c_n", positive=True)
sv = sp.symbols("s_v")
r = sp.symbols("r", real=True)
chi = (1 - r ** 2) ** 4
v = sp.Matrix([1, 0])                                               # C v = i v for C = i sigma_3, so s = +1
check((Cm * v - I * v).is_zero_matrix, "C v")
un = chi.subs(r, (t - cn) / n) * sp.exp(-I * lam * t) * v
res = sp.simplify(Cm * un.diff(t) - lam * un - I * sp.diff(chi.subs(r, (t - cn) / n), t) * sp.exp(-I * lam * t) * v)
check(res.is_zero_matrix, "Weyl residual formula")
ratio = sp.sqrt(sp.integrate(sp.diff(chi, r) ** 2, (r, -1, 1)) / sp.integrate(chi ** 2, (r, -1, 1)))
weyl = [sp.nsimplify(ratio / k) for k in (10, 100, 1000)]

# 4. the figure-eight group <a, b | a b^-1 a^-1 b a = b a b^-1 a^-1 b> (two meridians): H_1 and peripheral words, in the
# parabolic representation a = [[1,1],[0,1]], b = [[1,0],[-w,1]], w^2 + w + 1 = 0, exact in Z[w] (pairs p + q w)
def mul(P, Q):
    def m(u_, v_):
        return (u_[0] * v_[0] - u_[1] * v_[1], u_[0] * v_[1] + u_[1] * v_[0] - u_[1] * v_[1])

    def ad(u_, v_):
        return (u_[0] + v_[0], u_[1] + v_[1])
    return tuple(tuple(ad(m(P[i][0], Q[0][j]), m(P[i][1], Q[1][j])) for j in range(2)) for i in range(2))


one, zero = (1, 0), (0, 0)
ma = ((one, one), (zero, one))
mai = ((one, (-1, 0)), (zero, one))
mb = ((one, zero), ((0, -1), one))
mbi = ((one, zero), ((0, 1), one))
gen = {"a": ma, "A": mai, "b": mb, "B": mbi}


def word(wd):
    M = ((one, zero), (zero, one))
    for ch in wd:
        M = mul(M, gen[ch])
    return M


check(word("aBAba") == word("baBAb"), "figure-eight relation fails in the representation")
rel_ab = [("aBAba".count("a") - "aBAba".count("A")) - ("baBAb".count("a") - "baBAb".count("A")),
          ("aBAba".count("b") - "aBAba".count("B")) - ("baBAb".count("b") - "baBAb".count("B"))]
check(rel_ab == [1, -1], "abelianized relator %s" % rel_ab)        # a = b in H_1: H_1 = Z, generated by a meridian
# words up to length 8 commuting with a, not +-a^m: their exponent sums
found = {}
for L in range(1, 9):
    for wd in itertools.product("aAbB", repeat=L):
        wd = "".join(wd)
        if any(wd[i] + wd[i + 1] in ("aA", "Aa", "bB", "Bb") for i in range(L - 1)):
            continue
        M = word(wd)
        if mul(M, ma) != mul(ma, M):
            continue
        if M[1][0] != zero or M[0][1][1] == 0:                   # skip +-a^m (upper entries in Z)
            continue
        es = wd.count("a") - wd.count("A") + wd.count("b") - wd.count("B")
        found.setdefault(es, wd)
peri = sorted(found)
check(0 in found, "no peripheral word with exponent sum 0 up to length 8")

mult = [8, 0, 0, 0]                                                 # Q0008 compensated counts (read, as in Q0180)
spectra = ["essential spectrum R" if m > 0 else "compact resolvent" for m in mult]

print("DECISIVE: on dt^2 + e^{-2t} g_T (Koszul, spin sign %+d by Clifford compatibility) D(e^t u) = e^t C (d_t + e^t A) u, "
      "C^2 = -1, CA + AC = 0, A = 2 pi xi-linear Hermitian, square -d_t^2 + e^{2t} A^2 - e^t A: %s"
      % (sg, "holds" if not any(k in f for f in fails for k in ("square", "D(e^t")) else "fails"))
print("DECISIVE: tail bound e^{2R} mu^2 - e^R |mu| >= (a^2/2) e^{2R} at a e^R = 2 for |mu| >= a: %s; Weyl residual ratio "
      "%s / n (n = 10, 100, 1000: %s)" % ("holds" if tail_ok else "fails", ratio, ", ".join(str(q) for q in weyl)))
print("DECISIVE: figure-eight relation exact in Z[w]; H_1 = Z (a = b); words commuting with a, not +-a^m, up to length 8, "
      "exponent sums %s (e.g. %s at 0)" % (peri, found.get(0)))
print("DECISIVE: per case (Q0008 counts %s, read): %s" % (mult, "; ".join(spectra)))
if fails:
    for f in fails[:10]:
        print("FAIL:", f)
    sys.exit(1)
print("all checks hold")
