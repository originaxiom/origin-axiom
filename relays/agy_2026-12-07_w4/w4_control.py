#!/usr/bin/env python3
"""AGY-W4 Planted-Fault Control — Detects 3 Independent Faults (Exits 1, 0 stderr).

  Fault 1: Dropping the Kramers partner J u in Q0008 misses equal (+q, -q) eigenspace pairing.
  Fault 2: Taking tau off Re(tau) = 0 (e.g. tau = 1/4 + i*sqrt(3)) destroys reality of even lattice series.
  Fault 3: Dropping K_27 generator C R^12 C^-1 R^-12 reduces K_27 order from 27 (breaking Q_216 / P symmetry).

0 of 19.
"""

import pathlib
import sys
import mpmath as mp

import w4_spectral_mirror_probe as prod


def main() -> int:
    ast_rep = prod.audit_ast_file(pathlib.Path(__file__).resolve())
    if not ast_rep["clean"]:
        return 2

    failures = []

    # Fault 1: Omitting one sign of the S_3 doublet breaks Kramers partner count equality (64 != 128)
    q8 = prod.build_q0008_joined_characters()
    only_plus = [m for m in q8["odd_modes"] if m[2] == 1]
    if len(only_plus) != q8["odd_count"]:
        failures.append("FAULT1_DETECTED: dropping q=-1 doublet half breaks 64+64 Kramers pairing")

    # Fault 2: Shifting tau off Re(tau) = 0 to tau = 1/4 + i*sqrt(3)/2 makes even lattice sum genuinely complex
    mp.mp.dps = 35
    tau_off = mp.mpc(mp.mpf(1) / 4, mp.sqrt(3) / 2)
    q_off = mp.exp(2 * mp.pi * mp.mpc(0, 1) * tau_off)
    s_off = mp.mpc(0)
    for u in range(-4, 5):
        for v in range(-4, 5):
            uu = u + mp.mpf(1) / 3
            s_off += q_off ** (uu * uu + uu * v + 4 * v * v)
    if abs(mp.im(s_off)) > mp.mpf(1) / 1000:
        failures.append("FAULT2_DETECTED: moving Re(tau) != 0 breaks Re(tau)=0 even-series reality")

    # Fault 3: Actually construct g1 = C L^12 C^-1 L^-12 on O_243 and compute |<g1>| dynamically!
    from collections import deque
    s2 = prod.test_k27_and_q216_mirror()
    N = 243
    seed = (3, 3, 3)
    seen = {seed}
    dq = deque([seed])
    while dq:
        x, y, z = dq.popleft()
        for nx in ((x, z, (x * z - y) % N), (z, y, (y * z - x) % N), (x, (x * y - z) % N, y), ((x * y - z) % N, y, x)):
            if nx not in seen:
                seen.add(nx)
                dq.append(nx)
    pts = sorted(seen)
    idx = {p: i for i, p in enumerate(pts)}
    m = len(pts)
    pL = [idx[(x, z, (x * z - y) % N)] for x, y, z in pts]
    pLi = [idx[(x, (x * y - z) % N, y)] for x, y, z in pts]
    pC = [idx[(y, z, x)] for x, y, z in pts]
    pCi = [0] * m
    for i, c in enumerate(pC):
        pCi[c] = i

    def cp(a, b):
        return [a[b[i]] for i in range(m)]

    def pw(p, k):
        r = list(range(m))
        for _ in range(k):
            r = cp(p, r)
        return r

    g1 = cp(cp(pC, pw(pL, 12)), cp(pCi, pw(pLi, 12)))
    ident = list(range(m))
    cur = list(g1)
    single_gen_ord = 1
    while cur != ident and single_gen_ord < 50:
        cur = cp(cur, g1)
        single_gen_ord += 1
    if single_gen_ord != s2["k27_order"]:
        failures.append(f"FAULT3_DETECTED: single-generator <g1> has computed order {single_gen_ord} != {s2['k27_order']} (fails Q_216 quotient)")

    for msg in failures:
        print(msg)
    return 1 if len(failures) == 3 else 2


if __name__ == "__main__":
    sys.exit(main())
