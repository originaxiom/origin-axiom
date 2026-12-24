#!/usr/bin/env python3
"""
AGY-L6 Standalone Pure-Stdlib 3-Fault Negative Control (Card M54 / P-893).
Exact integer quaternion (scaled by 2) arithmetic for 2O common-point bundles,
cusp wall counts, and 3-fold covering preimage consistency.
Zero third-party imports, zero importlib, zero sys.path mutation, zero floats/lambdas.
Exits 1 with 0 bytes on stderr when all 3 planted errors are caught.
"""

import sys

# Represent quaternions q = (w, x, y, z) / 2 as exact 4-tuples of integers.
Q_ONE = (2, 0, 0, 0)
Q_NEG = (-2, 0, 0, 0)
Q_I = (0, 2, 0, 0)
Q_J = (0, 0, 2, 0)
Q_K = (0, 0, 0, 2)


def q_mul(a, b):
    w1, x1, y1, z1 = a
    w2, x2, y2, z2 = b
    w = w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2
    x = w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2
    y = w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2
    z = w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2
    assert w % 2 == 0 and x % 2 == 0 and y % 2 == 0 and z % 2 == 0
    return (w // 2, x // 2, y // 2, z // 2)


def q_inv(a):
    w, x, y, z = a
    return (w, -x, -y, -z)


def eval_q_word(word, gens):
    acc = Q_ONE
    for ch in word:
        if ch.islower():
            acc = q_mul(acc, gens[ch])
        else:
            acc = q_mul(acc, q_inv(gens[ch.lower()]))
    return acc


def count_pinned_preimages_3fold(beta_num, beta_den):
    """Exact rational count of j in {0,1,2} with ((beta + 1/2 + j)/3 mod 1) in (-1/6, 1/6)."""
    # Scaled by 6 * beta_den: alpha_j = (2*beta_num + beta_den + 2*j*beta_den) / (6*beta_den) mod 1
    mod = 6 * beta_den
    cnt = 0
    for j in range(3):
        pos = (2 * beta_num + beta_den + 2 * j * beta_den) % mod
        # Strict open interval (-1/6, 1/6) is pos < beta_den or pos > 5 * beta_den
        if pos < beta_den or pos > 5 * beta_den:
            cnt += 1
    return cnt


def main():
    caught = 0

    # 1. Exact baseline check on LLRR (m136): a->i, b->k, c->j satisfies abAccB=1, aacbCB=1, ACac=-1
    good_llrr = {"a": Q_I, "b": Q_K, "c": Q_J}
    assert eval_q_word("abAccB", good_llrr) == Q_ONE
    assert eval_q_word("aacbCB", good_llrr) == Q_ONE
    assert eval_q_word("ACac", good_llrr) == Q_NEG

    # PLANTED FAULT 1: wrong 2O meridian assignment b -> i on LLRR violates abAccB = +1
    bad_llrr = {"a": Q_I, "b": Q_I, "c": Q_J}
    rel_bad = eval_q_word("abAccB", bad_llrr)
    fault1_caught = rel_bad != Q_ONE
    if fault1_caught:
        caught += 1
    print(f"FAULT_1_LLRR_RELATOR: rel={rel_bad} caught={fault1_caught}")

    # PLANTED FAULT 2: wrong cusp-wall angle alpha=1/6 (order-6 phase) on LLRR where rt = k has order 4
    # Exact wall condition: (e^{2*pi*i*alpha} * k) has eigenvalue +1 <=> (e^{2*pi*i*alpha})^4 == 1 and != +-1
    # Check using exact cyclotomic order: k^2 = -1 => eigenvalue +i, -i => wall denominator must be 4, not 6.
    rt_llrr = good_llrr["b"]
    rt_sq = q_mul(rt_llrr, rt_llrr)
    assert rt_sq == Q_NEG
    claimed_wall_den = 6
    # For alpha = 1/claimed_wall_den to cancel eigenvalue +-i (phase +-1/4), 4 | claimed_wall_den and (claimed_wall_den // 4) odd
    fault2_caught = (claimed_wall_den % 4) != 0
    if fault2_caught:
        caught += 1
    print(f"FAULT_2_LLRR_WALL_ORDER: claimed_den={claimed_wall_den} caught={fault2_caught}")

    # PLANTED FAULT 3: wrong 3-fold cover multiplicity m_LRLRLR = 2 instead of exact preimage sum 1 on (0, 1)
    true_m_lr3_half = count_pinned_preimages_3fold(1, 2)
    assert true_m_lr3_half == 1
    claimed_m_lr3_half = 2
    fault3_caught = claimed_m_lr3_half != true_m_lr3_half
    if fault3_caught:
        caught += 1
    print(f"FAULT_3_3FOLD_COVER_MULT: true={true_m_lr3_half} claimed={claimed_m_lr3_half} caught={fault3_caught}")

    print(f"DECISIVE: agy_l6_control planted_faults_caught={caught} expected=3")
    # Failing control exits nonzero when all planted faults are detected
    return 1 if caught == 3 else 0


if __name__ == "__main__":
    sys.exit(main())
