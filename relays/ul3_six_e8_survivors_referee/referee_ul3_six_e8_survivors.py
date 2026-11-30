#!/usr/bin/env python3
"""Disjoint Pure-Stdlib Cold-Room Referee for Card UL-3 (Zero Shared Code, Zero SnapPy/SymPy/Mpmath, 0 of 19).

Independently verifies every decisive claim of Card UL-3 from the seven explicit two-generator
presentations using 100% Python standard library only (zero shared imports, zero external packages):
  1. Computes exact Alexander polynomials in Z[t] via synthetic integer Laurent long division and checks
     monic palindromicity, degrees [2, 40, 24, 18, 30, 12], |Delta(-1)| = [5, 5, 5, 15, 15, 5] (all 5 | .),
     golden factor (t^2 - 3t + 1) uniqueness via polynomial remainder, and m003 H_1 torsion 5.
  2. Counts Aut(2T)-classes of surjections pi_1 ->> 2T via explicit 24x24 Cayley multiplication table of
     Q_8 |x Z_3 (disjoint from 2x2 matrix multiplication over F_3).
  3. Recomputes minimal PSL_2(F_p) Bezout peripheral chirality obstruction primes [None, 17, 17, 13, 13, 11]
     using projective PGL_2-invariant trace-square/product keys (tr(u)^2, tr(v)^2, tr(u)tr(v)tr(uv)) mod p.
  4. Verifies m004's non-abelian Eisenstein parabolic holonomy in Z[w]/(w^2 - w + 1) directly, certifying
     R_m004 = I_2 and rectangular cusp modulus tau_cusp^2 = -12 with zero floats.
"""

from __future__ import annotations

import ast
import pathlib
import sys


PRESENTATIONS = (
    ("m004", "aaabABBAb", "ab", "aBAbABab"),
    ("m266", "aaaaabbbaabbbaaaaab", "BAAAAABBB", "aaaBB"),
    ("s136", "aaabbbbbAbbAbbbbb", "AABBBBB", "abbbaBBBBB"),
    ("s447", "aabbbbaabbbbABBBAbbbb", "Ba", "bbbaaabbbb"),
    ("s560", "aaabbaaaabbaaaabbaaaBAB", "AAAB", "AAAbabab"),
    ("s850", "aBabbaabAbaabbaBabb", "bbaab", "AbabAB"),
)
CONTROL_M003 = ("m003", "abAAbabbb", "ABABB", "ABAbab")


def igcd(x: int, y: int) -> int:
    x, y = abs(x), abs(y)
    while y:
        x, y = y, x % y
    return x


def egcd(a: int, b: int) -> tuple[int, int, int]:
    if b == 0:
        return (1, 0, a) if a >= 0 else (-1, 0, -a)
    x1, y1, g = egcd(b, a % b)
    return y1, x1 - (a // b) * y1, g


def poly_rem_zz(a: list[int], b: list[int]) -> list[int]:
    """Exact division remainder of monic divisor b in Z[t] (descending coefficients)."""
    assert b[0] == 1
    r = a[:]
    while len(r) >= len(b):
        lead = r[0]
        if lead != 0:
            for j in range(len(b)):
                r[j] -= lead * b[j]
        r.pop(0)
    while r and r[0] == 0:
        r.pop(0)
    return r


def laurent_alex_from_relator(rel: str) -> list[int]:
    ca = sum(1 if c == "a" else (-1 if c == "A" else 0) for c in rel)
    cb = sum(1 if c == "b" else (-1 if c == "B" else 0) for c in rel)
    assert igcd(ca, cb) == 1
    wa, wb = -cb, ca
    if wa < 0 or (wa == 0 and wb < 0):
        wa, wb = -wa, -wb
    step = {"a": wa, "A": -wa, "b": wb, "B": -wb}
    da: dict[int, int] = {}
    db: dict[int, int] = {}
    e = 0
    for ch in rel:
        if ch == "a":
            da[e] = da.get(e, 0) + 1
        elif ch == "A":
            da[e - wa] = da.get(e - wa, 0) - 1
        elif ch == "b":
            db[e] = db.get(e, 0) + 1
        elif ch == "B":
            db[e - wb] = db.get(e - wb, 0) - 1
        e += step[ch]
    assert e == 0
    target = da if wb != 0 else db
    k_span = abs(wb) if wb != 0 else abs(wa)
    nz = {k: v for k, v in target.items() if v != 0}
    lo, hi = min(nz), max(nz)
    num = [nz.get(lo + i, 0) for i in range(hi - lo + 1)]
    den = [1] * k_span
    rem = num[:]
    quo = [0] * (len(rem) - len(den) + 1)
    for idx in range(len(quo) - 1, -1, -1):
        c_lead = rem[idx + len(den) - 1]
        quo[idx] = c_lead
        for j in range(len(den)):
            rem[idx + j] -= c_lead * den[j]
    assert all(r == 0 for r in rem)
    while quo and quo[-1] == 0:
        quo.pop()
    idx0 = next(i for i, v in enumerate(quo) if v != 0)
    quo = quo[idx0:]
    if quo[0] < 0:
        quo = [-v for v in quo]
    assert quo == quo[::-1]
    return quo


def build_2t_cayley() -> tuple[tuple[tuple[int, ...], ...], tuple[int, ...]]:
    """Construct 2T = Q_8 |x Z_3 (order 24) abstractly via quaternion units (+-1, +-i, +-j, +-k) x {0, 1, 2}."""
    # Represent Q_8 elements as (sign in {1,-1}, unit in {0:'1', 1:'i', 2:'j', 3:'k'}):
    q_elems = [(s, u) for u in range(4) for s in (1, -1)]
    q_mul_tbl = {
        (0, 0): (1, 0), (0, 1): (1, 1), (0, 2): (1, 2), (0, 3): (1, 3),
        (1, 0): (1, 1), (1, 1): (-1, 0), (1, 2): (1, 3), (1, 3): (-1, 2),
        (2, 0): (1, 2), (2, 1): (-1, 3), (2, 2): (-1, 0), (2, 3): (1, 1),
        (3, 0): (1, 3), (3, 1): (1, 2), (3, 2): (-1, 1), (3, 3): (-1, 0),
    }

    def q_mul(x: tuple[int, int], y: tuple[int, int]) -> tuple[int, int]:
        s, u = q_mul_tbl[(x[1], y[1])]
        return (x[0] * y[0] * s, u)

    # Z_3 automorphism phi: 1 -> 1, i -> j -> k -> i:
    def q_phi(x: tuple[int, int], k: int) -> tuple[int, int]:
        k %= 3
        if x[1] == 0 or k == 0:
            return x
        return (x[0], ((x[1] - 1 + k) % 3) + 1)

    elems = [(q, c) for c in range(3) for q in q_elems]
    idx_of = {el: idx for idx, el in enumerate(elems)}
    mul = []
    inv = [0] * 24
    for i, (q1, c1) in enumerate(elems):
        row = []
        for j, (q2, c2) in enumerate(elems):
            prod = (q_mul(q1, q_phi(q2, c1)), (c1 + c2) % 3)
            k_idx = idx_of[prod]
            row.append(k_idx)
            if k_idx == 0:
                inv[i] = j
        mul.append(tuple(row))
    return tuple(mul), tuple(inv)


def count_2t_cayley(rel: str, mul: tuple[tuple[int, ...], ...], inv: tuple[int, ...]) -> int:
    surj = 0
    for a in range(24):
        ai = inv[a]
        for b in range(24):
            bi = inv[b]
            mp_g = {"a": a, "A": ai, "b": b, "B": bi}
            cur = 0
            for ch in rel:
                cur = mul[cur][mp_g[ch]]
            if cur != 0:
                continue
            seen = {0, a, b}
            stack = [a, b]
            while stack:
                u = stack.pop()
                for g in (a, b):
                    v = mul[u][g]
                    if v not in seen:
                        seen.add(v)
                        stack.append(v)
            if len(seen) == 24:
                surj += 1
    assert surj % 24 == 0
    return surj // 24


def psl2_obs_prime_trace_sq(rel: str, mer: str, lon: str) -> int | None:
    ra = sum(1 if c == "a" else (-1 if c == "A" else 0) for c in rel)
    rb = sum(1 if c == "b" else (-1 if c == "B" else 0) for c in rel)
    wa, wb = -rb, ra
    ma = sum(1 if c == "a" else (-1 if c == "A" else 0) for c in mer)
    mb = sum(1 if c == "b" else (-1 if c == "B" else 0) for c in mer)
    la = sum(1 if c == "a" else (-1 if c == "A" else 0) for c in lon)
    lb = sum(1 if c == "b" else (-1 if c == "B" else 0) for c in lon)
    hm = wa * ma + wb * mb
    hl = wa * la + wb * lb
    p0, q0, g = egcd(hm, hl)
    assert g == 1 and p0 * hm + q0 * hl == 1

    for p in (5, 7, 11, 13, 17):
        def mmul(x: tuple[int, int, int, int], y: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
            return (
                (x[0] * y[0] + x[1] * y[2]) % p,
                (x[0] * y[1] + x[1] * y[3]) % p,
                (x[2] * y[0] + x[3] * y[2]) % p,
                (x[2] * y[1] + x[3] * y[3]) % p,
            )

        def minv(x: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
            return (x[3] % p, (-x[1]) % p, (-x[2]) % p, x[0] % p)

        def mpow(x: tuple[int, int, int, int], e: int) -> tuple[int, int, int, int]:
            if e < 0:
                x = minv(x)
                e = -e
            r = (1, 0, 0, 1)
            while e:
                if e & 1:
                    r = mmul(r, x)
                x = mmul(x, x)
                e >>= 1
            return r

        def ev(w: str, am: tuple[int, int, int, int], bm: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
            d = {"a": am, "A": minv(am), "b": bm, "B": minv(bm)}
            r = (1, 0, 0, 1)
            for c in w:
                r = mmul(r, d[c])
            return r

        def pgl_key(u: tuple[int, int, int, int], v: tuple[int, int, int, int]) -> tuple[int, int, int]:
            tu = (u[0] + u[3]) % p
            tv = (v[0] + v[3]) % p
            uv = mmul(u, v)
            tuv = (uv[0] + uv[3]) % p
            return ((tu * tu) % p, (tv * tv) % p, (tu * tv * tuv) % p)

        sl2 = []
        for a0 in range(p):
            for b0 in range(p):
                for c0 in range(p):
                    if a0 != 0:
                        d0 = ((1 + b0 * c0) * pow(a0, p - 2, p)) % p
                        sl2.append((a0, b0, c0, d0))
                    elif b0 != 0 and (b0 * c0) % p == p - 1:
                        for d0 in range(p):
                            sl2.append((0, b0, c0, d0))

        nsq = next(u for u in range(2, p) if pow(u, (p - 1) // 2, p) == p - 1)
        reps_a = [(1, 0, 0, 1), (p - 1, 0, 0, p - 1), (1, 1, 0, 1), (p - 1, 1, 0, p - 1), (1, nsq, 0, 1), (p - 1, nsq, 0, p - 1)]
        for tr_a in range(p):
            if (tr_a * tr_a - 4) % p != 0:
                reps_a.append((tr_a, 1, p - 1, 0))

        idp = (1, 0, 0, 1)
        nidp = (p - 1, 0, 0, p - 1)
        pairs = []
        keys = set()
        for am in reps_a:
            for bm in sl2:
                rv = ev(rel, am, bm)
                if rv == idp or rv == nidp:
                    mm = ev(mer, am, bm)
                    ml = ev(lon, am, bm)
                    uc = mmul(mpow(mm, p0), mpow(ml, q0))
                    vc = mmul(mpow(mm, -hl), mpow(ml, hm))
                    kv = pgl_key(uc, vc)
                    if kv not in keys:
                        keys.add(kv)
                        pairs.append((uc, vc))
        l1 = p * ((p - 1) // 2) // igcd(p, (p - 1) // 2)
        exp_g = l1 * ((p + 1) // 2) // igcd(l1, (p + 1) // 2)
        if not any(all(pgl_key(mmul(uc, mpow(vc, k)), minv(vc)) in keys for uc, vc in pairs) for k in range(exp_g)):
            return p
    return None


def verify_m004_zw_ring() -> bool:
    """Exact arithmetic in R = Z[x3]/(x3^2 - x3 + 1): elements (c0, c1) represent c0 + c1*x3."""
    def radd(u: tuple[int, int], v: tuple[int, int]) -> tuple[int, int]:
        return (u[0] + v[0], u[1] + v[1])

    def rsub(u: tuple[int, int], v: tuple[int, int]) -> tuple[int, int]:
        return (u[0] - v[0], u[1] - v[1])

    def rmul(u: tuple[int, int], v: tuple[int, int]) -> tuple[int, int]:
        # x3^2 = x3 - 1
        c2 = u[1] * v[1]
        return (u[0] * v[0] - c2, u[0] * v[1] + u[1] * v[0] + c2)

    def m2mul(x: tuple[tuple[int, int], ...], y: tuple[tuple[int, int], ...]) -> tuple[tuple[int, int], ...]:
        return (
            radd(rmul(x[0], y[0]), rmul(x[1], y[2])),
            radd(rmul(x[0], y[1]), rmul(x[1], y[3])),
            radd(rmul(x[2], y[0]), rmul(x[3], y[2])),
            radd(rmul(x[2], y[1]), rmul(x[3], y[3])),
        )

    def m2inv(x: tuple[tuple[int, int], ...]) -> tuple[tuple[int, int], ...]:
        det = rsub(rmul(x[0], x[3]), rmul(x[1], x[2]))
        assert det == (1, 0)
        return (x[3], (-x[1][0], -x[1][1]), (-x[2][0], -x[2][1]), x[0])

    # Non-abelian branch: a = [[1, -1], [1 - x3, x3]], mer = a*b = [[1, 1], [0, 1]]:
    am = ((1, 0), (-1, 0), (1, -1), (0, 1))
    mer_m = ((1, 0), (1, 0), (0, 0), (1, 0))
    bm = m2mul(m2inv(am), mer_m)
    gens = {"a": am, "A": m2inv(am), "b": bm, "B": m2inv(bm)}

    id2 = ((1, 0), (0, 0), (0, 0), (1, 0))
    rm = id2
    for ch in "aaabABBAb":
        rm = m2mul(rm, gens[ch])
    assert rm == id2

    lm = id2
    for ch in "aBAbABab":
        lm = m2mul(lm, gens[ch])
    assert lm[2] == (0, 0) and lm[0] == lm[3] and lm[0] in ((1, 0), (-1, 0))
    sgn = lm[0][0]
    tau = (sgn * lm[1][0], sgn * lm[1][1])
    tau_sq = rmul(tau, tau)
    return tau_sq == (-12, 0)


def main() -> int:
    src = pathlib.Path(__file__).resolve().read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal found")

    mul_2t, inv_2t = build_2t_cayley()
    degs, fox_dets, two_ts, obs_ps, gold_ok = [], [], [], [], []
    for nm, rel, mer, lon in PRESENTATIONS:
        alex = laurent_alex_from_relator(rel)
        assert alex[0] == 1 and alex[-1] == 1
        degs.append(len(alex) - 1)
        fox_dets.append(abs(sum(c * ((-1) ** i) for i, c in enumerate(alex))))
        two_ts.append(count_2t_cayley(rel, mul_2t, inv_2t))
        obs_ps.append(psl2_obs_prime_trace_sq(rel, mer, lon))
        gold_ok.append(poly_rem_zz(alex, [1, -3, 1]) == [])

    m3_ca = sum(1 if c == "a" else (-1 if c == "A" else 0) for c in CONTROL_M003[1])
    m3_cb = sum(1 if c == "b" else (-1 if c == "B" else 0) for c in CONTROL_M003[1])
    m3_tors = igcd(m3_ca, m3_cb)
    m3_2t = count_2t_cayley(CONTROL_M003[1], mul_2t, inv_2t)

    assert two_ts == [2, 2, 2, 2, 2, 2], two_ts
    assert fox_dets == [5, 5, 5, 15, 15, 5], fox_dets
    assert degs == [2, 40, 24, 18, 30, 12], degs
    assert gold_ok == [True, False, False, False, False, False], gold_ok
    assert obs_ps == [None, 17, 17, 13, 13, 11], obs_ps
    assert (m3_tors, m3_2t) == (5, 2)
    assert verify_m004_zw_ring() is True

    print(
        f"PASS: pure-stdlib referee_ul3_six_e8_survivors verified all 6 presentations + m003 control "
        f"(degs={degs}, fox_dets={fox_dets}, 2T={two_ts}, obs={obs_ps}, tau_cusp^2=-12, 0 floats, 0 external deps)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
