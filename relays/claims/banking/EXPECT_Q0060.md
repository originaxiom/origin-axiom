# Expectation, Q0060 (banking seat V1, fam1-v1-unset-04), committed before any computation

*2026-11-29. Card: relays/claims/CLAIM_2026-11-24_p642_laundering_group_finite_model.md on
agy/self-consistent-loop-2026-11-11 at f6d168c5a13099f6040d89bccaa9f26a64c25474 (the queue's record). Read: the card, its
folder listing and its recorded output json (the decisive script's stdout is not saved), the queue record. Not read: the
decisive, control, verify and referee scripts' bodies, the peer note. No code run yet.*

## The claim

At N = 15 the Galois group (Z/15)^x acts on parity-even observables (the Gauss sums g_3, g_5, g_15 and traces of B446's
Weil-quantised cat map U_15(A), A = [[2, 1], [1, 1]], and of U_S); its kernel there is {1, 4}, the squares, so the faithful
quotient is the Klein group V_4 = (Z/2)^2, of order 4 and exponent 2, refuting a single Z/2; on non-parity observables the
kernel is {1}; adding word-reversal on Sym^2(A_4 B_4) - Sym^2(B_4 A_4) (B766's chord) or passing to N = 105 gives F_2-rank 3.

## What this seat can decide, and how

The scalar level in full and exactly (sympy over Q(zeta_15)): the Gauss sums, their squares -3, 5, -15, the action of
each a in (Z/15)^x by zeta -> zeta^a, the kernel, the quotient's order and exponent. The Weil level with this seat's own
Weil representation of SL(2, Z/15) (the construction it used for Q0025), exact over Q(zeta_15): U_A, U_S, the parity
P = U_S^2, and the traces the card lists, each conjugated by every a; the kernel on the parity-even traces, and on
non-parity entries. B446's normalisation of U_A may differ from this seat's by a scalar, which the verdict will name if
it moves a kernel. The matrix level and N = 105 rest on B766's chord and on A_4, B_4, which the card does not define and
whose arc is not among its named premises; this seat expects not to decide them.

## Expectations

| | expectation | prior |
|---|---|---|
| X1 | the scalar kernel {1, 4}, quotient V_4 of order 4 and exponent 2 | 95% |
| X2 | the Weil parity-even kernel {1, 4} and non-parity kernel {1}, in this seat's normalisation | 60% |
| X3 | the matrix-level rank 3 and the N = 105 rank not decidable from the card | 80% |
| V | RETURN for the matrix level, with the scalar refutation recomputed | 60%; ACCEPT 30% |
