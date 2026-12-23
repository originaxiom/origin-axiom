"""M103 Hostile Audit of B2042 (read-only against origin/main, zero non-relay diffs).

Independently checks every pillar of B2042:
  1. units.py: non-Galois quartics Q[x]/(x^4+3) and Q[x]/(x^4+12), wrong second-place
     conjugation bug (bar(sigma_2) vs sigma_2), parity test bug (n1+n2=+-1 vs n1-n2=+-1),
     exact Kronecker theorem irrationality proof via degree-8 minimal polynomials of u1/conj(u1),
     and valid n1=n2 / non-algebraic Maass Hecke characters omitted by units.py.
  2. support.py & B2041/B2042 4 waves: norm 91/4 & 133/4 weights, missing 3*91/4 & 3*133/4
     weights in 2''x15 and 2'x18, cusp Eisenstein vanishing check (tm, tl), non-unitary V
     basis artifact (collapsing floats to exact integers via ||V@c||^2), flat phase-stripped
     integer amplitudes in part 1 (contradicting "growing as an L2 wave must" & Waldspurger),
     and full-rank check for 3x13 (tri0, tri1).
  3. cm_waves.py Section 1: single-character checks on (b^4, b^12, a^1, a^4, a^12), discovery
     of a 7D linear-combination subspace in sqrt6 (d=-2, m=4) automorphic under b^4, a^12, b^12
     (verified out-of-sample), and diagnosis of the 3 intermediate sqrt6 b^32 characters.
"""
import cmath
import json
import math
import os
import subprocess
import sys
import tempfile
from fractions import Fraction as Fr

import numpy as np

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
B2035_PATH = "frontier/B2035_the_figure_eight_is_the_exact_symmetry_group_of_one_wave_over_the_eisenstein_integers_and_the_borromean_rings_over_the_gaussian"
B2038_PATH = "frontier/B2038_over_the_figure_eights_twenty_eight_small_bundles_zero_energy_waves_sit_in_two_the_neutral_pair_and_one_family_doublet"
B2040_PATH = "frontier/B2040_the_second_wave_is_the_wave_of_the_twelfth_roots_of_unity_with_every_coefficient_in_closed_form"
B2041_PATH = "frontier/B2041_at_the_next_level_of_the_prime_two_eight_of_140_bundles_carry_waves_ten_in_all"
B2042_PATH = "frontier/B2042_the_waves_of_root_two_and_root_six_exist_and_four_waves_at_level_four_come_from_no_hecke_character"


def extract_origin_frontier(tmp_dir):
    cmd = [
        "git", "-C", REPO, "archive", "origin/main",
        B2035_PATH, B2038_PATH, B2040_PATH, B2041_PATH, B2042_PATH,
    ]
    tar_proc = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    subprocess.check_call(["tar", "-x", "-C", tmp_dir], stdin=tar_proc.stdout)
    tar_proc.stdout.close()
    if tar_proc.wait() != 0:
        raise RuntimeError("git archive failed")


def audit_units():
    print("=" * 72)
    print("CHECK 1: units.py & FOUR NON-GALOIS QUARTIC EXTENSIONS")
    print("=" * 72)
    gp_script = r"""
{
for(k=1, 2,
  p = if(k==1, x^4+3, x^4+12);
  B = bnfinit(p, 1);
  u = lift(B.fu[1]);
  r = polroots(p);
  s_posK = select(z -> imag(z^2) > 0, r);
  s_impos = select(z -> imag(z) > 0, r);
  u1 = subst(u, x, s_posK[1]);
  u2_true = subst(u, x, s_posK[2]);
  u2_bug = subst(u, x, s_impos[2]);
  print("POLY ", p);
  print("  BNF_DISC ", B.disc, " CLGP ", B.clgp, " TU ", B.tu[1], " FU ", u);
  print("  POSK_Z2 ", imag(s_posK[1]^2), " ", imag(s_posK[2]^2));
  print("  IMPOS_Z2 ", imag(s_impos[1]^2), " ", imag(s_impos[2]^2));
  print("  MODULI ", abs(u1), " ", abs(u2_true));
  print("  TRUE_SUM_F1_F2_MOD2 ", (arg(u1)+arg(u2_true))/Pi);
  print("  UNITS_PY_SUM_MOD2 ", (arg(subst(u,x,s_impos[1]))+arg(u2_bug))/Pi);
  print("  UNITS_PY_DIFF_MOD2 ", (arg(subst(u,x,s_impos[1]))-arg(u2_bug))/Pi);
  P_all = prod(i=1, 4, prod(j=1, 4, if(i==j, 1, T - subst(u,x,r[i])/subst(u,x,r[j]))));
  P_exact = round(real(P_all));
  val = u1 / conj(u1);
  facs = factor(P_exact)[,1];
  for(m=1, #facs,
    if(abs(subst(facs[m], T, val)) < 1e-20,
      rts = polroots(facs[m]);
      print("  MINPOLY_U1_OVER_CONJ ", facs[m]);
      print("  CONJ_MAX_ABS ", vecmax(apply(z->abs(z), rts)));
    );
  );
);
}
quit
"""
    out = subprocess.check_output(["gp", "-q"], input=gp_script, text=True)
    for line in out.strip().splitlines():
        print("  " + line)


def audit_support_and_waves(tmp_dir):
    print("\n" + "=" * 72)
    print("CHECK 2: support.py, CUSP EIGENVALUES, NON-UNITARY V & AMPLITUDES")
    print("=" * 72)
    b2041_ver = os.path.join(tmp_dir, B2041_PATH, "verification")
    b2042_ver = os.path.join(tmp_dir, B2042_PATH, "verification")
    b2038_ver = os.path.join(tmp_dir, B2038_PATH, "verification")
    b2035_ver = os.path.join(tmp_dir, B2035_PATH, "verification")
    for p in (b2041_ver, b2038_ver, b2035_ver):
        if p not in sys.path:
            sys.path.insert(0, p)

    import level4 as L
    import table as T
    from dirac import LONG, value

    ctl = json.load(open(os.path.join(b2041_ver, "digits_2_9.json")))["rows"]
    opp = json.load(open(os.path.join(b2041_ver, "digits_2pp_15.json")))["rows"]
    conj = json.load(open(os.path.join(b2042_ver, "digits_2p_18.json")))["rows"]
    tri = json.load(open(os.path.join(b2042_ver, "digits_pair_3_13.json")))["waves"]

    def weight(rows, n):
        return sum(
            r["c"][0] ** 2 + r["c"][1] ** 2
            for r in rows
            if Fr(r["norm"]) == n
            and r["differs"] < 1e-3 * max(1.0, (r["c"][0] ** 2 + r["c"][1] ** 2) ** 0.5)
        )

    def coprime6(n_int):
        m = n_int
        while m % 2 == 0:
            m //= 2
        while m % 3 == 0:
            m //= 3
        return m

    print("  2A. support.py exact norms vs ALL norms whose part prime to 6 is 91 or 133:")
    for label, rows, denom in [
        ("ctl 2x9", ctl, 1),
        ("opp 2''x15", opp, 4),
        ("conj 2'x18", conj, 4),
        ("tri0 3x13", tri[0], 4),
        ("tri1 3x13", tri[1], 4),
    ]:
        exact_res = {n: weight(rows, Fr(n, denom)) for n in (13, 91, 133)}
        all_91 = {}
        all_133 = {}
        for r in rows:
            w = r["c"][0] ** 2 + r["c"][1] ** 2
            if r["differs"] >= 1e-3 * max(1.0, w ** 0.5):
                continue
            n_num = Fr(r["norm"]) * denom
            if n_num.denominator == 1:
                c6 = coprime6(int(n_num))
                if c6 == 91:
                    all_91[str(Fr(r["norm"]))] = all_91.get(str(Fr(r["norm"])), 0.0) + w
                elif c6 == 133:
                    all_133[str(Fr(r["norm"]))] = all_133.get(str(Fr(r["norm"])), 0.0) + w
        print(f"    {label:12s}: exact={ {k: round(v, 4) for k, v in exact_res.items()} }")
        print(f"      all part-prime-to-6==91 : { {k: round(v, 4) for k, v in sorted(all_91.items())} }")
        print(f"      all part-prime-to-6==133: { {k: round(v, 4) for k, v in sorted(all_133.items())} }")

    # 2B. SVD rank of (tri0, tri1) at 91/4 and 133/4
    print("\n  2B. Rank of (tri0, tri1) in 3 x no. 13 at 91/4 and 133/4:")
    for nm in (Fr(1, 4), Fr(13, 4), Fr(91, 4), Fr(133, 4)):
        d0 = {(r["part"], r["x"], r["y"]): complex(*r["c"]) for r in tri[0] if Fr(r["norm"]) == nm and r["differs"] < 1e-3}
        d1 = {(r["part"], r["x"], r["y"]): complex(*r["c"]) for r in tri[1] if Fr(r["norm"]) == nm and r["differs"] < 1e-3}
        keys = sorted(set(d0) | set(d1))
        M = np.array([[d0.get(k, 0), d1.get(k, 0)] for k in keys])
        sv = np.linalg.svd(M, compute_uv=False)
        print(f"    norm {str(nm):>5s}: sv = [{sv[0]:.6f}, {sv[1]:.6f}]")

    # 2C. Cusp Eisenstein check & non-unitary V basis artifact
    print("\n  2C. Cusp eigenvalues (tm, tl) & non-unitary V check:")
    _, irr = L.irreps()
    for f, idx, rows, label in [
        ("2''", 15, opp, "opp 2''x15"),
        ("2'", 18, conj, "conj 2'x18"),
        ("3", 13, tri[0], "tri0 3x13"),
        ("2", 9, ctl, "ctl 2x9"),
    ]:
        R = {k: np.kron(T.FAM[f][k], irr[idx][0][k]) for k in ("a", "b")}
        R["A"], R["B"] = np.linalg.inv(R["a"]), np.linalg.inv(R["b"])
        Lm = value(LONG, R)
        _, V = np.linalg.eig(R["a"] + 0.314159 * Lm)
        Vi = np.linalg.inv(V)
        tm = np.angle(np.diag(Vi @ R["a"] @ V)) / (2 * np.pi)
        tl = np.angle(np.diag(Vi @ Lm @ V)) / (2 * np.pi)
        has_eis = any(abs(tm[j]) < 1e-6 and abs(abs(tl[j]) - 0.5) < 1e-6 for j in range(len(tm)))
        non_orth = float(np.linalg.norm(V.conj().T @ V - np.eye(len(V))))
        print(f"    {label:12s}: ||V^H V - I|| = {non_orth:.4f}, has_(tm=0,tl=+-0.5)_eisenstein_mode = {has_eis}")

        if label in ("opp 2''x15", "conj 2'x18"):
            by_kap = {}
            for r in rows:
                if r["differs"] < 1e-3:
                    by_kap.setdefault((r["x"], r["y"], Fr(r["norm"])), np.zeros(len(V), complex))[r["part"]] = complex(*r["c"])
            items = sorted(by_kap.items(), key=lambda t: (t[0][2], t[0][0], t[0][1]))
            base = float(np.sum(np.abs(V @ items[0][1]) ** 2))
            by_n = {}
            for (x, y, nm), cvec in items:
                n4 = int(4 * nm)
                if n4 <= 140:
                    nv = float(np.sum(np.abs(V @ cvec) ** 2)) / base
                    by_n.setdefault(n4, []).append(round(nv, 4))
            print(f"      basis-invariant ||V@c||^2/base (4*nm <= 140): { {k: (round(sum(v),3), v[0]) for k, v in sorted(by_n.items())} }")

    # 2D. Phase-stripped integer amplitudes in opp part 1
    p1 = [r for r in opp if r["part"] == 1 and r["differs"] < 1e-2]
    ref1 = complex(*p1[0]["c"])
    vals_p1 = []
    for r in p1[:24]:
        z = complex(*r["c"]) / ref1
        kx, ky = float(Fr(r["x"])), float(Fr(r["y"]))
        kap = complex(kx, ky * math.sqrt(3))
        v = z * cmath.exp(0.5j * cmath.phase(kap))
        vals_p1.append((int(Fr(r["norm"]) * 4), round(v.real, 4), round(v.imag, 4)))
    print(f"    opp part 1 (c/ref)*exp(+i arg(k)/2) first 24: {vals_p1}")


def audit_cm_waves(tmp_dir):
    print("\n" + "=" * 72)
    print("CHECK 3: cm_waves.py — LEVEL-4 (b^4, b^12, a^4, a^12) & 7D sqrt6 SPAN")
    print("=" * 72)
    b2042_ver = os.path.join(tmp_dir, B2042_PATH, "verification")
    if b2042_ver not in sys.path:
        sys.path.insert(0, b2042_ver)
    import cm_waves as CW

    # 3A. Single-character tests on b^4, b^12, a^4, a^12
    for name, d, e, f in [("sqrt2 (d=2,m=4)", 2, 2, 0), ("sqrt6 (d=-2,m=4)", -2, 2, 0)]:
        F = CW.Field(d, e, f)
        keys, idx, X, n = F.characters()
        print(f"\n  3A. {name}: unit_classes={n}, chars={len(X)}")
        for N, mm in [(4, 0), (12, 0), (0, 4), (0, 12)]:
            if N == 0:
                M = np.array([[1, mm], [0, 1]], complex)
                pts = [(0.13 + 0.21j, 0.72), (-0.25 + 0.17j, 0.80)]
                img = [CW.move(M, z, t) for z, t in pts]
                cls, ks, ph = CW.terms(F, idx, 21 / 0.72, 1.0)
                A0, A1 = CW.field_values(X, cls, ks, ph, pts), CW.field_values(X, cls, ks, ph, img)
                res = np.array([
                    np.abs(A1[j] - np.array([CW.frame(M, z, t) @ A0[j, i] for i, (z, t) in enumerate(pts)])).max()
                    / max(np.abs(A0[j]).max(), 1e-300)
                    for j in range(len(X))
                ])
                nt = len(ks)
            else:
                _, res, nt = CW.residuals(d, e, f, 1.0, N, mm)
            print(f"    b^{N:2d} a^{mm:2d} ({nt:6d} terms): <1e-6: {(res<1e-6).sum():2d}/{len(res)} | min={res.min():.3e}")

    # 3B. Linear-combination nullspace test on 47-span for sqrt6 and sqrt2 at b^4 and b^12 (with OOS check)
    print("\n  3B. Linear combinations in 47D span (40 fit pts + 10 out-of-sample pts):")
    for name, d in [("sqrt6 (d=-2,m=4)", -2), ("sqrt2 (d=2,m=4)", 2)]:
        F = CW.Field(d, 2, 0)
        keys, idx, X, n = F.characters()
        for N in (4, 12):
            c = -N * CW.W
            M = np.array([[1, 0], [c, 1]], complex)
            rng = np.random.default_rng(101)
            pts = []
            for _ in range(50):
                t = rng.uniform(0.72, 0.95) / abs(c)
                z = -1 / c + (1 / abs(c) ** 2 - t * t) ** 0.5 * rng.uniform(0.6, 1.0) * np.exp(2j * np.pi * rng.uniform())
                pts.append((z, t))
            fit_pts, test_pts = pts[:40], pts[40:]
            img_fit = [CW.move(M, z, t) for z, t in fit_pts]
            img_test = [CW.move(M, z, t) for z, t in test_pts]
            cls, ks, ph = CW.terms(F, idx, 21 / min(p[1] for p in pts), 1.0)
            A0_fit, A1_fit = CW.field_values(X, cls, ks, ph, fit_pts), CW.field_values(X, cls, ks, ph, img_fit)
            A0_tst, A1_tst = CW.field_values(X, cls, ks, ph, test_pts), CW.field_values(X, cls, ks, ph, img_test)
            R_fit = np.column_stack([
                (A1_fit[j] - np.array([CW.frame(M, z, t) @ A0_fit[j, i] for i, (z, t) in enumerate(fit_pts)])).ravel()
                for j in range(len(X))
            ])
            R_tst = np.column_stack([
                (A1_tst[j] - np.array([CW.frame(M, z, t) @ A0_tst[j, i] for i, (z, t) in enumerate(test_pts)])).ravel()
                for j in range(len(X))
            ])
            A0_fmat = np.column_stack([A0_fit[j].ravel() for j in range(len(X))])
            A0_tmat = np.column_stack([A0_tst[j].ravel() for j in range(len(X))])
            _, S, Vh = np.linalg.svd(A0_fmat, full_matrices=False)
            keep = S > 1e-10 * S[0]
            B_map = Vh[keep].conj().T / S[keep]
            _, sv_res, Vres_h = np.linalg.svd(R_fit @ B_map, full_matrices=False)
            oos = []
            for k in range(1, 9):
                coef = B_map @ Vres_h[-k].conj()
                oos.append((float(sv_res[-k]), float(np.linalg.norm(R_tst @ coef) / max(np.linalg.norm(A0_tmat @ coef), 1e-300))))
            print(f"    {name} b^{N:2d}: rank(A0)={keep.sum()}/47 | <1e-6: {(sv_res<1e-6).sum()} | bottom 8 (fit_sv, OOS): {[(f'{a:.2e}', f'{b:.2e}') for a,b in oos]}")

            # Test the 7D b^4 subspace of sqrt6 on a^4, a^12, b^12!
            if d == -2 and N == 4:
                C7 = B_map @ Vres_h[-7:].conj().T
                for N2, mm2, label2 in [(0, 4, "a^4"), (0, 12, "a^12"), (12, 0, "b^12")]:
                    if N2 == 0:
                        Mg = np.array([[1, mm2], [0, 1]], complex)
                        tpts = [(0.13 + 0.21j, 0.72), (-0.25 + 0.17j, 0.80), (0.31 - 0.19j, 0.76)]
                    else:
                        cc = -N2 * CW.W
                        Mg = np.array([[1, 0], [cc, 1]], complex)
                        tpts = [
                            (-1 / cc + (1 / abs(cc) ** 2 - (0.8 / abs(cc)) ** 2) ** 0.5 * 0.8 * np.exp(2j * np.pi * r), 0.8 / abs(cc))
                            for r in (0.11, 0.37, 0.63, 0.89)
                        ]
                    timg = [CW.move(Mg, zz, tt) for zz, tt in tpts]
                    c_, k_, p_ = CW.terms(F, idx, 21 / min(p[1] for p in tpts), 1.0)
                    B0, B1 = CW.field_values(X, c_, k_, p_, tpts), CW.field_values(X, c_, k_, p_, timg)
                    B0_7 = np.tensordot(C7.T, B0, axes=(1, 0))
                    B1_7 = np.tensordot(C7.T, B1, axes=(1, 0))
                    res7 = [
                        float(
                            np.abs(B1_7[m] - np.array([CW.frame(Mg, zz, tt) @ B0_7[m, i] for i, (zz, tt) in enumerate(tpts)])).max()
                            / max(np.abs(B0_7[m]).max(), 1e-300)
                        )
                        for m in range(7)
                    ]
                    print(f"      7D sqrt6 b^4-subspace under {label2:4s}: min={min(res7):.2e}, max={max(res7):.2e}")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        extract_origin_frontier(tmp)
        audit_units()
        audit_support_and_waves(tmp)
        audit_cm_waves(tmp)
