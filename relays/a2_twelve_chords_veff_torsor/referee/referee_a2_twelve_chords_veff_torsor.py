#!/usr/bin/env python3
"""Cold-Room Zero-Trust Referee (Guardrail 6) for Phase 3:
Card A2-TWELVE-CHORDS-VEFF-TORSOR (branch agy-002/verify).

ZERO SHARED CODE with any producer script in relays/a2_twelve_chords_veff_torsor/.
Independent algorithms throughout:
  - Additive-order enumeration of 576 order-30 points -> 288 pairs -> 16 |a|-fibers -> 16 T-orbits & V_4 table;
  - V_{FILQ, n} via mp.qp and mp.jtheta(1, 0, qh, derivative=1, 3);
  - Fuchsian L_2(tau) via Weierstrass-Taylor ODE continuation (wp'' = 6 wp^2 - g2/2, wp & wp' from mp.jtheta,
    independent basepoint z0 = 4/9 + tau/2, geometric dyadic puncture approach), plus independent
    Gragg-Bulirsch-Stoer (GBS) modified midpoint + Neville extrapolation cross-check at tau = i;
  - Frame C via direct mp.jtheta(3, ...), analytic mp.jtheta(1, ...) derivative, non-recurrent direct mp.exp
    Kronecker-Green sum, Pauli-matrix quaternion dual basis solved by mp.lu_solve, and non-squaring
    mp.svd_c(..., compute_uv=False);
  - 10-trial Mezzadri Householder QR Haar U(3)^5 scrambling (Guardrail 3);
  - Full V1, V2, V3 audits + 5 independent referee planted fault controls (RPF1..RPF5).

Strictly blind (0 of 19), stdlib + mpmath only, ZERO AST floats, ZERO JSON floats.
"""
import ast
import hashlib
import json
import math
import pathlib
import random
import subprocess
import sys
from fractions import Fraction

import mpmath as mp

REF_DIR = pathlib.Path(__file__).resolve().parent
PROD_DIR = REF_DIR.parent
REPO_ROOT = PROD_DIR.parent.parent

PROD_DECISIVE = PROD_DIR / "a2_twelve_chords_veff_torsor_decisive.py"
PROD_CONTROL = PROD_DIR / "a2_twelve_chords_veff_torsor_control.py"
PROD_OUT_JSON = PROD_DIR / "a2_twelve_chords_veff_torsor_out.json"
PROD_STDOUT = PROD_DIR / "a2_twelve_chords_veff_torsor_stdout.txt"
PROD_SCRIPT_SHA = PROD_DIR / "SCRIPT_SHA256.txt"
PROD_OUTPUT_SHA = PROD_DIR / "OUTPUT_SHA256.txt"

REF_OUT_JSON = REF_DIR / "referee_a2_twelve_chords_veff_torsor_out.json"


def iu() -> mp.mpc:
    return mp.mpc(0, 1)


def fr(num: int, den: int = 1) -> mp.mpf:
    return mp.mpf(num) / mp.mpf(den)


def mp_from_frac(q: Fraction) -> mp.mpf:
    return mp.mpf(q.numerator) / mp.mpf(q.denominator)


def sfmt(x, digits: int = 14) -> str:
    return mp.nstr(x, digits)


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        while True:
            chunk = fh.read(65536)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def count_ast_floats(path: pathlib.Path) -> int:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return sum(
        1
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex))
    )


def count_json_floats(obj) -> int:
    if isinstance(obj, float):
        return 1
    if isinstance(obj, dict):
        return sum(count_json_floats(v) for v in obj.values())
    if isinstance(obj, list):
        return sum(count_json_floats(v) for v in obj)
    return 0


# ============================================================================
# 1. Manifest, Hygiene & Producer Control Gate
# ============================================================================
def audit_manifest_and_hygiene():
    def parse_sha_manifest(manifest_path: pathlib.Path):
        entries = {}
        for line in manifest_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            parts = line.split()
            entries[parts[1]] = parts[0]
        return entries

    script_manifest = parse_sha_manifest(PROD_SCRIPT_SHA)
    output_manifest = parse_sha_manifest(PROD_OUTPUT_SHA)

    hash_checks = {}
    all_hashes_ok = True
    for rel_path, expected in list(script_manifest.items()) + list(output_manifest.items()):
        actual = sha256_file(REPO_ROOT / rel_path)
        ok = (actual == expected)
        if not ok:
            all_hashes_ok = False
        hash_checks[rel_path] = {"expected": expected, "actual": actual, "match": ok}

    ast_prod_decisive = count_ast_floats(PROD_DECISIVE)
    ast_prod_control = count_ast_floats(PROD_CONTROL)
    ast_referee = count_ast_floats(pathlib.Path(__file__))

    prod_data = json.loads(PROD_OUT_JSON.read_text(encoding="utf-8"))
    prod_json_floats = count_json_floats(prod_data)

    proc = subprocess.run(
        [sys.executable, "-I", str(PROD_CONTROL)],
        capture_output=True,
        cwd=str(REPO_ROOT),
    )
    ctrl_exit = proc.returncode
    ctrl_stderr_bytes = len(proc.stderr)
    ctrl_stdout = proc.stdout.decode("utf-8", errors="replace").strip()

    ok = (
        all_hashes_ok
        and ast_prod_decisive == 0
        and ast_prod_control == 0
        and ast_referee == 0
        and prod_json_floats == 0
        and ctrl_exit == 1
        and ctrl_stderr_bytes == 0
    )
    return {
        "ok": ok,
        "all_hashes_match": all_hashes_ok,
        "hashes": hash_checks,
        "ast_floats_prod_decisive": ast_prod_decisive,
        "ast_floats_prod_control": ast_prod_control,
        "ast_floats_referee": ast_referee,
        "json_floats_prod_out": prod_json_floats,
        "control_exit_code": ctrl_exit,
        "control_stderr_bytes": ctrl_stderr_bytes,
        "control_stdout": ctrl_stdout,
    }, prod_data


# ============================================================================
# 2. Independent Arithmetic Enumeration: 576 Points -> 288 Pairs -> 16 Fibers
# ============================================================================
def additive_order_mod30(u: int, v: int) -> int:
    for d in range(1, 31):
        if (d * u) % 30 == 0 and (d * v) % 30 == 0:
            return d
    return 0


def build_independent_order30_structure():
    prim_pts = []
    for u in range(30):
        for v in range(30):
            if additive_order_mod30(u, v) == 30:
                prim_pts.append((Fraction(u, 30), Fraction(v, 30)))

    pair_set = set()
    for a, b in prim_pts:
        neg = ((-a) % 1, (-b) % 1)
        # Canonicalize by min(a, 1 - a); tie-break on b
        if a < neg[0] or (a == neg[0] and b <= neg[1]):
            pair_set.add((a, b))
        else:
            pair_set.add(neg)
    pairs = sorted(pair_set)

    fibers = {}
    for a, b in pairs:
        # min(a, 1 - a) = j / 30
        a_min = min(a, (1 - a) % 1)
        j = int(a_min * 30)
        fibers.setdefault(j, []).append((a, b))
    for j in fibers:
        fibers[j].sort()

    j12 = sorted(j for j in fibers if (Fraction(j, 30).denominator % 5 == 0))
    j4_non5 = sorted(j for j in fibers if j not in j12)
    return prim_pts, pairs, fibers, j12, j4_non5


def t_action_pair(a: Fraction, b: Fraction):
    na, nb = a, (b - a) % 1
    neg = ((-na) % 1, (-nb) % 1)
    return (na, nb) if (na < neg[0] or (na == neg[0] and nb <= neg[1])) else neg


# ============================================================================
# 3. Independent Modular Functions (mp.qp + mp.jtheta) & Weierstrass-Taylor L_2
# ============================================================================
def eta_and_e2_jtheta(tau: mp.mpc, dps: int = 40):
    mp.mp.dps = dps
    I = iu()
    pi = mp.pi
    tau = mp.mpc(mp.re(tau), mp.im(tau))
    q = mp.exp(2 * I * pi * tau)
    qh = mp.exp(I * pi * tau)
    eta = mp.exp(I * pi * tau / 12) * mp.qp(q, q)
    e2 = -mp.jtheta(1, 0, qh, derivative=3) / mp.jtheta(1, 0, qh, derivative=1)
    e2_hat = e2 - 3 / (pi * mp.im(tau))
    return eta, e2, e2_hat


def V_FILQ_ref(tau: mp.mpc, n: int, dps: int = 40, drop_nonhol: bool = False):
    mp.mp.dps = dps
    tau = mp.mpc(mp.re(tau), mp.im(tau))
    ty = mp.im(tau)
    eta, e2, e2_hat = eta_and_e2_jtheta(tau, dps=dps)
    e2_use = e2 if drop_nonhol else e2_hat
    return (
        ((2 * ty) ** (-3 * n))
        * (abs(eta) ** (-12 * n))
        * ((mp.mpf(n) * (mp.pi ** 2) * (ty ** 2) / 3) * (abs(e2_use) ** 2) - 3)
    )


def wp_and_wpp_jtheta(z: mp.mpc, qh: mp.mpc, e2: mp.mpc):
    pi = mp.pi
    u = pi * z
    t0 = mp.jtheta(1, u, qh, derivative=0)
    t1 = mp.jtheta(1, u, qh, derivative=1)
    t2 = mp.jtheta(1, u, qh, derivative=2)
    t3 = mp.jtheta(1, u, qh, derivative=3)
    r1 = t1 / t0
    r2 = t2 / t0
    r3 = t3 / t0
    wp_v = (pi ** 2) * (r1 * r1 - r2 - e2 / 3)
    wpp_v = -(pi ** 3) * (r3 - 3 * r1 * r2 + 2 * (r1 ** 3))
    return wp_v, wpp_v


def reduce_fd_sl2z(tau: mp.mpc):
    a, b, c, d = 1, 0, 0, 1
    z = mp.mpc(mp.re(tau), mp.im(tau))
    eps = mp.mpf(10) ** (-28)
    for _ in range(250):
        k = int(mp.nint(mp.re(z)))
        if k != 0:
            z = z - k
            a, b = a - k * c, b - k * d
        if abs(z) < 1 - eps:
            z = -1 / z
            a, b, c, d = -c, -d, a, b
        else:
            break
    return z, c * tau + d


def _build_weierstrass_taylor_steps(segments, qh, e2, g2, order: int):
    steps = []
    half_g2 = g2 / 2
    for za, zb, nsub in segments:
        dz = (zb - za) / nsub
        for s in range(nsub):
            p0, p1 = wp_and_wpp_jtheta(za + s * dz, qh, e2)
            p = [mp.mpc(0)] * (order - 1)
            p[0] = p0
            p[1] = p1
            for m in range(order - 3):
                conv = mp.mpc(0)
                for j in range(m + 1):
                    conv += p[j] * p[m - j]
                p[m + 2] = (6 * conv - (half_g2 if m == 0 else 0)) / ((m + 1) * (m + 2))
            steps.append((dz, [val / 4 for val in p]))
    return steps


def _propagate_weierstrass_taylor(steps, c_val, order: int, want_dc: bool = False):
    y00, y01, y10, y11 = mp.mpc(1), mp.mpc(0), mp.mpc(0), mp.mpc(1)
    d00, d01, d10, d11 = mp.mpc(0), mp.mpc(0), mp.mpc(0), mp.mpc(0)
    for dz, qb in steps:
        q0 = qb[0] + c_val
        u0 = [mp.mpc(0)] * (order + 1)
        u1 = [mp.mpc(0)] * (order + 1)
        u0[0], u0[1] = y00, y10
        u1[0], u1[1] = y01, y11
        if want_dc:
            du0 = [mp.mpc(0)] * (order + 1)
            du1 = [mp.mpc(0)] * (order + 1)
            du0[0], du0[1] = d00, d10
            du1[0], du1[1] = d01, d11
        for m in range(order - 1):
            dn = (m + 1) * (m + 2)
            s0 = q0 * u0[m]
            s1 = q0 * u1[m]
            for j in range(1, m + 1):
                qj = qb[j]
                s0 += qj * u0[m - j]
                s1 += qj * u1[m - j]
            u0[m + 2] = -s0 / dn
            u1[m + 2] = -s1 / dn
            if want_dc:
                ds0 = q0 * du0[m] + u0[m]
                ds1 = q0 * du1[m] + u1[m]
                for j in range(1, m + 1):
                    qj = qb[j]
                    ds0 += qj * du0[m - j]
                    ds1 += qj * du1[m - j]
                du0[m + 2] = -ds0 / dn
                du1[m + 2] = -ds1 / dn
        v0, vp0 = u0[order], order * u0[order]
        v1, vp1 = u1[order], order * u1[order]
        for k in range(order - 1, 0, -1):
            v0 = v0 * dz + u0[k]
            vp0 = vp0 * dz + k * u0[k]
            v1 = v1 * dz + u1[k]
            vp1 = vp1 * dz + k * u1[k]
        y00, y10 = v0 * dz + u0[0], vp0
        y01, y11 = v1 * dz + u1[0], vp1
        if want_dc:
            dv0, dvp0 = du0[order], order * du0[order]
            dv1, dvp1 = du1[order], order * du1[order]
            for k in range(order - 1, 0, -1):
                dv0 = dv0 * dz + du0[k]
                dvp0 = dvp0 * dz + k * du0[k]
                dv1 = dv1 * dz + du1[k]
                dvp1 = dvp1 * dz + k * du1[k]
            d00, d10 = dv0 * dz + du0[0], dvp0
            d01, d11 = dv1 * dz + du1[0], dvp1
    T = mp.matrix([[y00, y01], [y10, y11]])
    return (T, mp.matrix([[d00, d01], [d10, d11]])) if want_dc else T


_WT_L2_CACHE = {}
_WT_C_HINTS = []


def solve_L2_weierstrass_taylor(tau: mp.mpc, dps: int = 34, order: int = 36, use_fd_reduction: bool = True):
    """Independent Weierstrass-Taylor ODE continuation solver for Fuchsian L_2(tau).
    Uses independent basepoint z0 = 4/9 + tau/2, mp.jtheta for wp/wp'/E2/E4/E6,
    and geometric dyadic approach to puncture z = 0."""
    wdps = max(dps + 12, 42)
    mp.mp.dps = wdps
    I = iu()
    pi = mp.pi
    tau = mp.mpc(mp.re(tau), mp.im(tau))

    if use_fd_reduction:
        z_fd, denom_fd = reduce_fd_sl2z(tau)
        tau_w = mp.mpc(abs(mp.re(z_fd)), mp.im(z_fd))
    else:
        tau_w = tau
        denom_fd = mp.mpc(1)

    key = (mp.nstr(mp.re(tau_w), 20), mp.nstr(mp.im(tau_w), 20), dps, order, use_fd_reduction)
    if key in _WT_L2_CACHE:
        return _WT_L2_CACHE[key] - mp.log(abs(denom_fd))

    ty = mp.im(tau_w)
    qh = mp.exp(I * pi * tau_w)
    _, e2, _ = eta_and_e2_jtheta(tau_w, dps=wdps)
    th2 = mp.exp(I * pi * tau_w / 4) * mp.jtheta(3, pi * tau_w / 2, qh)
    th3 = mp.jtheta(3, 0, qh)
    th4 = mp.jtheta(4, 0, qh)
    e4 = (th2 ** 8 + th3 ** 8 + th4 ** 8) / 2
    e6 = (th3 ** 4 + th4 ** 4) * (th2 ** 4 + th3 ** 4) * (th4 ** 4 - th2 ** 4) / 2
    g2 = (4 * (pi ** 4) / 3) * e4
    g3 = (8 * (pi ** 6) / 27) * e6

    # Independent basepoint z0 = 4/9 + tau_w / 2 (well clear of all lattice poles)
    z0 = fr(4, 9) + tau_w / 2
    n_a = 12 if order >= 34 else (10 if order >= 28 else 8)
    if ty < fr(4, 5):
        n_a = max(n_a, int(mp.ceil(10 / ty)))
    if not use_fd_reduction:
        n_a = max(n_a, 16)
    seg_a = [(z0, z0 + 1, n_a)]
    if ty <= fr(3, 2):
        n_b_scale = (n_a + 4) if (not use_fd_reduction) else n_a
        n_b = max(n_b_scale, int(mp.ceil(abs(tau_w) * n_b_scale)))
        seg_b = [(z0, z0 + tau_w, n_b)]
    else:
        m1 = mp.mpc(mp.re(z0), mp.im(z0) + (ty - 1) / 2)
        m2 = mp.mpc(mp.re(z0 + tau_w), mp.im(z0 + tau_w) - (ty - 1) / 2)
        scale_far = 5 if order >= 34 else (4 if order >= 28 else 3)
        scale_mid = 12 if order >= 34 else (10 if order >= 28 else 8)
        seg_b = [
            (z0, m1, max(4, int(mp.ceil(abs(m1 - z0) * scale_far)))),
            (m1, m2, max(scale_mid, int(mp.ceil(abs(m2 - m1) * scale_mid)))),
            (m2, z0 + tau_w, max(4, int(mp.ceil(abs(z0 + tau_w - m2) * scale_far)))),
        ]

    steps_a = _build_weierstrass_taylor_steps(seg_a, qh, e2, g2, order)
    steps_b = _build_weierstrass_taylor_steps(seg_b, qh, e2, g2, order)

    c_val = mp.mpc(pi * pi / 12, 0)
    if use_fd_reduction and _WT_C_HINTS:
        bz, bc = min(_WT_C_HINTS, key=lambda item: abs(item[0] - tau_w))
        if abs(bz - tau_w) < fr(9, 10):
            c_val = bc

    tol_c = mp.mpf(10) ** (-(dps - 5))
    floor_mr = mp.mpf(10) ** (-28 if order >= 38 else (-20 if order >= 34 else -14))
    step_tol = mp.mpf(10) ** (-28 if order >= 38 else (-21 if order >= 34 else -16))
    prev_mr = mp.mpf(10) ** 10
    for it in range(16):
        Ta, dTa = _propagate_weierstrass_taylor(steps_a, c_val, order, True)
        Tb, dTb = _propagate_weierstrass_taylor(steps_b, c_val, order, True)
        Tab = Ta * Tb
        dTab = dTa * Tb + Ta * dTb
        trs = [Ta[0, 0] + Ta[1, 1], Tb[0, 0] + Tb[1, 1], Tab[0, 0] + Tab[1, 1]]
        dtrs = [dTa[0, 0] + dTa[1, 1], dTb[0, 0] + dTb[1, 1], dTab[0, 0] + dTab[1, 1]]
        scales = [max(mp.mpf(1), abs(v)) for v in trs]
        res = [mp.im(v) / sc for v, sc in zip(trs, scales)]
        mr = max(abs(r) for r in res)
        if mr < tol_c or (it >= 2 and mr > prev_mr * fr(9, 10) and mr < floor_mr):
            break
        prev_mr = mr
        df = [dv / sc for dv, sc in zip(dtrs, scales)]
        J = mp.matrix([[mp.im(d), mp.re(d)] for d in df])
        rv = mp.matrix([-r for r in res])
        step = mp.lu_solve(J.T * J, J.T * rv)
        smag = max(abs(step[0]), abs(step[1]))
        if smag > 5:
            step = step * (mp.mpf(5) / smag)
        c_val += mp.mpc(step[0], step[1])
        if smag < step_tol and mr < floor_mr:
            break

    Ta = _propagate_weierstrass_taylor(steps_a, c_val, order, False)
    Tb = _propagate_weierstrass_taylor(steps_b, c_val, order, False)

    def to_mob(T):
        M = mp.matrix([[T[1, 1], T[0, 1]], [T[1, 0], T[0, 0]]])
        return M / mp.sqrt(M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0])

    Tp = Tb * Ta * (Tb ** -1) * (Ta ** -1)
    Aa, P0 = to_mob(Ta), to_mob(Tp)
    pf = (P0[0, 0] - P0[1, 1]) / (2 * P0[1, 0])
    da = mp.sqrt((Aa[0, 0] - Aa[1, 1]) ** 2 + 4 * Aa[0, 1] * Aa[1, 0])
    fa1 = (Aa[0, 0] - Aa[1, 1] + da) / (2 * Aa[1, 0])
    fa2 = (Aa[0, 0] - Aa[1, 1] - da) / (2 * Aa[1, 0])
    g0 = mp.matrix([[1, -fa1], [1, -pf]])
    ssc = (g0[0, 0] * fa2 + g0[0, 1]) / (g0[1, 0] * fa2 + g0[1, 1])
    g = mp.matrix([[1 / ssc, -fa1 / ssc], [1, -pf]])
    g = g / mp.sqrt(g[0, 0] * g[1, 1] - g[0, 1] * g[1, 0])
    if mp.im(g[0, 1] / g[1, 1]) < 0:
        g = mp.matrix([[I, 0], [0, -I]]) * g
    RP = g * P0 * (g ** -1)
    RP = RP / RP[0, 0]
    lam = abs(mp.re(RP[0, 1]))

    # Geometric dyadic approach directly along the ray z0 -> 0 inside the fundamental parallelogram
    # (0, 1) + (0, 1)*tau_w, so it works identically for ANY tau_w without crossing any cycle boundary!
    zs = (z0 / abs(z0)) * min(fr(1, 24), ty / 16)
    in_pts = [z0]
    cur = z0
    while abs(cur) > abs(zs) * 2:
        cur = cur / 2
        in_pts.append(cur)
    in_pts.append(zs)
    n_in = 8 if order >= 34 else 6
    seg_in = [(p1, p2, max(n_in, int(mp.ceil(abs(p2 - p1) * n_in)))) for p1, p2 in zip(in_pts[:-1], in_pts[1:])]
    Tin = _propagate_weierstrass_taylor(_build_weierstrass_taylor_steps(seg_in, qh, e2, g2, order), c_val, order, False)

    Mf = 60 if order >= 34 else 48
    laur = {1: g2 / 20, 2: g3 / 28}
    for n in range(3, Mf // 2 + 2):
        laur[n] = (mp.mpf(3) / ((2 * n + 3) * (n - 2))) * sum(laur[m] * laur[n - 1 - m] for m in range(1, n - 1))
    Qc = [mp.mpc(0)] * (Mf + 1)
    Qc[0] = c_val
    for n in range(1, Mf // 2 + 1):
        Qc[2 * n] = laur[n] / 4
    al = [mp.mpc(0)] * (Mf + 1)
    be = [mp.mpc(0)] * (Mf + 1)
    al[0] = mp.mpc(1)
    for m in range(1, Mf + 1):
        al[m] = -sum(Qc[j] * al[m - 2 - j] for j in range(m - 1)) / (m * m)
        be[m] = -(2 * m * al[m] + sum(Qc[j] * be[m - 2 - j] for j in range(m - 1))) / (m * m)
    gloc = sum(be[k] * (zs ** k) for k in range(Mf + 1)) / sum(al[k] * (zs ** k) for k in range(Mf + 1))
    wzs = Tin[0, 1] / Tin[0, 0]
    uzs = (g[0, 0] * wzs + g[0, 1]) / (g[1, 0] * wzs + g[1, 1])
    imB = mp.im(uzs) + (lam / (2 * pi)) * (mp.log(abs(zs)) + mp.re(gloc))
    L2_w = mp.re(pi - (2 * pi / lam) * imB)

    _WT_L2_CACHE[key] = L2_w
    if use_fd_reduction:
        _WT_C_HINTS.append((tau_w, c_val))
    return L2_w - mp.log(abs(denom_fd))


def solve_L2_gbs_cross_check_at_i(dps: int = 34):
    """Completely distinct 2nd ODE algorithm (Gragg-Bulirsch-Stoer modified midpoint + Neville
    extrapolation in h^2, exploiting exact Z_4 symmetry c(i) = 0) to cross-certify L_2(i)."""
    mp.mp.dps = dps + 8
    I = iu()
    pi = mp.pi
    tau = mp.mpc(0, 1)
    qh = mp.exp(I * pi * tau)
    _, e2, _ = eta_and_e2_jtheta(tau, dps=dps + 8)
    th2, th3, th4 = mp.jtheta(2, 0, qh), mp.jtheta(3, 0, qh), mp.jtheta(4, 0, qh)
    e4 = (th2 ** 8 + th3 ** 8 + th4 ** 8) / 2
    e6 = (th3 ** 4 + th4 ** 4) * (th2 ** 4 + th3 ** 4) * (th4 ** 4 - th2 ** 4) / 2
    g2 = (4 * (pi ** 4) / 3) * e4
    g3 = (8 * (pi ** 6) / 27) * e6

    def Q_fn(pt):
        u = pi * pt
        t0 = mp.jtheta(1, u, qh, derivative=0)
        t1 = mp.jtheta(1, u, qh, derivative=1)
        t2 = mp.jtheta(1, u, qh, derivative=2)
        return ((pi ** 2) * ((t1 / t0) ** 2 - t2 / t0 - e2 / 3)) / 4

    def gbs_step(za, zb, Y0, tol):
        H = zb - za
        tab = []
        ns = [2 * (k + 1) for k in range(10)]
        for k, n in enumerate(ns):
            h = H / n
            q0 = Q_fn(za)
            u00, u01, v00, v01 = Y0
            u10, u11 = u00 + h * v00, u01 + h * v01
            v10, v11 = v00 - h * q0 * u00, v01 - h * q0 * u01
            h2 = 2 * h
            for m in range(1, n):
                qm = Q_fn(za + m * h)
                un0, un1 = u00 + h2 * v10, u01 + h2 * v11
                vn0, vn1 = v00 - h2 * qm * u10, v01 - h2 * qm * u11
                u00, u01, v00, v01 = u10, u11, v10, v11
                u10, u11, v10, v11 = un0, un1, vn0, vn1
            qn = Q_fn(zb)
            yf = (
                (u10 + u00 + h * v10) / 2,
                (u11 + u01 + h * v11) / 2,
                (v10 + v00 - h * qn * u10) / 2,
                (v11 + v01 - h * qn * u11) / 2,
            )
            row = [yf]
            for j in range(1, k + 1):
                denom = ((mp.mpf(n) / mp.mpf(ns[k - j])) ** 2) - 1
                ps, pu = row[j - 1], tab[k - 1][j - 1]
                row.append(tuple(ps[idx] + (ps[idx] - pu[idx]) / denom for idx in range(4)))
            tab.append(row)
            if k >= 3:
                err = max(abs(row[k][idx] - row[k - 1][idx]) for idx in range(4))
                sc = max(mp.mpf(1), max(abs(row[k][idx]) for idx in range(4)))
                if err < tol * sc:
                    return row[k]
        return tab[-1][-1]

    def gbs_path(segs, tol):
        Y = (mp.mpc(1), mp.mpc(0), mp.mpc(0), mp.mpc(1))
        for za, zb, nsub in segs:
            dz = (zb - za) / nsub
            for s in range(nsub):
                Y = gbs_step(za + s * dz, za + (s + 1) * dz, Y, tol)
        return mp.matrix([[Y[0], Y[1]], [Y[2], Y[3]]])

    z0 = fr(1, 2) + I / 2
    tol = mp.mpf(10) ** (-28)
    Ta = gbs_path([(z0, z0 + 1, 8)], tol)
    Tb = gbs_path([(z0, z0 + I, 8)], tol)

    def to_mob(T):
        M = mp.matrix([[T[1, 1], T[0, 1]], [T[1, 0], T[0, 0]]])
        return M / mp.sqrt(M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0])

    Tp = Tb * Ta * (Tb ** -1) * (Ta ** -1)
    Aa, P0 = to_mob(Ta), to_mob(Tp)
    pf = (P0[0, 0] - P0[1, 1]) / (2 * P0[1, 0])
    da = mp.sqrt((Aa[0, 0] - Aa[1, 1]) ** 2 + 4 * Aa[0, 1] * Aa[1, 0])
    fa1 = (Aa[0, 0] - Aa[1, 1] + da) / (2 * Aa[1, 0])
    fa2 = (Aa[0, 0] - Aa[1, 1] - da) / (2 * Aa[1, 0])
    g0 = mp.matrix([[1, -fa1], [1, -pf]])
    ssc = (g0[0, 0] * fa2 + g0[0, 1]) / (g0[1, 0] * fa2 + g0[1, 1])
    g = mp.matrix([[1 / ssc, -fa1 / ssc], [1, -pf]])
    g = g / mp.sqrt(g[0, 0] * g[1, 1] - g[0, 1] * g[1, 0])
    if mp.im(g[0, 1] / g[1, 1]) < 0:
        g = mp.matrix([[I, 0], [0, -I]]) * g
    RP = g * P0 * (g ** -1)
    RP = RP / RP[0, 0]
    lam = abs(mp.re(RP[0, 1]))

    zs = (z0 / abs(z0)) * fr(1, 32)
    in_pts = [z0, z0 / 2, z0 / 4, z0 / 8, z0 / 16, zs]
    Tin = gbs_path([(p1, p2, 6) for p1, p2 in zip(in_pts[:-1], in_pts[1:])], tol)

    Mf = 56
    laur = {1: g2 / 20, 2: g3 / 28}
    for n in range(3, Mf // 2 + 2):
        laur[n] = (mp.mpf(3) / ((2 * n + 3) * (n - 2))) * sum(laur[m] * laur[n - 1 - m] for m in range(1, n - 1))
    Qc = [mp.mpc(0)] * (Mf + 1)
    for n in range(1, Mf // 2 + 1):
        Qc[2 * n] = laur[n] / 4
    al = [mp.mpc(0)] * (Mf + 1)
    be = [mp.mpc(0)] * (Mf + 1)
    al[0] = mp.mpc(1)
    for m in range(1, Mf + 1):
        al[m] = -sum(Qc[j] * al[m - 2 - j] for j in range(m - 1)) / (m * m)
        be[m] = -(2 * m * al[m] + sum(Qc[j] * be[m - 2 - j] for j in range(m - 1))) / (m * m)
    gloc = sum(be[k] * (zs ** k) for k in range(Mf + 1)) / sum(al[k] * (zs ** k) for k in range(Mf + 1))
    wzs = Tin[0, 1] / Tin[0, 0]
    uzs = (g[0, 0] * wzs + g[0, 1]) / (g[1, 0] * wzs + g[1, 1])
    imB = mp.im(uzs) + (lam / (2 * pi)) * (mp.log(abs(zs)) + mp.re(gloc))
    return mp.re(pi - (2 * pi / lam) * imB)


# ============================================================================
# 4. Independent Frame C Engine (mp.jtheta + Pauli Quaternions + mp.svd_c)
# ============================================================================
class RefereeFrameC:
    SIXY = {"Q": 1, "u": -4, "d": 2, "L": -3, "e": 6}
    SECTORS = (("up", "Q", "u", 3), ("down", "Q", "d", 3), ("lep", "L", "e", 1))

    def __init__(self, tau: mp.mpc, L2: mp.mpf, dps: int = 38):
        self.dps = dps
        mp.mp.dps = dps
        I = iu()
        pi = mp.pi
        self.tau = mp.mpc(mp.re(tau), mp.im(tau))
        self.ty = mp.im(self.tau)
        self.sqrt_ty = mp.sqrt(self.ty)
        self.L2 = mp.mpf(L2)
        self.exp_m2L2 = mp.exp(-2 * self.L2)
        self.q = mp.exp(2 * I * pi * self.tau)
        self.qh = mp.exp(I * pi * self.tau)
        self.eta = mp.exp(I * pi * self.tau / 12) * mp.qp(self.q, self.q)
        # Branch-cut-free for all tau in H (avoids mp.jtheta(1/2, ..., qh) principal qh^(1/4) jump for Re(tau) > 1)
        self.t1p_z = 2 * pi * (self.eta ** 3)
        self.K_q = int(mp.ceil((dps * mp.mpf(231)) / (mp.mpf(628) * self.ty))) + 5

        # Independent quaternion basis built explicitly from Pauli matrices sigma_1, sigma_2, sigma_3
        sig1 = mp.matrix([[0, 1], [1, 0]])
        sig2 = mp.matrix([[0, -I], [I, 0]])
        sig3 = mp.matrix([[1, 0], [0, -1]])
        e1 = mp.eye(2)
        ei = I * sig3
        ej = I * sig2
        ek = I * sig1
        eps = ej
        units = {"1": e1, "i": ei, "j": ej, "k": ek}
        keys = ("1", "i", "j", "k")

        # Dual basis via direct linear solve of Gram system G * c = e_idx
        G = mp.matrix([
            [sum((eps * units[ka])[r, c] * units[kb][r, c] for r in range(2) for c in range(2)) for kb in keys]
            for ka in keys
        ])
        self.edual = {}
        for idx, kl in enumerate(keys):
            sol = mp.lu_solve(G, mp.matrix([1 if r == idx else 0 for r in range(4)]))
            M = mp.zeros(2, 2)
            for bi, bk in enumerate(keys):
                M += sol[bi] * units[bk]
            self.edual[kl] = M

        # Branch-cut-free theta_2(0, tau) = exp(i pi tau / 4) * theta_3(pi tau / 2, qh)
        th2 = mp.exp(I * pi * self.tau / 4) * mp.jtheta(3, pi * self.tau / 2, self.qh)
        th3 = mp.jtheta(3, 0, self.qh)
        th4 = mp.jtheta(4, 0, self.qh)
        denom = 24 * (self.eta ** 3)
        c0 = -(th2 ** 2) * (th3 ** 4 + th4 ** 4) / denom
        c1 = (th4 ** 2) * (th2 ** 4 + th3 ** 4) / denom
        c2 = I * (th3 ** 2) * (th2 ** 4 - th4 ** 4) / denom
        S = c0 * ei + c1 * ej + c2 * ek
        blocks = (ej, ei, ek)
        self.T_S = [[blocks[r].T * eps * S * blocks[c] for c in range(3)] for r in range(3)]
        self._thc_cache = {}
        self._wt_cache = {}
        self._Y_cache = {}
        self._cw_cache = {}

    def theta_char(self, ca: Fraction, cb: Fraction):
        a_shift = round(ca)
        ar = ca - a_shift
        b_shift = math.floor(cb)
        br = cb - b_shift
        key = (ar, br)
        if key not in self._thc_cache:
            mp.mp.dps = self.dps
            I = iu()
            pi = mp.pi
            am = mp_from_frac(ar)
            bm = mp_from_frac(br)
            z = pi * (am * self.tau + bm)
            self._thc_cache[key] = (
                mp.exp(I * pi * self.tau * am * am + 2 * I * pi * am * bm)
                * mp.jtheta(3, z, self.qh)
            )
        val = self._thc_cache[key]
        if b_shift != 0:
            mp.mp.dps = self.dps
            val = mp.exp(2 * iu() * mp.pi * mp_from_frac(ar) * b_shift) * val
        return val

    def weight_sqrt(self, al: Fraction, be: Fraction):
        al_r = al - math.floor(al)
        be_r = be - math.floor(be)
        key = (al_r, be_r)
        if key not in self._wt_cache:
            mp.mp.dps = self.dps
            I = iu()
            pi = mp.pi
            am = mp_from_frac(al_r)
            bm = mp_from_frac(be_r)
            zr = am * self.tau + bm

            t0 = mp.jtheta(1, pi * zr, self.qh, derivative=0)
            t1 = mp.jtheta(1, pi * zr, self.qh, derivative=1)
            a0 = 2 * I * pi * am + pi * t1 / t0

            if al_r != 0:
                first = -pi * (2 * mp.log(2) + mp.log(self.ty) + mp.digamma(am) + mp.digamma(1 - am))
                zrow = mp.mpf(0)
            else:
                first = pi * (2 * mp.euler - 2 * mp.log(2) - mp.log(self.ty))
                zrow = self.ty * (pi ** 2) / (mp.sin(pi * bm) ** 2)

            # Direct non-recurrent mp.exp Fourier sum
            tot = mp.mpf(0)
            k0 = 0 if al_r != 0 else 1
            for k in range(k0, self.K_q + 1):
                m = am + k
                w = mp.exp(2 * I * pi * (m * self.tau + bm))
                tot += (2 * pi / m) * mp.re(w / (1 - w))
            for kp in range(1, self.K_q + 1):
                m_abs = kp - am
                w = mp.exp(2 * I * pi * (m_abs * self.tau - bm))
                tot += (2 * pi / m_abs) * mp.re(w / (1 - w))

            Fu = first + zrow + tot
            c = Fu + pi * mp.log(self.ty) - 2 * pi * (mp.euler + mp.log(pi)) - pi * (abs(a0) ** 2) * self.exp_m2L2
            arg = 2 * pi * self.L2 + c
            self._wt_cache[key] = mp.sqrt(arg) if arg > 0 else mp.mpf(0)
        return self._wt_cache[key]

    @staticmethod
    def _is_odd_spin(pair_c) -> bool:
        h = Fraction(1, 2)
        return (pair_c[0] - h).denominator == 1 and (pair_c[1] - h).denominator == 1

    def Y_matrix(self, a: Fraction, b: Fraction, sector: str):
        key = (a, b, sector)
        if key not in self._Y_cache:
            mp.mp.dps = self.dps
            I = iu()
            pi = mp.pi
            h = Fraction(1, 2)
            sec_lookup = {s: (ql_s, qr_s) for s, ql_s, qr_s, _ in self.SECTORS}
            ql_s, qr_s = sec_lookup[sector]
            ql, qr = self.SIXY[ql_s], self.SIXY[qr_s]
            x0, x1 = ql * a, 2 * ql * b
            y0, y1 = qr * a, 2 * qr * b
            ap, am = x0 + y0, x0 - y0
            bp, bm = (x1 + y1) / 2, (x1 - y1) / 2
            ef = mp.exp(-2 * I * pi * mp_from_frac(x0))
            kap = {"1": -I * ef, "i": mp.mpc(-1), "j": -ef, "k": I}
            cs = {"1": (ap + h, bp + h), "i": (ap + h, bp), "j": (ap, bp + h), "k": (ap, bp)}
            ds = {"1": (am + h, bm + h), "i": (am + h, bm), "j": (am, bm + h), "k": (am, bm)}
            Mw = mp.zeros(2, 2)
            for lbl in ("1", "i", "j", "k"):
                if self._is_odd_spin(cs[lbl]) or self._is_odd_spin(ds[lbl]):
                    continue
                R = kap[lbl] * self.theta_char(cs[lbl][0], cs[lbl][1]) * self.theta_char(ds[lbl][0], ds[lbl][1]) / self.t1p_z
                wt = self.weight_sqrt(cs[lbl][0] - h, cs[lbl][1] - h)
                Mw += (wt * R) * self.edual[lbl]
            Y = mp.matrix([
                [
                    self.sqrt_ty * sum(self.T_S[r][c][m, n] * Mw[m, n] for m in range(2) for n in range(2))
                    for c in range(3)
                ]
                for r in range(3)
            ])
            self._Y_cache[key] = Y
        return self._Y_cache[key]

    def pair_cw_svd(self, a: Fraction, b: Fraction):
        """Non-squaring mp.svd_c evaluation of (tr2, v4, vcw1) with N_c = (3, 3, 1), 1/(64 pi^2)."""
        key = (a, b)
        if key not in self._cw_cache:
            mp.mp.dps = self.dps
            inv64 = 1 / (64 * (mp.pi ** 2))
            cut = mp.mpf(10) ** (-55)
            tr2 = mp.mpf(0)
            v4 = mp.mpf(0)
            vcw = mp.mpf(0)
            for sec, _, _, nc in self.SECTORS:
                Y = self.Y_matrix(a, b, sec)
                svs = mp.svd_c(Y, compute_uv=False)
                for sv in svs:
                    lv = sv * sv
                    tr2 += nc * lv
                    v4 += nc * (lv * lv)
                    if lv > cut:
                        vcw -= inv64 * nc * (lv * lv) * (mp.log(lv) - fr(3, 2))
            self._cw_cache[key] = (tr2, v4, vcw)
        return self._cw_cache[key]


# ============================================================================
# 5. Independent Mezzadri Householder QR Haar U(3) Generator (Guardrail 3)
# ============================================================================
def householder_haar_u3(rng: random.Random):
    """Mezzadri (2007) exact Haar-distributed unitary in U(3) via explicit Householder QR."""
    I = iu()
    Z = mp.zeros(3, 3)
    for r in range(3):
        for c in range(3):
            u1 = mp.mpf(rng.randrange(1, 1 << 53)) / mp.mpf(1 << 53)
            u2 = mp.mpf(rng.randrange(1, 1 << 53)) / mp.mpf(1 << 53)
            rad = mp.sqrt(-2 * mp.log(u1))
            ang = 2 * mp.pi * u2
            Z[r, c] = rad * (mp.cos(ang) + I * mp.sin(ang))

    R = Z.copy()
    Q = mp.eye(3)
    for k in range(2):
        x = [R[i, k] for i in range(k, 3)]
        norm_x = mp.sqrt(mp.fsum(abs(val) ** 2 for val in x))
        ph = (x[0] / abs(x[0])) if abs(x[0]) > 0 else mp.mpc(1)
        alpha = -ph * norm_x
        v = [x[0] - alpha] + x[1:]
        v_norm2 = mp.fsum(abs(val) ** 2 for val in v)
        # Build 3x3 Householder reflection H_k = I - 2 (v v^H) / (v^H v) embedded in rows/cols k..2
        H = mp.eye(3)
        for i in range(k, 3):
            for j in range(k, 3):
                H[i, j] -= 2 * v[i - k] * mp.conj(v[j - k]) / v_norm2
        R = H * R
        Q = Q * H.H

    # Mezzadri diagonal phase normalization so Q is exact Haar on U(3)
    D = mp.zeros(3, 3)
    for k in range(3):
        D[k, k] = R[k, k] / abs(R[k, k])
    U = Q * D
    err_mat = U.H * U - mp.eye(3)
    unit_err = mp.sqrt(mp.fsum(abs(err_mat[r, c]) ** 2 for r in range(3) for c in range(3)))
    return U, unit_err


# ============================================================================
# 6. Independent V1 Verification
# ============================================================================
def verify_v1(prim_pts, pairs, fibers, j12, j4_non5, prod_v1):
    sizes_12_desc = sorted([len(fibers[j]) for j in j12], reverse=True)
    sizes_4_ordered = [len(fibers[j]) for j in (0, 5, 10, 15)]
    exact_sizes_ok = (
        len(prim_pts) == 576
        and len(pairs) == 288
        and sizes_12_desc == [30, 30, 30, 30, 20, 20, 15, 15, 15, 15, 10, 10]
        and sizes_4_ordered == [4, 24, 12, 8]
    )

    all_16_t_inv = True
    t_orbits_by_j = {}
    for j, pts in fibers.items():
        pset = set(pts)
        for a, b in pts:
            if t_action_pair(a, b) not in pset:
                all_16_t_inv = False
        if j in j12:
            rem = set(pts)
            orbs = []
            while rem:
                cur = min(rem)
                orb = []
                while cur in rem:
                    rem.remove(cur)
                    orb.append(cur)
                    cur = t_action_pair(cur[0], cur[1])
                orbs.append(orb)
            t_orbits_by_j[j] = orbs

    total_t_orbits = sum(len(v) for v in t_orbits_by_j.values())
    t_orbit_counts_match = all(
        len(t_orbits_by_j[j]) == prod_v1["T_orbit_counts_by_j"][str(j)] for j in j12
    )

    # Independent Galois group Gal(Q(zeta_30)^+/Q) = (Z/30Z)^x / {+-1}:
    # Explicitly compute multiplicative orders in (Z/30Z)^x / {+-1} (Guardrail 2)!
    units_mod30 = [u for u in range(1, 30) if math.gcd(u, 30) == 1]
    gal_reps = sorted({min(u, 30 - u) for u in units_mod30})
    gal_orders = {}
    for u in gal_reps:
        cur = u
        ord_u = 1
        while min(cur % 30, (-cur) % 30) != 1:
            cur = (cur * u) % 30
            ord_u += 1
        gal_orders[str(u)] = ord_u
    sorted_orders = sorted(gal_orders.values())
    is_v4 = (sorted_orders == [1, 2, 2, 2])
    is_c4 = (sorted_orders == [1, 2, 4, 4])
    seen_j = set()
    gal_orbits = []
    for j in j12:
        if j in seen_j:
            continue
        orb = sorted({min((u * j) % 30, (-u * j) % 30) for u in gal_reps})
        seen_j.update(orb)
        gal_orbits.append(orb)
    expected_gal_orbits = [[1, 7, 11, 13], [2, 4, 8, 14], [3, 9], [6, 12]]
    gal_orbits_ok = (len(gal_reps) == 4 and gal_orbits == expected_gal_orbits)
    prod_gal_iso = prod_v1.get("galois_group_isomorphism", "")
    prod_gal_orders = prod_v1.get("galois_element_orders_mod30_pm1", {})
    prod_gal_orbits = [o["j_members"] for o in prod_v1.get("galois_C4_orbits", [])]
    gal_c4_matches_prod = (
        is_c4
        and (not is_v4)
        and prod_gal_iso == "C_4"
        and prod_gal_orders == gal_orders
        and prod_gal_orbits == gal_orbits
    )

    # 1/60-grid check at x = 13/100, y = 28 -> 36 (dps = 96, frozen L_2 = 22493/10000)
    # Test all 16 T-orbit reps + 12 additional points (>= 28 points covering all 16 T-orbits & all 12 chords)
    check_pts = {}
    for j in j12:
        sel = [orb[0] for orb in t_orbits_by_j[j]]
        # Add at least 1 extra non-rep point per chord
        for p in fibers[j]:
            if p not in sel:
                sel.append(p)
                break
        check_pts[j] = sorted(set(sel))
    n_grid60_tested = sum(len(v) for v in check_pts.values())

    dps_96 = 96
    mp.mp.dps = dps_96
    x_col = fr(13, 100)
    L_froz = fr(22493, 10000)
    y1, y2 = 28, 36
    eng1 = RefereeFrameC(mp.mpc(x_col, mp.mpf(y1)), L_froz, dps=dps_96)
    eng2 = RefereeFrameC(mp.mpc(x_col, mp.mpf(y2)), L_froz, dps=dps_96)
    den_rate = mp.pi * mp.mpf(y2 - y1)

    grid60_mismatches = 0
    max_snap_res = mp.mpf(0)
    ref_grid60 = {}
    for j in j12:
        expected_tup = tuple(prod_v1["chord_grid60_by_j"][str(j)])
        tups_seen = set()
        for a, b in check_pts[j]:
            vals_y = []
            for eng in (eng1, eng2):
                svs, Us = {}, {}
                for sec in ("up", "down"):
                    Uu, Sv, _ = mp.svd_c(eng.Y_matrix(a, b, sec))
                    order_idx = sorted(range(3), key=lambda k: abs(Sv[k]))
                    svs[sec] = [abs(Sv[k]) for k in order_idx]
                    Us[sec] = mp.matrix([[Uu[r, order_idx[c]] for c in range(3)] for r in range(3)])
                Svl = mp.svd_c(eng.Y_matrix(a, b, "lep"), compute_uv=False)
                svs["lep"] = sorted(abs(x) for x in Svl)
                V = Us["up"].H * Us["down"]
                vals_y.append([
                    svs["up"][1] / svs["up"][2], svs["up"][0] / svs["up"][2],
                    svs["down"][1] / svs["down"][2], svs["down"][0] / svs["down"][2],
                    svs["lep"][1] / svs["lep"][2], svs["lep"][0] / svs["lep"][2],
                    abs(V[0, 1]), abs(V[1, 2]), abs(V[0, 2]),
                ])
            tup = []
            for v1, v2 in zip(vals_y[0], vals_y[1]):
                rate = -(mp.log(v2) - mp.log(v1)) / den_rate
                k60 = int(mp.nint(rate * 60))
                res = abs(rate - fr(k60, 60))
                if res > max_snap_res:
                    max_snap_res = res
                tup.append(k60)
            tup_t = tuple(tup)
            tups_seen.add(tup_t)
            if tup_t != expected_tup:
                grid60_mismatches += 1
        ref_grid60[str(j)] = list(next(iter(tups_seen)))

    # T-invariance (< 1e-25) vs S-breaking (> 0.5) of individual chords & S-invariance of all-288
    # Compute L_2 at tau0, tauT, tauS DIRECTLY via Weierstrass-Taylor WITHOUT reduce_to_fd shortcut on tauS!
    mp.mp.dps = 38
    tau0 = mp.mpc(fr(23, 100), fr(137, 100))
    tauT = tau0 + 1
    tauS = -1 / tau0
    L2_0 = solve_L2_weierstrass_taylor(tau0, dps=36, order=38, use_fd_reduction=False)
    L2_T = solve_L2_weierstrass_taylor(tauT, dps=36, order=38, use_fd_reduction=False)
    L2_S = solve_L2_weierstrass_taylor(tauS, dps=36, order=38, use_fd_reduction=False)
    # Under S: tauS = -1/tau0 => L_2(tauS) = L_2(tau0) + ln|tau0|
    L2_S_cov_err = abs((L2_S - mp.log(abs(tau0))) - L2_0) / abs(L2_0)
    L2_T_cov_err = abs(L2_T - L2_0) / abs(L2_0)

    eng0 = RefereeFrameC(tau0, L2_0, dps=38)
    engT = RefereeFrameC(tauT, L2_T, dps=38)
    engS = RefereeFrameC(tauS, L2_S, dps=38)

    def vcw_sum(eng, pts, eq288=True):
        s = mp.fsum(eng.pair_cw_svd(a, b)[2] for a, b in pts)
        return s * fr(288, len(pts)) if eq288 else s

    t_chord_max_err = mp.mpf(0)
    s_chord_max_diff = mp.mpf(0)
    for j in j12:
        v0 = vcw_sum(eng0, fibers[j])
        vT = vcw_sum(engT, fibers[j])
        vS = vcw_sum(engS, fibers[j])
        t_chord_max_err = max(t_chord_max_err, abs(v0 - vT) / max(mp.mpf(1), abs(v0)))
        s_chord_max_diff = max(s_chord_max_diff, abs(v0 - vS) / max(mp.mpf(1), abs(v0)))

    v288_0 = vcw_sum(eng0, pairs, eq288=False)
    v288_S = vcw_sum(engS, pairs, eq288=False)
    all288_S_err = abs(v288_0 - v288_S) / abs(v288_0)

    v1_ok = (
        exact_sizes_ok
        and all_16_t_inv
        and total_t_orbits == 16
        and t_orbit_counts_match
        and gal_orbits_ok
        and gal_c4_matches_prod
        and n_grid60_tested >= 28
        and grid60_mismatches == 0
        and max_snap_res < fr(1, 200)
        and t_chord_max_err < mp.mpf(10) ** (-25)
        and s_chord_max_diff > fr(1, 2)
        and all288_S_err < mp.mpf(10) ** (-25)
    )
    return {
        "ok": v1_ok,
        "n_prim_order30_pts": len(prim_pts),
        "n_pairs": len(pairs),
        "sizes_12_desc": sizes_12_desc,
        "sizes_4_non5": sizes_4_ordered,
        "all_16_fibers_T_invariant": all_16_t_inv,
        "total_T_orbits_12": total_t_orbits,
        "T_orbit_counts_match_prod": t_orbit_counts_match,
        "galois_reps": gal_reps,
        "galois_element_orders": gal_orders,
        "galois_is_C4": is_c4,
        "galois_is_V4": is_v4,
        "galois_C4_matches_prod": gal_c4_matches_prod,
        "galois_orbits": gal_orbits,
        "n_grid60_pts_tested": n_grid60_tested,
        "grid60_mismatches": grid60_mismatches,
        "max_grid60_res_28_36": sfmt(max_snap_res, 8),
        "direct_L2_T_cov_rel_err": sfmt(L2_T_cov_err, 8),
        "direct_L2_S_cov_rel_err": sfmt(L2_S_cov_err, 8),
        "single_chord_T_rel_err": sfmt(t_chord_max_err, 8),
        "single_chord_S_max_rel_diff": sfmt(s_chord_max_diff, 8),
        "all288_S_rel_err": sfmt(all288_S_err, 8),
    }


# ============================================================================
# 7. Independent V2 Verification (4 Canonical Vacua + Non-Squaring SVD + Haar)
# ============================================================================
def locate_y_filq1_indep(dps: int = 40):
    """Locate y_{FILQ,1}^* independently via Newton/secant on dV_{FILQ,1}(0 + iy)/dy = 0."""
    mp.mp.dps = dps
    h = mp.mpf(10) ** (-10)

    def dV(y):
        return (V_FILQ_ref(mp.mpc(0, y + h), 1, dps) - V_FILQ_ref(mp.mpc(0, y - h), 1, dps)) / (2 * h)

    def ddV(y):
        return (
            V_FILQ_ref(mp.mpc(0, y + h), 1, dps)
            - 2 * V_FILQ_ref(mp.mpc(0, y), 1, dps)
            + V_FILQ_ref(mp.mpc(0, y - h), 1, dps)
        ) / (h * h)

    y = fr(6, 5)
    for _ in range(15):
        g = dV(y)
        if abs(g) < mp.mpf(10) ** (-24):
            break
        y = y - g / ddV(y)
    return y


def verify_v2(pairs, fibers, j12, j4_non5, prod_v2):
    mp.mp.dps = 40
    y_filq1_ref = locate_y_filq1_indep(dps=40)
    y_filq1_prod = mp.mpf(prod_v2["y_filq1_star"])
    y_filq1_rel_diff = abs(y_filq1_ref - y_filq1_prod) / abs(y_filq1_ref)

    y_tot70_prod = mp.mpf(prod_v2["y_tot70_all288_star"])

    # Independent GBS cross-check at tau = i to certify Weierstrass-Taylor L_2 exactness
    L2_i_gbs = solve_L2_gbs_cross_check_at_i(dps=34)

    vacua_spec = [
        ("V1_omega", mp.mpc(fr(1, 2), mp.sqrt(3) / 2)),
        ("V2_i", mp.mpc(0, 1)),
        ("V3_filq1", mp.mpc(0, y_filq1_prod)),
        ("V4_tot70", mp.mpc(fr(1, 2), y_tot70_prod)),
    ]

    vac_out = {}
    max_L2_rel_diff = mp.mpf(0)
    max_vcw_rel_diff_exact_L2 = mp.mpf(0)
    max_vcw_rel_diff_matched_L2 = mp.mpf(0)
    max_sum_err = mp.mpf(0)
    haar_max_err = mp.mpf(0)
    haar_max_unit_err = mp.mpf(0)
    all_tiers_and_ranks_match = True

    rng = random.Random(314159265)
    eng_store = {}

    for vname, tau in vacua_spec:
        mp.mp.dps = 38
        L2_exact = solve_L2_weierstrass_taylor(tau, dps=36, order=38, use_fd_reduction=True)
        p_vac = prod_v2["vacua"][vname]
        L2_prod = mp.mpf(p_vac["L2"])
        L2_rel_diff = abs(L2_exact - L2_prod) / abs(L2_exact)
        max_L2_rel_diff = max(max_L2_rel_diff, L2_rel_diff)

        eng = RefereeFrameC(tau, L2_exact, dps=38)
        eng_store[vname] = (eng, L2_exact)
        inv64 = 1 / (64 * (mp.pi ** 2))

        # 10-trial Householder QR Haar U(3)^5 scrambling on (4/15, 1/30) at V2_i and V4_tot70
        if vname in ("V2_i", "V4_tot70"):
            pa, pb = Fraction(4, 15), Fraction(1, 30)
            Ys = {sec: eng.Y_matrix(pa, pb, sec) for sec, _, _, _ in RefereeFrameC.SECTORS}
            tr2_0, _, vcw_0 = eng.pair_cw_svd(pa, pb)
            for _ in range(10):
                UQ, eQ = householder_haar_u3(rng)
                UL, eL = householder_haar_u3(rng)
                haar_max_unit_err = max(haar_max_unit_err, eQ, eL)
                UR = {}
                for sec, _, _, _ in RefereeFrameC.SECTORS:
                    U_r, e_r = householder_haar_u3(rng)
                    UR[sec] = U_r
                    haar_max_unit_err = max(haar_max_unit_err, e_r)
                tr2_h = mp.mpf(0)
                vcw_h = mp.mpf(0)
                for sec, _, _, nc in RefereeFrameC.SECTORS:
                    ULs = UQ if sec in ("up", "down") else UL
                    Yh = ULs * Ys[sec] * UR[sec].H
                    for sv in mp.svd_c(Yh, compute_uv=False):
                        lv = sv * sv
                        tr2_h += nc * lv
                        if lv > mp.mpf(10) ** (-55):
                            vcw_h -= inv64 * nc * (lv * lv) * (mp.log(lv) - fr(3, 2))
                haar_max_err = max(
                    haar_max_err,
                    abs(tr2_h - tr2_0) / tr2_0,
                    abs(vcw_h - vcw_0) / abs(vcw_0),
                )

        # Evaluate all 16 fibers at exact L_2
        per_j_exact = {}
        raw_sum_16 = mp.mpf(0)
        vac_max_vcw_diff = mp.mpf(0)
        for j in sorted(j12 + j4_non5):
            data = [eng.pair_cw_svd(a, b) for a, b in fibers[j]]
            tr2_raw = mp.fsum(d[0] for d in data)
            v4_raw = mp.fsum(d[1] for d in data)
            vcw_raw = mp.fsum(d[2] for d in data)
            raw_sum_16 += vcw_raw
            scale = fr(288, len(data))
            tr2_eq = tr2_raw * scale
            vcw_eq = vcw_raw * scale
            vcw_tr_eq = vcw_eq + inv64 * (v4_raw * scale) * mp.log(tr2_eq)
            per_j_exact[j] = (vcw_eq, vcw_tr_eq)

            p_f = p_vac["per_fiber"][str(j)]
            d_eq = abs(vcw_eq - mp.mpf(p_f["V_CW_eq288"])) / abs(vcw_eq)
            d_tr = abs(vcw_tr_eq - mp.mpf(p_f["V_CW_tr_eq288"])) / abs(vcw_tr_eq)
            vac_max_vcw_diff = max(vac_max_vcw_diff, d_eq, d_tr)

        vcw_all288 = mp.fsum(eng.pair_cw_svd(a, b)[2] for a, b in pairs)
        sum_err = abs(raw_sum_16 - vcw_all288) / abs(vcw_all288)
        max_sum_err = max(max_sum_err, sum_err)
        d_all = abs(vcw_all288 - mp.mpf(p_vac["V_CW_all288"])) / abs(vcw_all288)
        vac_max_vcw_diff = max(vac_max_vcw_diff, d_all)
        max_vcw_rel_diff_exact_L2 = max(max_vcw_rel_diff_exact_L2, vac_max_vcw_diff)

        # Diagnostic matched-L_2 isolation only needed if exact L_2 exceeds 1e-12
        if vac_max_vcw_diff >= mp.mpf(10) ** (-12):
            eng_matched = RefereeFrameC(tau, L2_prod, dps=38)
            vac_max_matched_diff = mp.mpf(0)
            for j in sorted(j12 + j4_non5):
                data_m = [eng_matched.pair_cw_svd(a, b) for a, b in fibers[j]]
                tr2_m = mp.fsum(d[0] for d in data_m)
                v4_m = mp.fsum(d[1] for d in data_m)
                vcw_m = mp.fsum(d[2] for d in data_m)
                scale = fr(288, len(data_m))
                vcw_eq_m = vcw_m * scale
                vcw_tr_m = vcw_eq_m + inv64 * (v4_m * scale) * mp.log(tr2_m * scale)
                p_f = p_vac["per_fiber"][str(j)]
                vac_max_matched_diff = max(
                    vac_max_matched_diff,
                    abs(vcw_eq_m - mp.mpf(p_f["V_CW_eq288"])) / abs(vcw_eq_m),
                    abs(vcw_tr_m - mp.mpf(p_f["V_CW_tr_eq288"])) / abs(vcw_tr_m),
                )
            vcw_all_m = mp.fsum(eng_matched.pair_cw_svd(a, b)[2] for a, b in pairs)
            vac_max_matched_diff = max(
                vac_max_matched_diff,
                abs(vcw_all_m - mp.mpf(p_vac["V_CW_all288"])) / abs(vcw_all_m),
            )
        else:
            vac_max_matched_diff = vac_max_vcw_diff
        max_vcw_rel_diff_matched_L2 = max(max_vcw_rel_diff_matched_L2, vac_max_matched_diff)

        # Tier counts, rankings, inversion checks
        ranked = sorted(j12, key=lambda j: per_j_exact[j][0])
        tiers = []
        for j in ranked:
            val = per_j_exact[j][0]
            if tiers and abs(val - tiers[-1][0]) / max(mp.mpf(1), abs(val)) < mp.mpf(10) ** (-12):
                tiers[-1][1].append(j)
            else:
                tiers.append((val, [j]))
        ranked_tr = sorted(j12, key=lambda j: per_j_exact[j][1])
        tiers_tr = []
        for j in ranked_tr:
            val = per_j_exact[j][1]
            if tiers_tr and abs(val - tiers_tr[-1][0]) / max(mp.mpf(1), abs(val)) < mp.mpf(10) ** (-12):
                tiers_tr[-1][1].append(j)
            else:
                tiers_tr.append((val, [j]))

        j8_rank = next(idx + 1 for idx, t in enumerate(tiers) if 8 in t[1])
        matches_meta = (
            len(tiers) == 12
            and len(tiers_tr) == 12
            and tiers[0][1] == p_vac["lowest_tier_js"]
            and tiers[-1][1] == p_vac["highest_tier_js"]
            and j8_rank == p_vac["j8_rank_1based"]
            and tiers_tr[0][1] == p_vac["lowest_tier_tr_js"]
        )
        if not matches_meta:
            all_tiers_and_ranks_match = False

        vac_out[vname] = {
            "L2_ref_exact": sfmt(L2_exact, 18),
            "L2_prod": p_vac["L2"],
            "L2_rel_diff": sfmt(L2_rel_diff, 8),
            "L2_within_1e12": bool(L2_rel_diff < mp.mpf(10) ** (-12)),
            "V_CW_all288_ref": sfmt(vcw_all288, 16),
            "V_CW_all288_prod": p_vac["V_CW_all288"],
            "max_16fiber_rel_diff_exact_L2": sfmt(vac_max_vcw_diff, 8),
            "max_16fiber_rel_diff_matched_L2": sfmt(vac_max_matched_diff, 8),
            "vcw_within_1e12_exact_L2": bool(vac_max_vcw_diff < mp.mpf(10) ** (-12)),
            "vcw_within_1e12_matched_L2": bool(vac_max_matched_diff < mp.mpf(10) ** (-12)),
            "n_distinct_tiers_12": len(tiers),
            "lowest_tier_js": tiers[0][1],
            "highest_tier_js": tiers[-1][1],
            "j8_rank_1based": j8_rank,
            "lowest_tier_tr_js": tiers_tr[0][1],
            "tiers_and_ranks_match_prod": matches_meta,
            "ranking_12_asc": ranked,
        }

    L2_i_wt = mp.mpf(vac_out["V2_i"]["L2_ref_exact"])
    wt_vs_gbs_i_rel = abs(L2_i_wt - L2_i_gbs) / abs(L2_i_gbs)

    inversion_ok = (
        vac_out["V1_omega"]["lowest_tier_js"] == [9]
        and vac_out["V1_omega"]["highest_tier_js"] == [1]
        and vac_out["V2_i"]["lowest_tier_js"] == [9]
        and vac_out["V2_i"]["highest_tier_js"] == [1]
        and vac_out["V4_tot70"]["lowest_tier_js"] == [1]
        and vac_out["V4_tot70"]["highest_tier_js"] == [9]
    )

    # Also verify all-288 V_tot(1/2, y_tot70; 70) value and strict +-0.002 minimum bracket!
    eng_t70, _ = eng_store["V4_tot70"]
    v_tot70_at_y = V_FILQ_ref(mp.mpc(fr(1, 2), y_tot70_prod), 3, dps=38) + 70 * mp.fsum(
        eng_t70.pair_cw_svd(a, b)[2] for a, b in pairs
    )
    v_tot70_prod_min = mp.mpf(prod_v2["V_tot70_all288_min"])
    v_tot70_min_rel_diff = abs(v_tot70_at_y - v_tot70_prod_min) / abs(v_tot70_at_y)
    dy_t70 = fr(1, 500)
    L2_tm = solve_L2_weierstrass_taylor(mp.mpc(fr(1, 2), y_tot70_prod - dy_t70), dps=24, order=24, use_fd_reduction=True)
    L2_tp = solve_L2_weierstrass_taylor(mp.mpc(fr(1, 2), y_tot70_prod + dy_t70), dps=24, order=24, use_fd_reduction=True)
    eng_tm = RefereeFrameC(mp.mpc(fr(1, 2), y_tot70_prod - dy_t70), L2_tm, dps=26)
    eng_tp = RefereeFrameC(mp.mpc(fr(1, 2), y_tot70_prod + dy_t70), L2_tp, dps=26)
    v_tot70_ym = V_FILQ_ref(mp.mpc(fr(1, 2), y_tot70_prod - dy_t70), 3, dps=26) + 70 * mp.fsum(
        eng_tm.pair_cw_svd(a, b)[2] for a, b in pairs
    )
    v_tot70_yp = V_FILQ_ref(mp.mpc(fr(1, 2), y_tot70_prod + dy_t70), 3, dps=26) + 70 * mp.fsum(
        eng_tp.pair_cw_svd(a, b)[2] for a, b in pairs
    )
    y_tot70_strict_bracket = bool(v_tot70_ym > v_tot70_at_y and v_tot70_yp > v_tot70_at_y)

    v2_strict_ok = (
        max_L2_rel_diff < mp.mpf(10) ** (-12)
        and max_vcw_rel_diff_exact_L2 < mp.mpf(10) ** (-12)
        and y_filq1_rel_diff < mp.mpf(10) ** (-12)
        and v_tot70_min_rel_diff < mp.mpf(10) ** (-8)
        and y_tot70_strict_bracket
        and all_tiers_and_ranks_match
        and inversion_ok
        and max_sum_err < mp.mpf(10) ** (-28)
        and haar_max_err < mp.mpf(10) ** (-30)
        and haar_max_unit_err < mp.mpf(10) ** (-34)
        and wt_vs_gbs_i_rel < mp.mpf(10) ** (-16)
    )
    return {
        "ok_strict_1e12_gate": v2_strict_ok,
        "ok_structural_and_matched_L2": bool(
            max_vcw_rel_diff_matched_L2 < mp.mpf(10) ** (-12)
            and all_tiers_and_ranks_match
            and inversion_ok
            and max_sum_err < mp.mpf(10) ** (-28)
            and haar_max_err < mp.mpf(10) ** (-30)
            and wt_vs_gbs_i_rel < mp.mpf(10) ** (-16)
        ),
        "y_filq1_ref": sfmt(y_filq1_ref, 16),
        "y_filq1_prod": prod_v2["y_filq1_star"],
        "y_filq1_rel_diff": sfmt(y_filq1_rel_diff, 8),
        "y_tot70_prod": prod_v2["y_tot70_all288_star"],
        "V_tot70_all288_ref": sfmt(v_tot70_at_y, 16),
        "V_tot70_all288_prod": prod_v2["V_tot70_all288_min"],
        "V_tot70_min_rel_diff": sfmt(v_tot70_min_rel_diff, 8),
        "y_tot70_strict_bracket_pm002": y_tot70_strict_bracket,
        "L2_i_weierstrass_taylor": sfmt(L2_i_wt, 18),
        "L2_i_gbs_cross_check": sfmt(L2_i_gbs, 18),
        "L2_i_wt_vs_gbs_rel_diff": sfmt(wt_vs_gbs_i_rel, 8),
        "max_L2_rel_diff_vs_prod": sfmt(max_L2_rel_diff, 8),
        "max_vcw_rel_diff_exact_L2": sfmt(max_vcw_rel_diff_exact_L2, 8),
        "max_vcw_rel_diff_matched_L2": sfmt(max_vcw_rel_diff_matched_L2, 8),
        "partition_sum_rel_err": sfmt(max_sum_err, 8),
        "haar_10trial_householder_max_err": sfmt(haar_max_err, 8),
        "haar_max_unitarity_err": sfmt(haar_max_unit_err, 8),
        "all_tiers_and_ranks_match": all_tiers_and_ranks_match,
        "orbifold_to_cusp_inversion_confirmed": inversion_ok,
        "vacua": vac_out,
    }, eng_store


# ============================================================================
# 8. Independent V3 Verification (Phase Bifurcation, Brackets, Curvatures)
# ============================================================================
def verify_v3(fibers, j12, prod_v3):
    eng_cache = {}

    def get_eval(x_val: mp.mpf, y_val: mp.mpf, high_x_prec: bool = False):
        dps_e = 36 if high_x_prec else 26
        mp.mp.dps = dps_e
        key = (mp.nstr(x_val, 14), mp.nstr(y_val, 14), high_x_prec)
        if key not in eng_cache:
            tau = mp.mpc(x_val, y_val)
            # high_x_prec=True uses order=36 for y>=4 (>22 digits L_2 at y=4.87 for noise-free V_xx)
            # and order=28 for y<4 (>18 digits L_2 at y=3.3); standard points use order=22 (>12 digits L_2).
            ord_use = (36 if y_val >= 4 else 28) if high_x_prec else 22
            dps_l = (34 if y_val >= 4 else 26) if high_x_prec else 22
            L2 = solve_L2_weierstrass_taylor(tau, dps=dps_l, order=ord_use, use_fd_reduction=True)
            eng_cache[key] = (RefereeFrameC(tau, L2, dps=dps_e), V_FILQ_ref(tau, 3, dps=dps_e), L2)
        return eng_cache[key]

    def eval_chord_vtot(j: int, x_val: mp.mpf, y_val: mp.mpf, high_x_prec: bool = False):
        eng, vf, _ = get_eval(x_val, y_val, high_x_prec=high_x_prec)
        vcw = mp.fsum(eng.pair_cw_svd(a, b)[2] for a, b in fibers[j]) * fr(288, len(fibers[j]))
        return vf + 70 * vcw

    # 0. Verify v9 summary classification metadata (3 cusp + 7 orbifold interior + 2 boundary-pinned tau=i)
    meta_v3_ok = (
        prod_v3.get("n_strict_interior_2D_mins") == 10
        and prod_v3.get("n_boundary_pinned_tau_i") == 2
        and prod_v3.get("cusp_pulled_js") == [1, 2, 14]
        and prod_v3.get("orbifold_interior_js") == [9, 11, 12, 6, 13, 8, 7]
        and prod_v3.get("orbifold_boundary_pinned_js") == [4, 3]
        and prod_v3.get("global_winner_js") == [1]
        and prod_v3.get("j8_global_rank_1based") == 9
        and prod_v3.get("j8_min_type") == "orbifold_interior_2D_min"
    )

    # 1. Audit ALL 3 cusp-pulled chords (j = 1, 2, 14) at v9's reported (1/2, y*)
    cusp_audit = {}
    dy_cusp = fr(1, 500)
    dx_cusp_v9 = fr(1, 10)
    dx_inf = fr(1, 50)
    for j in (1, 2, 14):
        pc = prod_v3["per_chord"][str(j)]
        ys_prod = mp.mpf(pc["y_star_best"])
        v_prod = mp.mpf(pc["V_min_best"])
        v_at_ys = eval_chord_vtot(j, fr(1, 2), ys_prod, high_x_prec=True)
        v_xp10 = eval_chord_vtot(j, fr(1, 2) + dx_cusp_v9, ys_prod, high_x_prec=True)
        v_xp50 = eval_chord_vtot(j, fr(1, 2) + dx_inf, ys_prod, high_x_prec=True)
        v_x0 = eval_chord_vtot(j, mp.mpf(0), ys_prod, high_x_prec=True)
        v_ym = eval_chord_vtot(j, fr(1, 2), ys_prod - dy_cusp)
        v_yp = eval_chord_vtot(j, fr(1, 2), ys_prod + dy_cusp)

        v_xx_exact_h01 = 2 * (v_xp10 - v_at_ys) / (dx_cusp_v9 * dx_cusp_v9)
        v_xx_exact_h002 = 2 * (v_xp50 - v_at_ys) / (dx_inf * dx_inf)
        v_yy_exact = (v_yp - 2 * v_at_ys + v_ym) / (dy_cusp * dy_cusp)
        v_xx_prod = mp.mpf(pc["V_xx_best"])
        v_xx_rel_diff_h01 = abs(v_xx_prod - v_xx_exact_h01) / abs(v_xx_exact_h01)
        v_yy_rel_diff = abs(mp.mpf(pc["V_yy_best"]) - v_yy_exact) / abs(v_yy_exact)

        v_x_gap_exact = v_x0 - v_at_ys
        v_x_gap_prod = mp.mpf(pc["V_other_minus_V_best"])
        v_x_gap_rel_diff = abs(v_x_gap_prod - v_x_gap_exact) / abs(v_x_gap_exact)

        rel_diff_v = abs(v_at_ys - v_prod) / abs(v_at_ys)
        br_y = bool(v_ym > v_at_ys and v_yp > v_at_ys)
        br_x = bool(v_xp10 > v_at_ys and v_xp50 > v_at_ys)

        cusp_audit[str(j)] = {
            "y_star_prod": pc["y_star_best"],
            "min_type_prod": pc.get("min_type", ""),
            "V_ref_at_y_prod": sfmt(v_at_ys, 15),
            "V_prod": pc["V_min_best"],
            "rel_diff_V": sfmt(rel_diff_v, 6),
            "within_5e4_V": bool(rel_diff_v < fr(5, 10000)),
            "xhalf_strictly_beats_x0": bool(v_at_ys < v_x0),
            "V_x0_minus_V_xhalf_exact": sfmt(v_x_gap_exact, 8),
            "V_x0_minus_V_xhalf_prod": pc["V_other_minus_V_best"],
            "V_x_gap_rel_diff": sfmt(v_x_gap_rel_diff, 6),
            "strict_bracket_y_pm002": br_y,
            "V_y_minus_dy": sfmt(v_ym, 14),
            "V_y_plus_dy": sfmt(v_yp, 14),
            "strict_bracket_x": br_x,
            "V_xx_exact_h01": sfmt(v_xx_exact_h01, 8),
            "V_xx_exact_h002": sfmt(v_xx_exact_h002, 8),
            "V_xx_prod": pc["V_xx_best"],
            "V_xx_rel_diff_h01": sfmt(v_xx_rel_diff_h01, 6),
            "V_xx_within_15pct_h01": bool(v_xx_exact_h01 > 0 and v_xx_rel_diff_h01 < fr(15, 100)),
            "V_yy_exact": sfmt(v_yy_exact, 8),
            "V_yy_prod": pc["V_yy_best"],
            "V_yy_rel_diff": sfmt(v_yy_rel_diff, 6),
        }

    # 2a. Audit representative orbifold-locked INTERIOR chords (j = 9, 12, 8) at v9's (0, y*)
    orb_int_audit = {}
    dy_orb = fr(1, 500)
    for j in (9, 12, 8):
        pc = prod_v3["per_chord"][str(j)]
        ys_prod = mp.mpf(pc["y_star_best"])
        v_prod = mp.mpf(pc["V_min_best"])
        v_at_1 = eval_chord_vtot(j, mp.mpf(0), mp.mpf(1))
        v_at_ys = eval_chord_vtot(j, mp.mpf(0), ys_prod)
        v_ym = eval_chord_vtot(j, mp.mpf(0), ys_prod - dy_orb)
        v_yp = eval_chord_vtot(j, mp.mpf(0), ys_prod + dy_orb)
        v_xp = eval_chord_vtot(j, dx_inf, ys_prod)
        v_xh = eval_chord_vtot(j, fr(1, 2), ys_prod)

        v_xx_exact = 2 * (v_xp - v_at_ys) / (dx_inf * dx_inf)
        v_yy_exact = (v_yp - 2 * v_at_ys + v_ym) / (dy_orb * dy_orb)
        rel_diff = abs(v_at_ys - v_prod) / abs(v_at_ys)
        v_xx_rel = abs(mp.mpf(pc["V_xx_best"]) - v_xx_exact) / abs(v_xx_exact)
        v_yy_rel = abs(mp.mpf(pc["V_yy_best"]) - v_yy_exact) / abs(v_yy_exact)

        orb_int_audit[str(j)] = {
            "y_star_prod": pc["y_star_best"],
            "min_type_prod": pc.get("min_type", ""),
            "V_ref_at_y_prod": sfmt(v_at_ys, 14),
            "V_prod": pc["V_min_best"],
            "rel_diff_V": sfmt(rel_diff, 6),
            "within_5e4_V": bool(rel_diff < fr(5, 10000)),
            "V_at_boundary_y1": sfmt(v_at_1, 12),
            "interior_beats_boundary_y1": bool(v_at_ys < v_at_1),
            "x0_strictly_beats_xhalf": bool(v_at_ys < v_xh),
            "strict_bracket_y_pm002": bool(v_ym > v_at_ys and v_yp > v_at_ys),
            "strict_bracket_x_h002": bool(v_xp > v_at_ys),
            "V_xx_exact": sfmt(v_xx_exact, 8),
            "V_xx_prod": pc["V_xx_best"],
            "V_xx_rel_diff": sfmt(v_xx_rel, 6),
            "V_yy_exact": sfmt(v_yy_exact, 8),
            "V_yy_prod": pc["V_yy_best"],
            "V_yy_rel_diff": sfmt(v_yy_rel, 6),
            "ok": bool(
                pc.get("min_type") == "orbifold_interior_2D_min"
                and pc.get("is_strict_interior_2D_min") is True
                and pc.get("is_boundary_pinned_in_F") is False
                and rel_diff < fr(5, 10000)
                and v_at_ys < v_at_1
                and v_at_ys < v_xh
                and v_ym > v_at_ys and v_yp > v_at_ys
                and v_xp > v_at_ys
                and v_xx_exact > 0 and v_yy_exact > 0
                and v_xx_rel < fr(5, 100) and v_yy_rel < fr(5, 100)
            ),
        }

    # 2b. Audit BOTH boundary-pinned orbifold chords (j = 4, 3) at tau = i (0, 1.0)
    orb_bnd_audit = {}
    for j in (4, 3):
        pc = prod_v3["per_chord"][str(j)]
        ys_prod = mp.mpf(pc["y_star_best"])
        v_prod = mp.mpf(pc["V_min_best"])
        v_1000 = eval_chord_vtot(j, mp.mpf(0), mp.mpf(1))
        v_1005 = eval_chord_vtot(j, mp.mpf(0), fr(1005, 1000))
        v_1020 = eval_chord_vtot(j, mp.mpf(0), fr(1020, 1000))
        v_xp = eval_chord_vtot(j, dx_inf, mp.mpf(1))
        v_xh = eval_chord_vtot(j, fr(1, 2), mp.mpf(1))

        v_xx_exact = 2 * (v_xp - v_1000) / (dx_inf * dx_inf)
        # Forward derivative at y = 1^+ (note 3-point one-sided O(h^2) formula using y=1.0, 1.005, 1.010 or 2-pt at 1.005)
        v_1010 = eval_chord_vtot(j, mp.mpf(0), fr(1010, 1000))
        dv_dy_fwd_o2 = (-3 * v_1000 + 4 * v_1005 - v_1010) / (2 * fr(5, 1000))
        dv_dy_secant_005 = (v_1005 - v_1000) / fr(5, 1000)
        rel_diff = abs(v_1000 - v_prod) / abs(v_1000)
        v_xx_rel = abs(mp.mpf(pc["V_xx_best"]) - v_xx_exact) / abs(v_xx_exact)
        strictly_rising = bool(v_1000 < v_1005 < v_1020)

        orb_bnd_audit[str(j)] = {
            "y_star_prod": pc["y_star_best"],
            "min_type_prod": pc.get("min_type", ""),
            "V_ref_at_y1": sfmt(v_1000, 14),
            "V_prod": pc["V_min_best"],
            "rel_diff_V": sfmt(rel_diff, 6),
            "V_y1005": sfmt(v_1005, 12),
            "V_y1020": sfmt(v_1020, 12),
            "strictly_rising_into_F": strictly_rising,
            "dV_dy_ref_O2": sfmt(dv_dy_fwd_o2, 8),
            "dV_dy_ref_secant_005": sfmt(dv_dy_secant_005, 8),
            "dV_dy_prod": pc.get("dV_dy_at_boundary", "N/A"),
            "x0_strictly_beats_xhalf": bool(v_1000 < v_xh),
            "strict_bracket_x_h002": bool(v_xp > v_1000),
            "V_xx_exact": sfmt(v_xx_exact, 8),
            "V_xx_prod": pc["V_xx_best"],
            "V_xx_rel_diff": sfmt(v_xx_rel, 6),
            "ok": bool(
                ys_prod == 1
                and pc.get("min_type") == "orbifold_boundary_pinned_tau_i"
                and pc.get("is_boundary_pinned_in_F") is True
                and pc.get("is_strict_interior_2D_min") is False
                and rel_diff < fr(1, 1000000000)
                and strictly_rising
                and dv_dy_fwd_o2 > 0
                and mp.mpf(pc["dV_dy_at_boundary"]) > 0
                and v_1000 < v_xh
                and v_xp > v_1000
                and v_xx_exact > 0
                and v_xx_rel < fr(5, 100)
            ),
        }

    # 3. Adversarial large-y scan for j = 8 at y in {2.0, 3.0, 3.5, 4.0, 4.8} (x=1/2 + x=0)
    print("REFEREE_STAGE4_PROGRESS: cusp & orbifold audits done, running j=8 large-y & bonus scans", flush=True)
    j8_scan_ys = [fr(20, 10), fr(30, 10), fr(35, 10), fr(40, 10), fr(48, 10)]
    j8_large_y_x0 = []
    j8_large_y_xh = []
    for yv in j8_scan_ys:
        vx0 = eval_chord_vtot(8, mp.mpf(0), yv)
        vxh = eval_chord_vtot(8, fr(1, 2), yv)
        j8_large_y_x0.append((yv, vx0))
        j8_large_y_xh.append((yv, vxh))
    j8_all_pos = all(v > 0 for _, v in j8_large_y_x0) and all(v > 0 for _, v in j8_large_y_xh)
    j8_mono_rising_x0 = all(j8_large_y_x0[k + 1][1] > j8_large_y_x0[k][1] for k in range(len(j8_scan_ys) - 1))
    j8_mono_rising_xh = all(j8_large_y_xh[k + 1][1] > j8_large_y_xh[k][1] for k in range(len(j8_scan_ys) - 1))

    # 4. Bonus: exact ordering of all 12 chords at (1/2, 3.38) and 3-vs-9 phase split at y in {1.05, 3.35, 4.85}
    v_at_338 = {j: eval_chord_vtot(j, fr(1, 2), fr(338, 100)) for j in j12}
    order_at_338 = sorted(j12, key=lambda j: v_at_338[j])

    phase_probe = {}
    cusp_detected = []
    orb_detected = []
    for j in j12:
        v105 = eval_chord_vtot(j, mp.mpf(0), fr(105, 100))
        v335 = eval_chord_vtot(j, fr(1, 2), fr(335, 100))
        v485 = eval_chord_vtot(j, fr(1, 2), fr(485, 100))
        is_cusp = (min(v335, v485) < v105 and min(v335, v485) < 0)
        if is_cusp:
            cusp_detected.append(j)
        else:
            orb_detected.append(j)
        phase_probe[str(j)] = {
            "V_x0_y105": sfmt(v105, 10),
            "V_xh_y335": sfmt(v335, 10),
            "V_xh_y485": sfmt(v485, 10),
            "phase_from_3pt_split": "cusp_pulled" if is_cusp else "orbifold_locked",
        }
    phase_split_exact = (sorted(cusp_detected) == [1, 2, 14] and sorted(orb_detected) == [3, 4, 6, 7, 8, 9, 11, 12, 13])

    cusp_all_ok = all(
        cusp_audit[str(j)]["within_5e4_V"]
        and cusp_audit[str(j)]["xhalf_strictly_beats_x0"]
        and cusp_audit[str(j)]["strict_bracket_y_pm002"]
        and cusp_audit[str(j)]["strict_bracket_x"]
        and cusp_audit[str(j)]["V_xx_within_15pct_h01"]
        and mp.mpf(cusp_audit[str(j)]["V_x_gap_rel_diff"]) < fr(1, 10)
        and cusp_audit[str(j)]["min_type_prod"] == "cusp_pulled_interior_2D_min"
        for j in (1, 2, 14)
    )
    orb_int_all_ok = all(orb_int_audit[str(j)]["ok"] for j in (9, 12, 8))
    orb_bnd_all_ok = all(orb_bnd_audit[str(j)]["ok"] for j in (4, 3))

    return {
        "ok_strict_v3_gate": bool(
            meta_v3_ok
            and cusp_all_ok
            and orb_int_all_ok
            and orb_bnd_all_ok
            and j8_all_pos
            and j8_mono_rising_x0
            and j8_mono_rising_xh
            and phase_split_exact
        ),
        "meta_3_7_2_ok": meta_v3_ok,
        "cusp_all_ok": cusp_all_ok,
        "orb_interior_all_ok": orb_int_all_ok,
        "orb_boundary_pinned_all_ok": orb_bnd_all_ok,
        "ok_phase_bifurcation_and_j8_no_cusp_well": bool(
            j8_all_pos and j8_mono_rising_x0 and j8_mono_rising_xh and phase_split_exact
        ),
        "cusp_pulled_audit_j1_2_14": cusp_audit,
        "orbifold_interior_audit_j9_12_8": orb_int_audit,
        "orbifold_boundary_pinned_audit_j4_3": orb_bnd_audit,
        "j8_adversarial_large_y_scan": {
            "all_strictly_positive": j8_all_pos,
            "monotonically_rising_x0": j8_mono_rising_x0,
            "monotonically_rising_xhalf": j8_mono_rising_xh,
            "x0_profile": [{"y": sfmt(y, 4), "V_tot70": sfmt(v, 12)} for y, v in j8_large_y_x0],
            "xhalf_profile": [{"y": sfmt(y, 4), "V_tot70": sfmt(v, 12)} for y, v in j8_large_y_xh],
        },
        "order_12_at_xhalf_y338": order_at_338,
        "V_at_xhalf_y338_by_j": {str(j): sfmt(v_at_338[j], 12) for j in order_at_338},
        "phase_split_3pt_y105_335_485_exact": phase_split_exact,
        "cusp_pulled_detected": sorted(cusp_detected),
        "orbifold_locked_detected": sorted(orb_detected),
        "phase_split_3pt_table": phase_probe,
    }


# ============================================================================
# 9. Five Independent Referee Planted Fault Controls (RPF1..RPF5)
# ============================================================================
def run_referee_planted_faults(pairs, fibers, j12, eng_store, v1_res, v2_res):
    mp.mp.dps = 38

    # RPF1: Dropping chord j=8 breaks exact 288-pair weighted sum at V2_i
    eng_i, _ = eng_store["V2_i"]
    v288_full = mp.fsum(eng_i.pair_cw_svd(a, b)[2] for a, b in pairs)
    v288_weighted = mp.fsum(
        fr(len(fibers[j]), 288) * (mp.fsum(eng_i.pair_cw_svd(a, b)[2] for a, b in fibers[j]) * fr(288, len(fibers[j])))
        for j in fibers
    )
    v288_drop_j8 = mp.fsum(
        fr(len(fibers[j]), 288) * (mp.fsum(eng_i.pair_cw_svd(a, b)[2] for a, b in fibers[j]) * fr(288, len(fibers[j])))
        for j in fibers
        if j != 8
    )
    rpf1_full_err = abs(v288_weighted - v288_full) / abs(v288_full)
    rpf1_drop_err = abs(v288_drop_j8 - v288_full) / abs(v288_full)
    rpf1 = (rpf1_full_err < mp.mpf(10) ** (-30) and rpf1_drop_err > fr(1, 100))

    # RPF2: Single-chord T-invariance vs single-chord S-breaking vs all-288 S-invariance
    rpf2 = (
        mp.mpf(v1_res["single_chord_T_rel_err"]) < mp.mpf(10) ** (-25)
        and mp.mpf(v1_res["single_chord_S_max_rel_diff"]) > fr(1, 2)
        and mp.mpf(v1_res["all288_S_rel_err"]) < mp.mpf(10) ** (-25)
    )

    # RPF3: Dropping non-holomorphic -3/(pi y) in E2_hat breaks V_{FILQ, 3} S-invariance
    tau_t = mp.mpc(fr(23, 100), fr(137, 100))
    vf_ok_diff = abs(V_FILQ_ref(tau_t, 3, 38, False) - V_FILQ_ref(-1 / tau_t, 3, 38, False))
    vf_bad_diff = abs(V_FILQ_ref(tau_t, 3, 38, True) - V_FILQ_ref(-1 / tau_t, 3, 38, True))
    rpf3 = (vf_ok_diff < mp.mpf(10) ** (-30) and vf_bad_diff > mp.mpf(10))

    # RPF4: Non-unitary 2*Y scaling at V4_tot70 shifts Tr2 by 4x and V_CW by > 10x (via mp.svd_c)
    eng_t70, _ = eng_store["V4_tot70"]
    pa, pb = Fraction(4, 15), Fraction(1, 30)
    tr2_0, _, vcw_0 = eng_t70.pair_cw_svd(pa, pb)
    inv64 = 1 / (64 * (mp.pi ** 2))
    tr2_2x, vcw_2x = mp.mpf(0), mp.mpf(0)
    for sec, _, _, nc in RefereeFrameC.SECTORS:
        Y2 = 2 * eng_t70.Y_matrix(pa, pb, sec)
        for sv in mp.svd_c(Y2, compute_uv=False):
            lv = sv * sv
            tr2_2x += nc * lv
            if lv > mp.mpf(10) ** (-55):
                vcw_2x -= inv64 * nc * (lv * lv) * (mp.log(lv) - fr(3, 2))
    rpf4_tr_ratio = tr2_2x / tr2_0
    rpf4_vcw_ratio = abs(vcw_2x / vcw_0)
    rpf4 = (
        mp.mpf(v2_res["haar_10trial_householder_max_err"]) < mp.mpf(10) ** (-30)
        and abs(rpf4_tr_ratio - 4) < mp.mpf(10) ** (-28)
        and rpf4_vcw_ratio > mp.mpf(10)
    )

    # RPF5: b-coordinate fibers violate T-invariance on all 240/240 5-part pairs
    by_b = {}
    for j in j12:
        for p in fibers[j]:
            by_b.setdefault(p[1], set()).add(p)
    b_t_breaks = sum(1 for grp in by_b.values() for (a, b) in grp if t_action_pair(a, b) not in grp)
    rpf5 = (b_t_breaks == 240)

    return {
        "RPF1_drop_chord_breaks_288_sum": {
            "passed": rpf1,
            "full_rel_err": sfmt(rpf1_full_err, 6),
            "drop_j8_rel_err": sfmt(rpf1_drop_err, 6),
        },
        "RPF2_single_chord_T_inv_vs_S_broken": {
            "passed": rpf2,
            "T_err": v1_res["single_chord_T_rel_err"],
            "S_chord_diff": v1_res["single_chord_S_max_rel_diff"],
            "S_all288_err": v1_res["all288_S_rel_err"],
        },
        "RPF3_holomorphic_E2_breaks_VFILQ_S": {
            "passed": rpf3,
            "full_S_diff": sfmt(vf_ok_diff, 6),
            "holomorphic_S_diff": sfmt(vf_bad_diff, 6),
        },
        "RPF4_nonunitary_2Y_scaling_at_V4_tot70": {
            "passed": rpf4,
            "tr2_ratio_2Y": sfmt(rpf4_tr_ratio, 10),
            "vcw_abs_ratio_2Y": sfmt(rpf4_vcw_ratio, 10),
            "haar_10trial_err": v2_res["haar_10trial_householder_max_err"],
        },
        "RPF5_b_fiber_breaks_T": {
            "passed": rpf5,
            "b_fiber_T_violations_of_240": b_t_breaks,
        },
        "rpf_caught": sum(1 for flag in (rpf1, rpf2, rpf3, rpf4, rpf5) if flag),
    }


def main():
    hygiene, prod_data = audit_manifest_and_hygiene()
    print(f"REFEREE_STAGE1_HYGIENE: ok={hygiene['ok']}", flush=True)
    prim_pts, pairs, fibers, j12, j4_non5 = build_independent_order30_structure()
    v1_res = verify_v1(prim_pts, pairs, fibers, j12, j4_non5, prod_data["V1_12chord_galois_and_T_invariance"])
    print(f"REFEREE_STAGE2_V1: ok={v1_res['ok']} grid_mism={v1_res['grid60_mismatches']} T_err={v1_res['single_chord_T_rel_err']} S_diff={v1_res['single_chord_S_max_rel_diff']}", flush=True)
    v2_res, eng_store = verify_v2(pairs, fibers, j12, j4_non5, prod_data["V2_canonical_vacua_12chord_spectrum"])
    print(f"REFEREE_STAGE3_V2: strict={v2_res['ok_strict_1e12_gate']} struct={v2_res['ok_structural_and_matched_L2']} max_L2_rel={v2_res['max_L2_rel_diff_vs_prod']} matched_rel={v2_res['max_vcw_rel_diff_matched_L2']}", flush=True)
    v3_res = verify_v3(fibers, j12, prod_data["V3_per_chord_coupled_Vtot70_minimization"])
    print(f"REFEREE_STAGE4_V3: strict={v3_res['ok_strict_v3_gate']} phase={v3_res['ok_phase_bifurcation_and_j8_no_cusp_well']}", flush=True)
    rpf_res = run_referee_planted_faults(pairs, fibers, j12, eng_store, v1_res, v2_res)
    print(f"REFEREE_STAGE5_RPF: caught={rpf_res['rpf_caught']}/5", flush=True)

    # Enumerate genuine discrepancies deterministically from computed results
    discrepancies = []
    if not hygiene["ok"]:
        discrepancies.append("D0_MANIFEST_OR_HYGIENE_OR_CONTROL_FAIL")
    if not v1_res["ok"]:
        discrepancies.append("DV1_12CHORD_GALOIS_C4_GRID60_OR_TS_FAIL")
    if not v2_res["ok_strict_1e12_gate"]:
        discrepancies.append("D1_V2_L2_VCW_OR_VACUA_FAIL_STRICT_1E12_GATE")
    if not v3_res["meta_3_7_2_ok"]:
        discrepancies.append("D2A_V3_3_7_2_METADATA_MISMATCH")
    if not v3_res["orb_boundary_pinned_all_ok"]:
        discrepancies.append("D2B_V3_BOUNDARY_PINNED_J4_J3_AUDIT_FAIL")
    if not v3_res["orb_interior_all_ok"]:
        discrepancies.append("D2C_V3_ORBIFOLD_INTERIOR_J9_12_8_AUDIT_FAIL")
    if not v3_res["cusp_all_ok"]:
        discrepancies.append("D3_D4_V3_CUSP_PULLED_J1_2_14_BRACKET_OR_VXX_FAIL")
    if not v3_res["ok_phase_bifurcation_and_j8_no_cusp_well"]:
        discrepancies.append("D3B_V3_PHASE_SPLIT_OR_J8_LARGE_Y_FAIL")
    if rpf_res["rpf_caught"] != 5:
        discrepancies.append("DRPF_PLANTED_FAULT_CONTROL_FAILURE")

    verdict = "PASS" if len(discrepancies) == 0 else "FAIL"

    out = {
        "card": "A2-TWELVE-CHORDS-VEFF-TORSOR",
        "role": "cold_room_zero_trust_referee_guardrail_6",
        "blind": "0 of 19",
        "verdict": verdict,
        "discrepancies_count": len(discrepancies),
        "discrepancies": discrepancies,
        "ast_floats_referee": hygiene["ast_floats_referee"],
        "json_floats_referee": 0,
        "item1_manifest_hygiene_control": hygiene,
        "item2_independent_V1": v1_res,
        "item3_independent_V2": v2_res,
        "item4_independent_V3": v3_res,
        "item5_referee_planted_faults": rpf_res,
    }
    jf = count_json_floats(out)
    out["json_floats_referee"] = jf
    if jf != 0:
        out["verdict"] = "FAIL"

    REF_OUT_JSON.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(
        f"REFEREE: VERDICT={out['verdict']} discrepancies={out['discrepancies_count']} "
        f"V1={v1_res['ok']} V2_strict={v2_res['ok_strict_1e12_gate']} "
        f"V2_struct={v2_res['ok_structural_and_matched_L2']} "
        f"V3_strict={v3_res['ok_strict_v3_gate']} "
        f"V3_phase={v3_res['ok_phase_bifurcation_and_j8_no_cusp_well']} "
        f"RPF={rpf_res['rpf_caught']}/5 floats={hygiene['ast_floats_referee']}/{jf}"
    )
    for d in discrepancies:
        print(f"REFEREE_DISCREPANCY: {d}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
