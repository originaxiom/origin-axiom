# Expectation, Q0254 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0254.md on the queue's branch (fam3-v1-high-02, agy/self-consistent-loop-2026-11-11; refiles Q0099, its text
the same but for the card id line). D8: premises B1953, B1955, B1976, B1982, P-589, P-845, P-882; none is this seat's.
Not blind, disclosed (K1): this seat banked Q0099 (ACCEPT), and before writing this it read the verdicts sm2 and sm3 had opened on
Q0099, both ACCEPT. It has not read the peer's note on Q0254 or anything filed on Q0254 by another seat. Q0099's verdicts, this
seat's among them, did not test the effect line; this one does.

This seat's script, relays/claims/banking/q0254_own.py (its Q0099 code, extended), will compute:
1. The arithmetic again: SL_2(F_5) perfect, Weil_5(r) of 120 elements with determinant 1, 6Y's spectrum on the even exterior
   module, 0 of 1000 linear trilinears, C_up and C_down invariant, ranks [3, 3, 2], the level scan. Expected: as at Q0099.
2. The ranks without this seat's reading: only the multiplet and H (or H-bar) projected, the third slot left whole.
3. Whether the invariance tests SL_2(F_5) at all: C_up and C_down under random matrices of SU(5), and under a unitary matrix
   of determinant not 1. Expected: invariant under all of SU(5), so the statement holds for every determinant 1
   representation of dimension 5 and is not specific to Weil_5 or to the object.
4. K7: the least level when each of the conditions (i), (ii), (iii) is dropped. Expected: 15, 10, 6, so 30 is lcm(2, 3, 5) of
   the three conditions put in.
Effect line (K9), against the premises: B1953 and B1955 already state the top-wedge up coupling, and both carry a correction of
2026-11-17 that it is generic, conditional on the Fock-space reading, and not a gain, the up sector's specification staying open.
The card says it "resolves" that obstruction and that no arc on main has it. It also claims "conditions" on A02, A03, S01, S02
and P-589, on which it appears to say nothing.
ACCEPT only if the effect is no larger than what is shown; RETURN if item 3 and the premises confirm the above; REFUSE if the
arithmetic fails. Expected: RETURN. Failing control: P replaced by rho(T), exit 1 with no traceback.
