#!/usr/bin/env python3
"""
P-981 (M189) — Exact One-Loop Head Weighting for the Page's Own Matter and Force (N = 2..12).
Strictly 0 of 19. Pre-registered in EXPECT_P981.md (@ bfd29823c).

Tests ALL canonical zero-parameter 1-loop weightings of SU(N) gauge force (dim = N^2 - 1)
against docs/THE_ARGUMENT.md's own matter (Lambda^{even}(C^N), dim = 2^{N-1}):
  W0: Exact algebraic survival window for argmin_{N>=2} [c * 2^{N-1} - (N^2 - 1)] == 5.
  W1: Exact 7D bulk 1-loop Casimir / on-shell polarization count (flat/UV limit & B2113 closed-geodesic loop map).
  W2: Exact 4D low-energy 1-loop Casimir / thermal Stefan-Boltzmann & Coleman-Weinberg weights (n_g = 1..4).
  W3: Exact 4D 1-loop gauge beta-function coefficient b_0(N, n_g) (Dynkin-index loop weight, n_g = 1..4).
  W4: Exact 7D bulk 1-loop heat-kernel a_2(F^2) coefficient for 7D YM + page's 7D spinor*(own spin)*(direction).
"""
import math
import subprocess
from fractions import Fraction
import numpy as np


def argmin_N(c: float, N_max: int = 14):
    vals = [(N, c * (2 ** (N - 1)) - (N * N - 1)) for N in range(2, N_max + 1)]
    best = min(vals, key=lambda x: x[1])
    return best[0], best[1], vals


def dynkin_lambda_even(N: int) -> Fraction:
    """Exact SU(N) Dynkin index T(Lambda^{even}(C^N)) computed directly from Cartan weights H = diag(1, -1, 0, ...)."""
    # For any rep R, Tr_R(H^2) = 2 * T(R) * Tr_fund(H^2) / (2 * (1/2)) = 2 * T(R) since Tr_fund(H^2) = 2 and T(fund) = 1/2!
    # Wait: verify with N=3 fund: H = diag(1, -1, 0) -> Tr_fund(H^2) = 1 + 1 = 2, so T(R) = Tr_R(H^2) / 4!
    # Check: adj of SU(3): roots have H in {+2, -2, +1, +1, -1, -1, 0, 0} -> sum H^2 = 4+4+1+1+1+1 = 12 -> 12/4 = 3 = N! EXACT!
    from itertools import combinations
    tot = 0
    for k in range(0, N + 1, 2):
        for S in combinations(range(N), k):
            w = (1 if 0 in S else 0) - (1 if 1 in S else 0)
            tot += w * w
    return Fraction(tot, 4)


def main():
    print("=" * 94)
    print("W0: EXACT ALGEBRAIC SURVIVAL WINDOW FOR N = 5 AS GLOBAL MINIMUM OF c * 2^(N-1) - (N^2 - 1)")
    print("=" * 94)
    # f(N) = c * 2^(N-1) - (N^2 - 1)
    # f(5) < f(4)  <=>  c*(16 - 8) < 24 - 15  <=>  8c < 9   <=>  c < 9/8 = 1.125
    # f(5) < f(6)  <=>  c*(16 - 32) < 24 - 35 <=> -16c < -11 <=> c > 11/16 = 0.6875
    print(f"  Exact window where N = 5 is unique global minimum: c in (11/16, 9/8) = ({11/16:.4f}, {9/8:.4f})")
    for N_lo, N_hi in [(2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8)]:
        c_crit = Fraction(N_hi**2 - N_lo**2, 2**(N_hi - 1) - 2**(N_lo - 1))
        print(f"    Crossover N={N_lo} <-> N={N_hi}: c = {c_crit} = {float(c_crit):.6f}")

    print("\n" + "=" * 94)
    print("W1: EXACT 7D BULK 1-LOOP CASIMIR HEAD WEIGHTS (FLAT/UV LIMIT & B2113 CLOSED-GEODESIC LOOPS)")
    print("=" * 94)
    # 7D YM gauge field: 7 - 2 = 5 physical polarizations per adjoint generator.
    # Page's own 7D matter (B2080, B2083, B2113):
    #   In B2113 cheapest.py:
    #     force per generator: f(l, x) = 3 g(l) + 2 cos(x)   -> f(0, 0) = 5
    #     matter per 4 * 2^{N-1} real states: m(l, x) = 2 g(l) + 2 cos(x) + 2 g(2l) + 4 g(sqrt(3) l) cos(x) + 2 cos(2x)
    #       -> m(0, 0) = 12, so per Lambda^even state (2^{N-1} states): 4 * 12 = 48!
    #   (Without 'direction' [1 family, own spin 1/2 only]: m_1fam(0, 0) = 4, so 4 * 4 = 16 per Lambda^even state!)
    #   (With 7D antiperiodic Casimir factor 1 - 2^{-6} = 63/64: multiplies c by 63/64.)
    w1_cases = [
        ("7D UV/flat bulk (page's matter: spin7 x own1/2 x dir3, 48 vs 5)", Fraction(48, 5)),
        ("7D UV/flat bulk (antiperiodic factor 63/64, 48*63/(5*64))", Fraction(48 * 63, 5 * 64)),
        ("7D UV/flat bulk (symplectic-half 24 vs 5)", Fraction(24, 5)),
        ("7D UV/flat bulk (NO direction / 1 family: own1/2 only, 16 vs 5)", Fraction(16, 5)),
        ("7D UV/flat bulk (NO own spin, bare 7D spinor only: 8 vs 5)", Fraction(8, 5)),
    ]
    for label, c_frac in w1_cases:
        n_best, v_best, _ = argmin_N(float(c_frac))
        stays = "STAYS AT 5" if n_best == 5 else f"KILLED (drops to N={n_best})"
        print(f"  {label:66s} | c = {float(c_frac):6.4f} | min N = {n_best:2d} (val={v_best:+7.2f}) -> {stays}")

    # Now evaluate B2113's EXACT single-geodesic 1-loop ratio c(l, x) = 4 * m(l, x) / f(l, x)
    # AND the exact integrated ratio c_hist = 4 * M / F on all 8 hyperbolic histories of B2113!
    print("\n  [B2113 Single-Geodesic Loop Weight c(l, x) = 4*m(l,x)/f(l,x) Across Length l and Twist x]:")
    g = lambda y: math.exp(-y) * (y * y + 3 * y + 3) / 3.0
    f_fn = lambda l, x: 3.0 * g(l) + 2.0 * math.cos(x)
    m_fn = lambda l, x: 2.0 * g(l) + 2.0 * math.cos(x) + 2.0 * g(2.0 * l) + 4.0 * g(math.sqrt(3.0) * l) * math.cos(x) + 2.0 * math.cos(2.0 * x)

    print(f"  {'l':>5s} | {'x(deg)':>6s} | {'f(l,x)':>9s} | {'4*m(l,x)':>10s} | {'c=4m/f':>9s} | {'min N (if f>0)':>16s}")
    for l in (0.1, 0.5, 1.0, 1.5, 2.0):
        for deg in (0, 60, 90, 105, 115, 120, 150, 180):
            x = math.radians(deg)
            fv = f_fn(l, x)
            mv4 = 4.0 * m_fn(l, x)
            if fv > 1e-9:
                cv = mv4 / fv
                if cv > 0:
                    nb, _, _ = argmin_N(cv, N_max=20)
                    tag = f"N={nb}" + (" (5!)" if nb == 5 else "")
                else:
                    tag = "N->inf (m<=0)"
            else:
                cv = float('nan')
                tag = "f<=0 (inverted)"
            print(f"  {l:5.2f} | {deg:6d} | {fv:+9.4f} | {mv4:+10.4f} | {cv:+9.4f} | {tag:>16s}")

    # Exact integrated 1-loop ratio c_hist = 4*M/F on ALL 8 hyperbolic histories from B2113/ways_up_to_2_5.txt!
    print("\n  [Exact B2113 Integrated 1-Loop Ratio c_hist = 4*M/F Across All 8 Hyperbolic Histories (aa82bfd0c)]:")
    b2113_dir = "frontier/B2113_on_thirteen_curved_histories_energy_at_one_loop_leaves_the_force_whole_or_parts_it_four_and_one_never_three_and_two"
    # Find exact B2113 dir name from git
    dirs = subprocess.check_output(
        ["git", "ls-tree", "-d", "--name-only", "aa82bfd0c", "frontier/"],
        cwd="/Users/dri/.gemini/antigravity/scratch/origin-axiom-stage3-branch",
        text=True,
    ).splitlines()
    b2113_dir = next(d for d in dirs if "B2113" in d)
    ways_txt = subprocess.check_output(
        ["git", "show", f"aa82bfd0c:{b2113_dir}/verification/ways_up_to_2_5.txt"],
        cwd="/Users/dri/.gemini/antigravity/scratch/origin-axiom-stage3-branch",
        text=True,
    )
    W_map = {}
    for line in ways_txt.splitlines()[1:]:
        parts = line.split()
        if not parts:
            continue
        W_map.setdefault(parts[0], []).append([float(v) for v in parts[1:]])
    # Compute FULL (all closed geodesics, both + and - signs, unbroken SU(N) Casimir Omega_total = (N^2-1)*F_all - 4*2^{N-1}*M_all)
    # AND minus-only (for Z_2-twisted shift)!
    u_gl, w_gl = np.polynomial.legendre.leggauss(120)
    lo, hi = math.log(1e-3), math.log(1.0)
    T_nodes = np.exp(lo + (u_gl + 1.0) / 2.0 * (hi - lo))
    W_nodes = w_gl / 2.0 * (hi - lo)
    print(f"  {'History':>10s} | {'F_all':>10s} | {'4*M_all':>10s} | {'c_all=4M/F':>11s} | {'min N (all)':>12s} | {'c_minus (B2113)':>15s} | {'min N (minus)':>13s}")
    SIGNS = {"FLFLFLLL": (1, 0), "LLFFLFFF": (1, 1), "LLFLLFLF": (1, 0), "FFFFFL": (1, 1),
             "LFLFFFF": (0, 1), "LLFLFFFF": (0, 1), "LFLFLF": (1, 1), "LFLFLFFF": (0, 1)}
    for run, rows in W_map.items():
        X = np.array(rows)
        def integrate_subset(sub):
            l, x, over, a, b, n = sub.T
            keep = (over == 0)
            c, c2 = np.cos(x), np.cos(2.0 * x)
            base = n * l / np.where(keep, 2.0 * (np.cosh(l) - np.where(keep, c, 0.0)), 2.0 * np.sinh(l))
            F_tot, M_tot = 0.0, 0.0
            for t, q in zip(T_nodes, W_nodes):
                v = base * np.exp(-l * l / (4.0 * t)) / math.sqrt(4.0 * math.pi * t) * q / (t * t)
                e = math.exp(-t)
                F_tot += float((v * np.where(keep, 3.0 * e + 2.0 * c, 3.0 * e)).sum())
                M_tot += float((v * keep * (2.0 * e + 2.0 * c + 2.0 * e**4 + 4.0 * e**3 * c + 2.0 * c2)).sum())
            return F_tot, M_tot
        Fa, Ma = integrate_subset(X)
        ca = (4.0 * Ma / Fa) if Fa > 0 else float('nan')
        na = argmin_N(ca, N_max=20)[0] if (Fa > 0 and ca > 0) else -1
        sgn = SIGNS[run]
        X_m = X[(sgn[0] * X[:, 3] + sgn[1] * X[:, 4]) % 2 == 1]
        Fm, Mm = integrate_subset(X_m)
        cm = (4.0 * Mm / Fm) if Fm > 0 else float('nan')
        nm = argmin_N(cm, N_max=20)[0] if (Fm > 0 and cm > 0) else -1
        na_str = f"N={na}" if na > 0 else ("N->inf" if Fa > 0 else "F<=0")
        nm_str = f"N={nm}" if nm > 0 else ("N->inf" if Fm > 0 else "F<=0")
        print(f"  {run:>10s} | {Fa:10.1f} | {4*Ma:10.1f} | {ca:+11.4f} | {na_str:>12s} | {cm:+15.4f} | {nm_str:>13s}")

    print("\n" + "=" * 94)
    print("W2: EXACT 4D LOW-ENERGY 1-LOOP CASIMIR / THERMAL HEAD WEIGHTS (n_g = 1..4)")
    print("=" * 94)
    for n_g in (1, 2, 3, 4):
        for label, fac in [("periodic (c = n_g)", Fraction(1, 1)), ("antiperiodic/thermal 7/8 (c = 7*n_g/8)", Fraction(7, 8))]:
            c_val = fac * n_g
            nb, vb, _ = argmin_N(float(c_val))
            stays = "STAYS AT 5" if nb == 5 else f"KILLED (N={nb})"
            print(f"  n_g={n_g}, {label:40s} | c = {float(c_val):6.4f} | min N = {nb:2d} (val={vb:+7.2f}) -> {stays}")

    print("\n" + "=" * 94)
    print("W3: EXACT 4D 1-LOOP GAUGE BETA FUNCTION b_0(N, n_g) = (11/3)*N - (2/3)*n_g*T(Lambda^even)")
    print("=" * 94)
    # Verify exact Dynkin index T(Lambda^even(C^N)) == 2^{N-4} for N >= 3 (0 for N = 2):
    for N in range(2, 11):
        T_ev = dynkin_lambda_even(N)
        expected = Fraction(0) if N == 2 else Fraction(2 ** (N - 4))
        assert T_ev == expected, f"Mismatch at N={N}: {T_ev} vs {expected}"
    print("  Verified exact SU(N) Dynkin index T(Lambda^even(C^N)) == 2^{N-4} (N >= 3; 0 for N=2) from Cartan weights!")
    for n_g in (1, 2, 3, 4):
        row = []
        for N in range(2, 11):
            T_ev = Fraction(0) if N == 2 else Fraction(2 ** (N - 4))
            b0 = Fraction(11, 3) * N - Fraction(2, 3) * n_g * T_ev
            row.append((N, b0))
        best_N, best_b0 = max(row, key=lambda x: x[1])
        af_N = [N for N, b in row if b > 0]
        print(f"\n  n_g = {n_g} families: MAX b_0 at N = {best_N} (b_0 = {best_b0} = {float(best_b0):+.4f}); AF (b_0 > 0) for N in {af_N}")
        print("    " + "  ".join(f"N={N}:{float(b):+6.2f}" for N, b in row[:8]))

    print("\n" + "=" * 94)
    print("W4: EXACT 7D BULK 1-LOOP HEAT-KERNEL a_2(F^2) COEFFICIENT (GAUGE VS PAGE'S 7D MATTER)")
    print("=" * 94)
    # Standard D-dimensional 1-loop heat-kernel coefficient of tr(F_{mu nu}^2) in (4pi t)^{-D/2} * a_2:
    #   Spin-1 gauge boson + Faddeev-Popov ghosts in D dimensions:
    #     Laplacian on vector (D components): (D/12) * (-1) + 1 * (2) = (24 - D)/12 ... wait:
    #     Check standard Gilkey/Vassilevich/Peskin formula in D dimensions!
    #       Scalar (1 real):   +(1/12) * T(R)  [Wait: for complex scalar, +1/6 * T(R); in 4D beta_0: -(1/3)*T(complex scalar)!]
    #       Dirac fermion (rank r_D = 2^{floor(D/2)}):
    #         In 4D (r_D = 4, 1 Dirac = 2 Weyl): beta_0 contribution is -(4/3)*T(R), i.e., -(r_D/3)*T(R)!
    #         Check 4D Weyl (1/2 Dirac): -(2/3)*T(R)!
    #       Gauge vector + 2 real FP ghosts in D dimensions:
    #         In D dimensions, vector has D components with endomorphism E = 2 F_{mu nu} (gives -2 C_2),
    #         plus scalar-like (D - 2) components (gives +(D-2)/12 * 2 = (D-2)/6? Check at D=4!):
    #         At D = 4: gauge beta_0 = +(26 - D)/6 * C_2 = (22/6) * C_2 = (11/3) * C_2!
    #         Check derivation:
    #           Vector bundle (D real components): a_2(F^2) coeff = (1/12)*D - 1 = (D - 12)/12? No:
    #           Wait: in 4D, complex scalar has b_0 = -1/3, real scalar has b_0 = -1/6!
    #           So real scalar = -1/6; vector (D real) has orbital (-D/6) + magnetic spin-1 (+4 = +24/6) - 2 real ghosts (+2/6):
    #           Total gauge in D dimensions: (24 - D + 2)/6 = (26 - D)/6 * C_2(adj)!!
    #           CHECK D = 4: (26 - 4)/6 = 22/6 = 11/3!! EXACT!!
    #           CHECK D = 26 (bosonic string critical dim!): (26 - 26)/6 = 0!! EXACT!!
    #           CHECK D = 7: (26 - 7)/6 = 19/6 * N!
    #       And a 7D Dirac spinor (r_D = 2^3 = 8 complex components) has -(r_D/3) = -(8/3) * T(R) per Dirac spinor!
    #       With page's own matter (own spin 1/2 [x2] x direction [x3] = x6, or symplectic half x3):
    for label, mult in [
        ("7D bare Dirac spinor (r_D=8, x1)", 8),
        ("7D Dirac x own_spin(2) (no dir, x2)", 16),
        ("7D symplectic-half(4) x own_spin(2) x dir(3) (page's real-half)", 24),
        ("7D full Dirac(8) x own_spin(2) x dir(3) (page's full 7D matter)", 48),
    ]:
        # Effective a_2(F^2) = (19/6)*N - (mult/3)*T(Lambda^even)
        row = [(N, Fraction(19, 6) * N - Fraction(mult, 3) * (Fraction(0) if N == 2 else Fraction(2 ** (N - 4)))) for N in range(2, 10)]
        best_N, best_val = max(row, key=lambda x: x[1])
        pos_N = [N for N, v in row if v > 0]
        print(f"  {label:64s} | MAX at N={best_N} (val={float(best_val):+6.2f}) | >0 for N in {pos_N}")


if __name__ == "__main__":
    main()
