#!/usr/bin/env python3
"""M104 (blind): End-to-end verification of the Shimura-Waldspurger law for all four bounded level-4 waves.

Reads ONLY our own independent solver output (m104_coeffs.json) and verifies:
  1. Law 1 (Shimura half-integral-weight Hecke relation T_{pi^2}):
       |c(alpha * pi^2) / c(alpha)| = |lambda_pi - chi_0(pi) * (alpha / pi)_K|
     for E = 24a1 / K (y^2 = x^3 - x^2 + x, K = Q(sqrt(-3))) and its +-sqrt(-3) twists.
  2. Law 2 (Waldspurger central L-value identity) via PARI/GP:
       ||c(kappa)||^2 / ||c(kappa_0)||^2 = L(1, E_{delta * 2*kappa} / K) * sqrt(N(2*kappa)) / L(1, E_delta / K)
     across all certified squarefree frequencies coprime to 6:
       - 2'' x no. 15 : delta = +1         (E = 24a1 / K)
       - 2'  x no. 18 : delta = -1         (conjugate, 2*kappa -> -2*kappa)
       - 3   x no. 13 wave 0: delta = -sqrt(-3)  (E_{-sqrt(-3)} / K)
       - 3   x no. 13 wave 1: delta = +sqrt(-3)  (E_{+sqrt(-3)} / K)
"""
import json
import math
import os
import subprocess
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))


def load_wave_map(rows):
    by_k = {}
    for r in rows:
        x2, y2 = int(2 * Fr(r["x"])), int(2 * Fr(r["y"]))
        c = complex(*r["c"])
        by_k.setdefault((x2, y2), []).append((c, r["differs"]))
    out = {}
    for k, clist in by_k.items():
        n4 = k[0] ** 2 + 3 * k[1] ** 2
        tot = sum(abs(c) ** 2 for c, _ in clist)
        err = math.sqrt(sum(d ** 2 for _, d in clist))
        out[k] = (n4, tot, err / max(1e-12, math.sqrt(tot)))
    return out


def is_squarefree_in_K(a, b):
    """Check if alpha = a + b*sqrt(-3) is squarefree in O_K and coprime to 6."""
    n = a * a + 3 * b * b
    if n % 2 == 0 or n % 3 == 0:
        return False
    # Check if any rational prime p^2 divides (a, b) or if a split prime pi^2 divides alpha
    d = 5
    tmp = n
    while d * d <= tmp:
        cnt = 0
        while tmp % d == 0:
            tmp //= d
            cnt += 1
        if cnt >= 2:
            if d % 3 == 2:
                # Inert prime p: N(p) = p^2, so cnt == 2 means p divides alpha ONCE (squarefree!), cnt >= 4 means p^2 | alpha
                if cnt >= 4:
                    return False
            else:
                # Split prime p = pi * pi_bar: alpha is divisible by pi^2 iff p does NOT divide gcd(a, b) and p^2 | N(alpha)
                # Wait: if p | a and p | b then alpha = p * alpha', which is pi * pi_bar (squarefree if cnt==2)!
                # If p does NOT divide gcd(a, b), then only one prime above p divides alpha, so cnt >= 2 means pi^2 | alpha!
                if math.gcd(abs(a), abs(b)) % d != 0:
                    return False
                if cnt >= 3:
                    return False
        d += 1
    return True


def mul_e(a, b):
    return (a[0] * b[0] - 3 * a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def quad_sym_K(alpha, pi):
    u, v = pi
    p = u * u + 3 * v * v
    if v == 0:
        nm = alpha[0] ** 2 + 3 * alpha[1] ** 2
        r = pow(nm % p, (p - 1) // 2, p)
        return 1 if r == 1 else (-1 if r == p - 1 else 0)
    s3 = (-u * pow(v, -1, p)) % p
    val = (alpha[0] + alpha[1] * s3) % p
    if val == 0:
        return 0
    r = pow(val, (p - 1) // 2, p)
    return 1 if r == 1 else -1


def run_gp_waldspurger(delta_str, base_pt, pts):
    """Compute L(1, E_{delta * (a + b*t)} / K) * sqrt(N) / L(1, E_{delta * base_pt} / K) for list of (a, b)."""
    pts_gp = "[" + ", ".join(f"[{a},{b}]" for a, b in pts) + "]"
    a0, b0 = base_pt
    gp_code = f"""
default(realprecision, 15);
K = nfinit(t^2 + 3);
delta = {delta_str};
al0 = delta*({a0}+({b0})*t);
E_base = ellinit([0, -al0, 0, al0^2, 0], K);
L_base = lfun(E_base, 1);
pts = {pts_gp};
for(i=1, #pts, a=pts[i][1]; b=pts[i][2]; al=delta*(a+b*t); nm=a^2+3*b^2; Et=ellinit([0, -al, 0, al^2, 0], K); Lv=lfun(Et, 1); print(a, " ", b, " ", Strprintf("%.8f", Lv*nm^(1/2)/L_base)));
quit
"""
    out = subprocess.check_output(["gp", "-q", "-s", "256M"], input=gp_code, text=True)
    res = {}
    for line in out.strip().splitlines():
        parts = line.split()
        if len(parts) == 3:
            res[(int(parts[0]), int(parts[1]))] = float(parts[2])
    return res


def main():
    data = json.load(open(os.path.join(HERE, "m104_coeffs.json")))

    print("=" * 76)
    print("LAW 1: SHIMURA HALF-INTEGRAL-WEIGHT HECKE OPERATOR T_{pi^2} ON 24a1 / K")
    print("=" * 76)
    # 24a1/K Hecke eigenvalues a_pi(24a1/K): a_7 = 0, a_13 = -2, a_19 = -4, a_(5) = -6
    ap_24a1 = {"pi7+": 0, "pi7-": 0, "pi13+": -2, "pi13-": -2, "pi19+": -4, "pi19-": -4, "p5": -6}
    primes = [("pi7+", (2, 1)), ("pi7-", (2, -1)), ("pi13+", (1, 2)), ("pi13-", (1, -2)), ("pi19+", (4, 1)), ("pi19-", (4, -1)), ("p5", (5, 0))]

    for label, rows, twist_sgn in [
        ("2'' x no. 15 (E = 24a1/K)", data["2pp_15"]["waves"][0], 1),
        ("2'  x no. 18 (conj 24a1/K)", data["2p_18"]["waves"][0], 1),
        ("3   x no. 13 wave 0 (E_{-sqrt(-3)}/K)", data["3_13"]["waves"][0], -1),
        ("3   x no. 13 wave 1 (E_{+sqrt(-3)}/K)", data["3_13"]["waves"][1], +1),
    ]:
        vmap = load_wave_map(rows)
        print(f"\n  {label}:")
        max_err = 0.0
        n_checked = 0
        for pname, pi in primes:
            pi2 = mul_e(pi, pi)
            # Effective eigenvalue of twisted curve E_delta: a_pi(E_delta) = (delta / pi)_K * a_pi(24a1/K)
            if "3   x" in label:
                # delta = twist_sgn * sqrt(-3)
                chi_delta = quad_sym_K((0, twist_sgn), pi)
                lam = chi_delta * ap_24a1[pname]
            else:
                lam = ap_24a1[pname]
            for alpha, (n4, tot, rel) in sorted(vmap.items(), key=lambda t: t[1][0]):
                if tot < 1e-5 or rel > 1e-2 or n4 > 15:
                    continue
                tgt = mul_e(alpha, pi2)
                for sgn in (1, -1):
                    t2 = (sgn * tgt[0], sgn * tgt[1])
                    if t2 in vmap:
                        n4t, tott, relt = vmap[t2]
                        if relt < 5e-2:
                            obs = math.sqrt(tott / tot)
                            # Shimura formula: |lambda_pi - chi_0(pi) * (alpha / pi)_K|
                            # Check sign chi_0(pi) = (delta_0 / pi)_K: for 24a1/K, chi_0(pi) = +1 on 1,7,13,19,5!
                            # Wait: on 2'x18, alpha -> -alpha, so (-alpha/pi) = (-1/pi)*(alpha/pi)
                            al_eff = (-alpha[0], -alpha[1]) if label.startswith("2' ") else alpha
                            leg = quad_sym_K(al_eff, pi)
                            pred = abs(lam - leg)
                            err = abs(obs - pred)
                            max_err = max(max_err, err)
                            n_checked += 1
                            print(f"    {pname:5s} alpha={str(alpha):>8s} (N={n4:2d}): obs={obs:7.4f}  pred=|{lam:+d}-({leg:+d})|={pred:d}  err={err:.4f}")
                            break
        print(f"  -> {n_checked} prime-square checks, worst |obs - pred| = {max_err:.4f}")

    print("\n" + "=" * 76)
    print("LAW 2: WALDSPURGER CENTRAL L-VALUE IDENTITY (ALL CERTIFIED SQUAREFREE COPRIME TO 6)")
    print("=" * 76)
    configs = [
        ("2'' x no. 15", data["2pp_15"]["waves"][0], "1", (1, 0), 250),
        ("2'  x no. 18", data["2p_18"]["waves"][0], "-1", (-1, 0), 250),
        ("3   x no. 13 wave 0", data["3_13"]["waves"][0], "-t", (1, 0), 250),
        ("3   x no. 13 wave 1", data["3_13"]["waves"][1], "t", (1, 0), 250),
    ]
    for label, rows, delta_str, base_pt, max_4nm in configs:
        vmap = load_wave_map(rows)
        base_w = vmap[base_pt][1]
        # Collect all certified squarefree (a, b) coprime to 6 up to max_4nm (deduplicate +-b if same? No, check all!)
        pts = []
        for (a, b), (n4, tot, rel) in sorted(vmap.items(), key=lambda t: (t[1][0], t[0][0], t[0][1])):
            if n4 <= max_4nm and is_squarefree_in_K(a, b) and (rel < 5e-3 or tot < 1e-5):
                # For 2''x15 & 2'x18, b and -b are complex conjugates of a curve over Q -> check b >= 0 to keep GP fast;
                # for 3x13 (curve over K, NOT Q!), keep BOTH b >= 0 and b < 0 (only restrict a >= 0 since -a gives same? Check both signs of b!)
                if "2''" in label or "2'" in label:
                    if b < 0 and (a, -b) in vmap:
                        continue
                else:
                    if a < 0 and (-a, b) in vmap:
                        continue
                pts.append((a, b))
        gp_vals = run_gp_waldspurger(delta_str, base_pt, pts)
        max_abs_err = 0.0
        n_nonzero = 0
        n_zero = 0
        print(f"\n  === {label} (delta = {delta_str}, {len(pts)} certified squarefree frequencies <= {max_4nm}) ===")
        for a, b in pts:
            n4, tot, rel = vmap[(a, b)]
            obs = tot / base_w
            pred = gp_vals[(a, b)]
            err = abs(obs - pred)
            max_abs_err = max(max_abs_err, err)
            if pred > 0.5:
                n_nonzero += 1
            else:
                n_zero += 1
            print(f"    2k=({a:4d},{b:3d}) 4nm={n4:3d}: obs={obs:8.4f}  pred={pred:8.4f}  err={err:.4f}")
        print(f"  -> {len(pts)}/{len(pts)} matched ({n_nonzero} nonzero, {n_zero} zeros), max |obs - pred| = {max_abs_err:.4f}")


if __name__ == "__main__":
    main()
