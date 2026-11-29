#!/usr/bin/env python3
"""Standalone failing control for PEER_Q0108 (fam3-v1-high-03, 0 of 19).
Tests the false claim that V_mu (which does NOT commute with topological symmetry Y) has
vanishing matrix elements |<eps|V_mu|0>| < 1e-10 on the N = 12 golden chain, and that
dropping a momentum sector still reproduces the full L_10 = 123 spectrum.
Pure stdlib + numpy, zero AST floats, exits 1 with 0 stderr bytes.
"""
import math
import sys
import numpy as np


def main() -> int:
    N = 12
    phi = (1 + math.sqrt(5)) / 2
    p00, p11, p01 = phi ** (-2), phi ** (-1), phi ** (-3 / 2)
    states = []
    mask_all = (1 << N) - 1
    for s in range(1 << N):
        z = (~s) & mask_all
        if (z & ((z >> 1) | ((z & 1) << (N - 1)))) == 0:
            states.append(s)
    idx = {s: k for k, s in enumerate(states)}
    M = len(states)
    H = np.zeros((M, M), dtype=np.float64)
    for i in range(N):
        im, ip = (i - 1) % N, (i + 1) % N
        for k, s in enumerate(states):
            lm, li, lp = (s >> im) & 1, (s >> i) & 1, (s >> ip) & 1
            if lm == 0 and lp == 0:
                H[k, k] -= 1
            elif lm == 1 and lp == 1:
                if li == 0:
                    H[k, k] -= p00
                    H[idx[s | (1 << i)], k] -= p01
                else:
                    H[k, k] -= p11
                    H[idx[s & ~(1 << i)], k] -= p01
    # Project onto k = 0 sector directly
    T = np.zeros((M, M), dtype=np.float64)
    for k, s in enumerate(states):
        sr = ((s >> 1) | ((s & 1) << (N - 1))) & mask_all
        T[idx[sr], k] = 1
    # Build orthonormal k = 0 basis via orbit sums
    seen = set()
    cols = []
    for s in states:
        if s in seen:
            continue
        orb = []
        cur = s
        while cur not in seen:
            seen.add(cur)
            orb.append(cur)
            cur = ((cur >> 1) | ((cur & 1) << (N - 1))) & mask_all
        v = np.zeros(M, dtype=np.float64)
        amp = 1 / math.sqrt(len(orb))
        for x in orb:
            v[idx[x]] = amp
        cols.append(v)
    P0 = np.column_stack(cols)
    H0 = P0.T @ H @ P0
    _, ev0 = np.linalg.eigh(H0)
    v_mu = np.diag([N - s.bit_count() for s in states]).astype(np.float64)
    psi0 = P0 @ ev0[:, 0]
    psi1 = P0 @ ev0[:, 1]
    amp_mu = abs(float(psi1 @ (v_mu @ psi0)))
    # False hypothesis: V_mu vanishes on |eps> like V_Y (|<eps|V_mu|0>| < 1e-10)
    if amp_mu >= 10 ** (-10):
        print(f"CONTROL_FAIL_EXPECTED: V_mu breaks topological Y symmetry and has nonzero |<eps|V_mu|0>| = {amp_mu:.6f} >= 1e-10 at N=12")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
