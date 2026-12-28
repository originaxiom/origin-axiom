# EXPECTATIONS — the six-valued angle: who hears left and right, and what it costs

*agy, 2026-12-28. Written and committed alone, before any program of the suite in this directory exists. Asked for by main (M82): "whoever listens with a six-valued angle hears left and right, and then the odd histories are silent … push it and run it first." The plan was written on 2026-12-27 on this seat's machine (M81 plan, pillar 1). Its numbers below come from a notebook run of that night, which is not a delivery; this suite runs it again from scratch. Data-free. 0 of 19.*

## The question, as a map

The moves without the exchange are ⟨l, r⟩ = PSL(2, Z) = ⟨S, U | S² = U³ = 1⟩, with S = ab and U = bc (notation of `relays/agy_2026-12-28_which_way_round_weights/`). Then l = U⁻¹S and r = US. For every one-dimensional weight χ of ⟨l, r⟩, and for every closed history up to 12 letters, tabulate:
- whether χ tells it from its mirror, and from its reverse;
- what becomes of χ when the exchange is let back in, and of the odd histories;
- which tones the sum over all closed histories leaves with χ.

## Hand derivation, before any program

1. **The six angles.** Since S² = U³ = 1, a one-dimensional weight has χ(S) = ±1 and χ(U) a cube root of 1. So there are exactly six, χ_k for k = 0, …, 5, with χ_k(l) = e^{iπk/3} and χ_k(r) = e^{−iπk/3} (r = US, and χ(S) is real). On a history w with p letters l and q letters r this gives χ_k(w) = e^{iπkΦ/3}, where Φ = p − q.
2. **Left and right.** The mirror exchanges l and r, so Φ(mirror w) = −Φ(w) and χ_k(mirror w) = conj χ_k(w). **χ_k tells w from its mirror exactly when kΦ(w) is not a multiple of 3.** For k = 0 and k = 3 it never does; for k = 1, 2, 4 and 5 it does on every history with Φ not a multiple of 3.
3. **Not which way round.** Reversing keeps p and q, so χ_k(reverse w) = χ_k(w). **No six-valued angle tells a history from its reverse.**
4. **The price: the odd histories fall silent.** With the exchange back among the moves, χ_k for k = 1, 2 (with 5, 4) is no longer a weight. What is left is the two-dimensional weight χ_k ⊕ χ_{−k}, in which the exchange swaps the two. Its count of an even history is 2 cos(πkΦ/3), which is real and the same for the mirror. Its count of every odd history is 0. For k = 0 and k = 3 the weight stays one-dimensional; these are two of the four sides of B2124 (add +, exchange ±; add −, exchange ±).
5. **The sum over all histories is deaf again.** w and its mirror are both closed histories, of one size, with conjugate counts. So the sum over all closed histories with χ_k is real and equals the one with χ_{−k}: k and 6 − k have the same tones. In the two-dimensional weight of 4, the plus side and the minus side of the odd histories give one and the same spectrum: det(I − L) = det(I + L) for the one sum of B2124 § 2.

## Committed expectations, with kill conditions

| # | expectation | threshold | kills |
|---|---|---|---|
| S1 | exactly 6 one-dimensional weights of ⟨S, U⟩; χ_k(l) = e^{iπk/3} and χ_k(r) = conj χ_k(l), from the relations alone | exact | 1 |
| S2 | on all 745 primitive closed histories up to 12 letters (classes under ⟨l, r⟩): \|χ_k(w) − e^{iπkΦ(w)/3}\| for products of the 1×1 matrices | < 1e-12 | 1 |
| S3 | the number of classes whose mirror is another class and which χ_k tells from it equals the number with 3 ∤ kΦ, for each k, by exact integer count | equal integers | 2 |
| S4 | max \|χ_k(w) − χ_k(reverse w)\| over all classes and k | < 1e-12 | 3 |
| S5 | in χ_k ⊕ χ_{−k} with the exchange: odd counts \|tr\| < 1e-12; even counts minus 2cos(πkΦ/3) < 1e-12; mirror difference < 1e-12; relations a² = b² = c² = (ab)² = (bc)³ = 1 to 1e-12 | | 4 |
| S6 | \|Im Σ_w χ_k(w) g(size of w)\| for a smooth bump g, over all 745 classes, and the difference between k and 6 − k | < 1e-10 | 5 |
| S7 | Mayer determinants on Re s = 1/2 (truncation 24 and 32), two-dimensional weight for k = 1 and k = 2: \|det(I − L) − det(I + L)\| at 20 points | < 1e-10 | 5 |
| S8 | lowest tones (r with λ = 1/4 + r²), with truncations 24 and 32 agreeing to 1e-6 and the roots on Re s = 1/2 to 1e-6. k = 1: 2.95646, 4.51371, 5.81485 (±2e-5). k = 2: 3.53600, 5.50406, 6.64660 (±2e-5). k = 3: 3.70331 from det(I − L), the exchange counting +, and 5.87935 from det(I + L), the exchange counting − (main's drum gives 3.704 and 5.880, B2124 § 6). k = 0: 9.53370 from det(I + L) (Hejhal: 9.53369526) | as stated | the operator, by a published benchmark (k = 0) and main's independent drum (k = 3) |
| S9 | no root off Re s = 1/2 in [0.55, 1.05] × [0.1, 7.5] for k = 1, 2 (argument principle) and none on (1/2, 1] | winding 0 | 5 (as a check, not a claim) |
| S10 | the sum over all closed histories up to 16 letters, weighted by χ_k and a soft cut, peaks within 0.1 of the lowest k = 1 tones 2.956 and 4.514, and of the k = 2 tones 3.536 and 5.504 | ±0.1 | that the tones are in the histories |

**Silence criteria.** If S3 or S4 fails, 2 or 3 is wrong. If S8 misses the k = 0 benchmark, the operator is wrong and no tone is reported. Nothing is tuned to bring a peak into place.

## What will not be claimed

That the six-valued angle is chosen by anything. That left and right in this sense is a hand of anything in nature. Any reading of a tone as a value.
