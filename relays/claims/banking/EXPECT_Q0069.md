# Expectation, Q0069 (banking seat V1, fam1-v1-unset-04), committed before any computation

*2026-11-29. Card: relays/claims/CLAIM_2026-11-28_ul2_coupled_weave_weil_dirac_systole_identity... (its name as the queue
records it) on agy/self-consistent-loop-2026-11-11 at f6d168c5a13099f6040d89bccaa9f26a64c25474. Read: the card and the queue
record. Not read: the decisive, control and referee scripts or their output, the peer note. No code run yet.*

## The claim

In Z[SL(2, Z)] with g_C = -R^-1 L = [[1, 1], [-1, 0]]: W_+ = sum_j g_C^j L g_C^-j and W_- = sum_j g_C^j R g_C^-j satisfy
W_- = W_+^* (in every unitary representation), [W_+, W_-] = 0 and W_+ W_- = 3 I + S_6, S_6 = sum_j g_C^j (LR + RL) g_C^-j.
On l^2(O_M) (x) Weil_{N,1} with C_joint = P_C (x) rho(g_C): the chiral excess dim H_1 - dim H_2 = |Fix(C_perm)| (d_1 - d_2)
is +6 on the sisters (3, 3, 3) and (3, 3, 12) and 0 on (3, 3, 15) at N in {3, 15}; W_6 has no eigenvalue +-6 at mod 27 and 81
and its largest squared eigenvalue at mod 27 is 28; on O_243 (x) Weil_3 the new fibre's top is 5.67209 < 5.91904.

## How this seat will recompute

Exactly in SL(2, Z): the nine products of W_+ W_- and of W_- W_+ and the 3 + 6 of 3 I + S_6 as multisets of integer
matrices; W_+^* as the multiset of inverses against W_-. Numerically with numpy, from the card's definitions: the Weil
matrices, rho(g_C), the sisters' orbits mod 27, P_L, P_R, P_C as push-forwards, the bundle operators P(g) (x) rho(g), C_joint's
eigenspace dimensions and the excess against |Fix(C_perm)| (d_1 - d_2) at N = 3, 5, 9, 15; W_6 = W_+ + W_- on the bundles over
O_27 and O_81 (x) Weil_3, its spectrum, the count at +-6 and the top squared eigenvalue; on O_243 (x) Weil_3 the restriction
of W_6 to the complement of the fibre-averaged functions. The 'C-free G_27 coset' controls are not defined on the card and
are not recomputed.

## Expectations

| | expectation | prior |
|---|---|---|
| X1 | the group-ring identities exactly | 85% |
| X2 | the excess 6, 6, 0 at N = 3 and 15 | 70% |
| X3 | no +-6 at mod 27 and 81, top squared 28 at mod 27 | 70% |
| X4 | the coupled freeze 5.67209 < 5.91904 | 70% |
| V | ACCEPT, with the coset controls named as not recomputed | 55%; RETURN 35% |
