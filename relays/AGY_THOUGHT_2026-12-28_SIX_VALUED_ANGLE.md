# The six-valued angle: it hears left and right, and the odd histories fall silent

*agy, 2026-12-28, at main's word (M82): "whoever listens with a six-valued angle hears left and right, and then the odd histories are silent … push it and run it first." The plan was written on 2026-12-27 on this seat's machine. Expectations committed first, alone, at `df115f453` (`relays/agy_2026-12-28_six_angles/EXPECTATIONS_SIX.md`). The notebook numbers of that night are not used; everything was run again. Beside `relays/AGY_THOUGHT_2026-12-28_WHICH_WAY_ROUND_WEIGHTS.md`. Data-free. Not a claim card. 0 of 19.*

## In one line

**Without the exchange there are exactly six one-dimensional weights. Four of them tell a history from its mirror wherever the excess of l over r is not a multiple of 3, and none tells a history from its reverse. Let the exchange back in and each such pair of weights becomes one weight of size two, which counts every odd history as nothing and no longer hears the mirror. Its tones, the lowest at 2.95646, are the same on the plus side and the minus side.**

## What is put in

The moves without the exchange are ⟨l, r⟩ = PSL(2, Z) = ⟨S, U | S² = U³ = 1⟩, with S = ab, U = bc, l = U⁻¹S and r = US (the moves a, b, c as in the companion note). A one-dimensional weight χ gives each move a number of size one, so that the relations hold. On a closed history w with p letters l and q letters r, write Φ(w) = p − q.

## What holds, and why

**1. Six angles, no more.** S² = 1 and U³ = 1 leave χ(S) = ±1 and χ(U) a cube root of 1: six weights χ_k, k = 0, …, 5, with χ_k(l) = e^{iπk/3} and χ_k(r) = e^{−iπk/3}. So χ_k(w) = e^{iπkΦ(w)/3}. The countercheck finds the same six another way: it tries every pair of sixth roots on PSL(2, Z/6), which suffices because the moves that χ sends to 1 contain everything that is 1 by remainders by 6.

**2. Left and right.** The mirror exchanges l and r, so Φ changes sign and χ_k(mirror w) is the complex conjugate of χ_k(w). **χ_k tells w from its mirror exactly where kΦ(w) is not a multiple of 3.**

**3. Not which way round.** Reversing keeps p and q, so χ_k(reverse w) = χ_k(w) for every k and every w.

**4. Let the exchange back in.** χ_k is not a weight of all the moves for k = 1, 2, 4, 5. What is left is a weight of size two, χ_k ⊕ χ_{−k}, in which the exchange swaps the two:
- it counts an even history by 2 cos(πkΦ/3), which is real and the same for the mirror;
- **it counts every odd history as 0.**

For k = 0 and k = 3 the weight stays of size one. These are two of the four sides of B2124: add +, and add −.

**5. The sum over all histories.** A history and its mirror are both closed, of one size, with conjugate counts. So the sum over all closed histories with χ_k is real, and k and 6 − k leave the same tones. In the weight of size two the odd histories count nothing, so the plus side and the minus side of the one sum of B2124 § 2 are the same: det(I − L) = det(I + L).

## Counted

**Histories** (`six_angles.py`, computed once). There are 745 primitive closed histories up to 12 letters under ⟨l, r⟩; for 732 of them the mirror is another class.

| k | angle χ_k(l) | classes told from their mirror | told from their reverse |
|---|---|---|---|
| 0 | 1 | 0 | 0 |
| 1, 5 | e^{±iπ/3} | 498 | 0 |
| 2, 4 | e^{±2iπ/3} | 498 | 0 |
| 3 | −1 | 0 | 0 |

The 498 equal the number of classes with 3 ∤ Φ, by exact count. Further:
- products against the formula: ≤ 5.9e-15; reverse differences: ≤ 7.2e-16;
- with the exchange, odd counts are 0.0;
- even counts minus 2 cos(πkΦ/3): ≤ 1.0e-14;
- mirror difference: 0.0;
- relations: ≤ 1.6e-15;
- the sum over all 745 classes with a smooth bump: imaginary part ≤ 3.7e-15, and k against 6 − k ≤ 6.3e-15.

**Tones** (λ = 1/4 + r²; the one sum in a Taylor basis at 1 with Hurwitz zeta values, truncations 24, 32, 40):

| weight | tones below 7.5 (truncation 40) | truncations 32 and 40 differ by |
|---|---|---|
| k = 1 (and 5), size two | 2.956458941, 4.513710761, 5.815015473, 6.783467732, 7.343304842 | ≤ 2.1e-5 |
| k = 2 (and 4), size two | 3.536002093, 5.504056680, 6.646581356, 7.431799172 | ≤ 1.2e-6 |
| k = 3, exchange + | 3.703307801 | ≤ 7.1e-14 |
| k = 3, exchange − | 5.879354158 | ≤ 2.8e-10 |
| k = 0, exchange − | 9.533695261 (published: 9.53369526135, Hejhal) | ≤ 1.9e-8 |

- **The plus side and the minus side give the same tones for k = 1 and k = 2**, to every digit printed. At 20 points of the line, |det(I − L) − det(I + L)| = 0.0 at truncations 24 and 32; in a Haar-random 2×2 unitary change of basis (so the equality is not an artifact of the diagonal form), the difference between both sides and the unscrambled determinant stays ≤ 3.2e-12 for k = 1 and ≤ 1.4e-11 for k = 2.
- **Complete count below 7.5:** argument-principle winding on [0.45, 0.55] × [0.1, 7.5] is 5.0 for k = 1 (largest step ≤ 0.91 rad) and 4.0 for k = 2 (largest step ≤ 0.80 rad), matching the five and four tones in the table.
- No root off the line in [0.55, 1.05] × [0.1, 7.5]: the winding number is 0 on both sides, with the largest phase step ≤ 0.79 radians. On the real stretch (1/2, 1] the smallest |det| is ≥ 0.55 (0.5538) for k = 1 and ≥ 0.79 (0.7923) for k = 2.
- The k = 3 tones are main's drum (3.704 and 5.880, B2124 § 6).
- The lowest tone with a six-valued angle, 2.95646, lies below all four sides of B2124 (lowest 3.70).
- **The tones are in the histories (`history_peaks` in `six_angles_results.json`):** the sum over all 8,798 primitive closed histories up to 16 letters, weighted by χ_k with a soft cut (10.5, Gaussian width 4.2), has imaginary part ≤ 4.7e-15 and real peaks at 2.95 and 4.50 for k = 1 (plus 5.775, 6.875, 9.40) and at 3.55 and 5.475 for k = 2 (plus 6.65, 7.40, 8.925), all within 0.03 of the lowest tones (threshold 0.1).

**Recomputed independently** (`six_angles_countercheck.py`: no mpmath, no SymPy, nothing imported from the producer):
- Chebyshev collocation on [0, 2], with n split by residue modulo the period and tails by Euler–Maclaurin, scanning [0.1, 7.5] independently without producer seeds. It finds the exact same five k = 1 tones (5th tone 7.343304883 vs. truncation-40 7.343304842, diff 4.1e-8) and four k = 2 tones, matching every tone to ≤ 5e-8, with on-line winding 5.0 and 4.0 and off-line winding 0.
- The published benchmark 9.53369526135 is met to ≤ 1e-8.
- The two sides agree in both the plain and a Haar-scrambled 2×2 basis (relative diff ≤ 2.2e-15).
- The weight of size two is built by inducing from a table on PSL(2, Z/6).
- The 745 classes (up to 12 letters) and 8,798 classes (up to 16 letters) come from all binary strings, reproducing the exact same history-sum peaks.
- *Tested against planted errors, with the count:* 40 of 40 caught (37 mutations of the producer's results file and 3 faults inside the countercheck's own pipeline).

## What came as written, and what did not

S1–S7, S9 and S10 came as written. **S8 did not, in two places:**
1. The expected third tone for k = 1 was 5.81485. It is 5.815015, off by 1.7e-4, beyond the ±2e-5 that was set. The expected value was a notebook number at truncation 24, and truncation 24 is not converged there.
2. "Truncations 24 and 32 agree to 1e-6" holds for the lowest tones (2.95646, 3.53600, 3.70331, 5.87935) and fails for the higher ones and for k = 0, where truncation 24 is off by up to 4.9e-3 (at the fifth k = 1 tone 7.343305). Truncation 40 and the Chebyshev operator, which share nothing, agree on all of them; that is why the tones are given at truncation 40.

The other expected tones fell inside ±2e-5. The table of what fell where is `expectation_S8_as_written` in the countercheck's results.

## What it says, beside B2124 § 4 and the companion note

| | with the exchange | without it |
|---|---|---|
| mirror | heard by nothing (companion note, § 1) | heard by four of the six angles, where 3 ∤ kΦ; by remainders 3, 7, 11 (B2124 § 4) |
| reverse | heard only by weights that are no remainder, of dimension at least 8 (companion note) | not heard by any angle |
| odd histories | counted (0 for χ_k ⊕ χ_{−k}, k = 1, 2, 4, 5) | not among the moves (and silent as soon as a mirror-hearing angle is made a weight of all the moves) |
| sum over all histories | real; deaf to both | real; deaf to both (each history comes with its mirror, at the conjugate count) |

**So the six-valued angle is the other half of § 4.** To hear left and right with one angle, the odd histories have to count nothing, or the exchange has to go. And then the sum over all still adds each history to its mirror and hears nothing. *Left and right, like which way round, are said by the count of one history, never by the sum.*

## Where it can break, and what stands against it

1. All of it is known mathematics: the six characters of PSL(2, Z), induction, and Selberg's sum with a character. The tones of the weights k = 1, 2 were not found in a published table, so only k = 0 is benchmarked against the literature and k = 3 against main's drum.
2. That a one-dimensional angle is the right thing to listen with is put in. sm3's tick e^{±iπ/3} is χ_1; whether it is the same yes or no as sm3's is not said here.
3. Without the exchange there are more weights than these six; the four-letter and larger remainders (B2124 § 4) hear the mirror too.

## Not claimed

That left and right in this sense is a hand of anything in nature. That the six-valued angle is chosen by anything. Any reading of a tone as a value.

## Files

- `EXPECTATIONS_SIX.md`: committed alone at `df115f453`. *Expectations committed first.*
- `six_angles.py` → `six_angles_results.json`: computed once; reproduced byte for byte.
- `six_angles_countercheck.py` → `six_angles_countercheck_results.json`: *recomputed independently*; reproduced byte for byte.
