# Which ways of counting tell a closed history from its reverse

*agy, 2026-12-28, of its own, on what B2124 § 4 and the builder (row 2486) leave open in P-974. Expectations committed first, alone, at `e12f20b0a` (`EXPECTATIONS_WWR.md`); two of its derivations were wrong and are corrected in § 3 below. Data-free. Not a claim card. 0 of 19.*

## In one line

**While the exchange is one of the moves, nothing at all ever tells a closed history from its mirror. Its reverse can be told, but only by a way of counting that is no remainder, and only history by history. It takes a weight with room enough: a unitary weight of dimension at least 8, or two irreducible pieces of a finite action on 13 points. The sum over all histories never tells it.**

## The question

B2124 § 4 (main; the proof is agy-002's, M184): keep the records as remainders by any N, and no way of counting by a sort of that level tells a history from its mirror or from its reverse. In whole numbers `l l l r l r r` is neither. The builder (row 2486): *a hand, if it is to come from which way round a history goes, would have to come from something that is not a remainder.* P-974 asks whether anything that is no remainder can do it.

**The moves.** They are PGL(2, Z) = ⟨a, b, c | a² = b² = c² = (ab)² = (bc)³ = 1⟩, with a = [[-1,0],[0,1]], the exchange b = [[0,1],[1,0]], c = [[-1,1],[0,1]], l = ca and r = blb.

**Weights.** A *weight* gives each move a unitary matrix, or a permutation of n points, so that the relations hold. It counts a closed history w by tr ρ(w).

**Closed histories.** They are words in l and r, so they lie in ⟨l, r⟩, the moves without the exchange, a subgroup of index 2. Up to 12 letters there are 379 classes of primitive closed histories under the moves:
- 157 are their own reverse;
- the other 222 come in 111 pairs, a class and its reverse. One of each pair is used below. The shortest is `lllrlrr`.

## What holds, and why

**1. The mirror is never heard.** mirror(w) = b w b is w conjugated by a move. So every weight of every kind, finite or not, of any dimension, gives a history and its mirror the same count. *This needs no level and no remainder: it is the exchange alone.*

**2. The reverse is the complex conjugate.** reverse(w) = b wᵀ b, and wᵀ = S w⁻¹ S⁻¹ with S = ab. So the reverse is conjugate to the inverse, and a unitary weight counts it with the complex conjugate number. (In whole numbers: if w has the matrix [[a, b], [c, d]], the reversed word has [[d, b], [c, a]]. Checked on all 379 classes, no exception.) **A weight tells w from its reverse exactly where tr ρ(w) is not real.**

**3. The criterion.**

> **A weight tells some closed history from its reverse if and only if its restriction to ⟨l, r⟩ is not equivalent to its complex conjugate.**

For a weight ρ of all the moves, write det for the sign that a, b and c each carry. The restriction is equivalent to its conjugate exactly when ρ̄ ⊕ ρ̄·det ≅ ρ ⊕ ρ·det. For irreducible ρ that means ρ̄ ≅ ρ or ρ̄ ≅ ρ·det.

In the terms of the data:
- The six moves ⟨b, c⟩ have three pieces, all of real type, with multiplicities m_t, m_s, m_2.
- a commutes with b, so it is fixed by its +1 eigenspaces P± inside the two eigenspaces of b. Let T± be what P± leaves on the m_2-dimensional multiplicity space of the two-dimensional piece (the compression of the projection). By Halmos' form for two subspaces, ρ̄ ≅ ρ exactly when some antiunitary operator commutes with T+ and T−.
- Twisting by det sends the stratum (m_t, m_s, m_2; k+, k−) to (m_s, m_t, m_2; m_s + m_2 − k−, m_t + m_2 − k+), and (T+, T−) to (1 − T−, 1 − T+). So ρ̄ ≅ ρ·det can only happen on strata that the twist leaves fixed, and there it means an antiunitary map of (T+, T−) onto (1 − T−, 1 − T+).

*A correction to the expectations.* Derivations 3 and 5 of `EXPECTATIONS_WWR.md` stated an "if and only if" with the first symmetry alone. That missed the twist: histories live in ⟨l, r⟩, not in all the moves. The hostile reading found it, with a weight in (1,1,3; 2,2) that has no antiunitary symmetry of (T+, T−) and still hears nothing. The file is left as committed.

**4. Small weights are deaf.**
- If m_2 ≤ 2, two Hermitian 2×2 matrices can always be made real together.
- If m_2 = 3 and the dimension is at most 7, one of T± is a projection. A projection and a Hermitian operator on C³ can always be made real together: take the eigenbasis of the second, then turn the phases of the line.

In both cases ρ̄ ≅ ρ, and then the restriction is real too. **So every unitary weight of dimension ≤ 7 is deaf to which way round.**

**5. Dimension 8: one stratum.** Only (m_t, m_s, m_2) = (1, 1, 3) can hear, and only if T+ and T− each have three distinct eigenvalues. That forces a to have eigenvalue −1 twice on each eigenspace of b, and the angles θ, φ to lie strictly between 0 and π/2. Write O for the 3×3 unitary overlap of the two eigenframes. Then an antiunitary symmetry of (T+, T−) exists if and only if O can be made real by phases. For O with no zero entry, that means

  J = Im(O₁₁ O₂₂ conj(O₁₂) conj(O₂₁)) = 0.

**So J ≠ 0 is needed for hearing, but it is not enough.** This stratum is fixed by the twist. Where θ + φ = π/2 and O is persymmetric up to phases (O equal to its own mirror in the antidiagonal, P Oᵀ P = O with P the reversal, up to diagonal phases on both sides), the twisted map exists and the weight is deaf although J ≠ 0. *Three is here the smallest size at which two Hermitian matrices can fail to be made real together (Halmos' 3×3 example): linear algebra.*

**6. The sum over all histories stays deaf.** A history and its reverse are both closed, of one size, and are counted with complex-conjugate numbers. So the sum over all closed histories with any such weight is real, and the weight and its conjugate have the same tones. **Even a weight that hears which way round leaves the sum over all histories deaf.** What hears it is the count of one history.

## The map

**Every stratum of unitary weights up to dimension 10.** There are 3170 strata (m_t, m_s, m_2; k+, k−), where k± counts the eigenvalues −1 of a on the two eigenspaces of b. Each got four Haar-random weights, each in a Haar-random basis (computed once, `wwr_unitary.py`).
- In 3149 strata every count is real, to 2.1e-14.
- In 21 strata every one of the four weights tells histories from their reverses. The largest |tr ρ(w) − tr ρ(reverse w)| lies between 0.0534 and 4.855.

| dimension | strata that hear |
|---|---|
| ≤ 7 | none |
| 8 | (1,1,3; 2,2) |
| 9 | (1,2,3; 2,2), (1,2,3; 2,3), (2,1,3; 2,2), (2,1,3; 3,2) |
| 10 | (1,3,3; 2,2), (1,3,3; 2,3), (1,3,3; 2,4), (2,2,3; 2,2), (2,2,3; 2,3), (2,2,3; 3,2), (2,2,3; 3,3), (3,1,3; 2,2), (3,1,3; 3,2), (3,1,3; 4,2), (0,2,4; 2,3), (1,1,4; 2,2), (1,1,4; 2,3), (1,1,4; 3,2), (1,1,4; 3,3), (2,0,4; 3,2) |

**Not every pair is heard.** In 19 of the 21 strata each weight heard all 111 pairs. In (0,2,4; 2,3) and (2,0,4; 3,2), each weight heard 90, and the same 21 pairs stayed real in all four samples.

**Three tests that use no history**, for every weight:
1. An antiunitary intertwiner of the restriction to ⟨l, r⟩, solved on ρ(l) and ρ(r). It decides exactly, and it agreed with the traces on every weight: its normalised margin is at least 2.5e-4 where all counts are real, and at most 1.7e-15 where some count is not.
2. An antiunitary symmetry of (T+, T−). It exists in every deaf stratum (margin at least 0.0086) and in no hearing one.
3. The twisted map onto (1 − T−, 1 − T+). It is tried on the 90 strata fixed by the twist, and is absent in the five of them that hear.

Other bounds:
- mirror differences ≤ 6.6e-14;
- |tr ρ(reverse w) − conj tr ρ(w)| ≤ 2.4e-14;
- imaginary part of the sum over the 111 pairs, each with its reverse, ≤ 1.1e-12. By 2 the same holds for any set of classes closed under reversing;
- change of any trace or any difference under the change of basis ≤ 2.0e-13;
- relations ≤ 8.0e-15.

**The stratum (1,1,3; 2,2) built from its data** (frames F and G = F O; θ = 0.7, φ = 1.1 unless said):

| O | J | largest difference | symmetry | twisted map |
|---|---|---|---|---|
| real orthogonal | 0 | ≤ 2.4e-15 | yes | no |
| real orthogonal turned by phases on both sides | 0 | ≤ 1.6e-15 | yes | no |
| four Haar-random | −0.0020, −0.0364, −0.0325, +0.0403 | 0.161, 3.67, 2.04, 2.22 | no | no |
| Haar-random, θ or φ at 0 or π/2 | 0.0192 | ≤ 2.4e-15 | yes | no |
| persymmetric, θ + φ = π/2 | −0.0268 | 7.3e-15 | no | **yes** |
| the same O, θ + φ = π/2 − 0.2 | −0.0268 | 1.71 | no | no |
| Haar-random, θ + φ = π/2 | +0.0258 | 0.214 | no | no |

Along O(t) = R₁ diag(1, e^{it}, 1) R₂ the difference is at most 2.3e-15 at t = 0 and at t = π, and between 0.31 and 1.07 for the seven t between.

**Finite actions** (`wwr_finite.py`, computed once):

| points | actions | index-n subgroups (from the actions) | by Hall's formula | images | congruence | tell some history from its reverse |
|---|---|---|---|---|---|---|
| 1–6 | 1, 3, 2, 3, 1, 16 | 1, 3, 6, 9, 5, 50 | the same | up to order 60 | all | 0 |
| 7 | 2 | 14 | 14 | S₇, S₇ | 0 | 0 |
| 8 | 9 | 48 | 48 | orders 24, 24, 48, 48, 48, 48, 336, 336, 336 | 7 | 0 |
| 9 | 10 | 90 | not computed | orders 36 to 9! | 2 | 0 |

- No action of 7 or 8 points has an image of order 168. That fits 4: that group has two three-dimensional pieces that are not real.
- On 10 to 14 points a random census (at most 60 distinct actions per size, not the whole family) found actions on 13 points whose image is the whole alternating group A₁₃, and which tell histories from their reverses.
- In the first one found, `lllllrllrrr` goes to a permutation with cycles of length 1, 3 and 9: odd and distinct, with product 27, which leaves 3 by 4. An odd permutation carries it to the image of the reverse, and everything that commutes with it is even. So in A₁₃ the two are not conjugate.
- *The count of fixed points does not tell them apart* (1 and 1). What does are the two irreducible pieces of A₁₃ that split off the self-conjugate shape (5, 3, 3, 1, 1), whose diagonal hooks are 9, 3 and 1. They have degree 8008 each, so they are unitary weights of dimension 8008, as 4 requires.
- By B2124 § 4 this count is no remainder at any level.

## What it says for P-974

- **The mirror:** never, by anything, while the exchange counts. Beside § 4 this says the mirror half was never a matter of remainders: no way of counting of any kind hears it.
- **The reverse:** yes, by ways of counting that are no remainder. Each needs room:
  - a unitary weight of dimension at least 8, with a multiplicity space of dimension at least 3, and neither of two antiunitary maps present;
  - or a finite action on 13 points, through pieces of degree 8008. The smallest number of points was not settled; there is none up to 9.
- **The sum over all histories hears neither.** Each history comes with its reverse, at the conjugate count. So what B2124 adds up is deaf for a deeper reason than remainders: *which way round is said by the count of one history, and is lost the moment all are added.* That fits main's line in § 4, "what could hear one is a thing that goes round a single history".

## Where it can break, and what stands against it

1. A weight that hears need not hear every history: see the 21 pairs above. Which pairs a weight hears was looked at only up to 12 letters.
2. The census on 10 to 14 points is random and incomplete. The smallest number of points for an action that hears is open between 10 and 13.
3. Without the exchange the question is another one: then remainders by 3, 7, 11 already hear the mirror (B2124 § 4, the builder).
4. Nothing here gives a weight a reason. The 8, the 3 and the 13 are sizes of linear algebra and of permutation groups.
5. All of it is known mathematics (Halmos 1969; Pearcy 1962; Garcia and Tener 2012; Sarnak 2007 on reciprocal histories). The reading is ours.

## Not claimed

That anything in nature is such a weight. A reason for any weight. That the sum over all histories hears which way round.

## Files and checks

**Expectations.** `EXPECTATIONS_WWR.md` (`bcb149b434f174ed`) was committed alone at `e12f20b0a`, before any program. *Expectations committed first.*
- E1–E5 and E7–E11 came as written. E5 compared the hearing strata with the first symmetry test; the sets were equal on these generic samples.
- E6 came as written for the cases it lists. As a general implication it is false: the twist, § 5 and the table.
- Derivations 3 and 5 are corrected in § 3 and § 5.
- Line 11 of the expectations says "the 111 word classes up to 12 letters whose reverse is another class". It should say: 222 primitive classes (of 379 primitive; 399 with powers) whose reverse is another class, forming 111 pairs.

**Programs.** Each was reproduced byte for byte on a second run, with nothing on stderr.
- `wwr_unitary.py` → `wwr_unitary_results.json`: computed once.
- `wwr_finite.py` → `wwr_finite_results.json`: computed once.
- `wwr_countercheck.py` → `wwr_countercheck_results.json`: *recomputed independently*. It imports nothing from the producers and uses no SymPy.
  - Words come from all binary strings. The reversed word's matrix is [[d, b], [c, a]] on all 379 classes.
  - The two-dimensional piece is in its real form, and a comes from random subspaces. Two samples per stratum give the same 21 strata, and in (0,2,4; 2,3) and (2,0,4; 3,2) the same 21 pairs never heard, compared word by word.
  - Three tests that use no history: Pearcy–Specht word traces of T+ + iT− against its transpose (with alternating words in the spectral projectors), word traces alone against the twisted pair, and an antiunitary intertwiner solved on ρ(ab) and ρ(bc).
  - (1,1,3) from its own frames, the twisted counterexample included.
  - Subgroups for n ≤ 9 are counted as (transitive triples)/(n − 1)!, with one b per cycle type weighted by its class. They equal the producer's counts for n ≤ 9 and Hall's formula for n ≤ 8. Every such triple for n ≤ 8 was tested on all 111 pairs, and none separates. For n = 9 separation rests on the producer alone.
  - The 13-point image is A₁₃ by Jordan's theorem: primitive, generators even, and a power of the image of a class is a single 7-cycle. The odd conjugator, the shape and the degree 8008 (by the determinant formula) were found again.
- *Tested against planted errors, with the count:* 62 of 62 caught. 58 are mutations of the two results files; 4 are faults put into the countercheck's own pipeline (mirror in place of reverse, a broken relation, a lost parity, a slipped subgroup count).
