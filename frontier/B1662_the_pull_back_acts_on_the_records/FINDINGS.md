# B1662 — THE PULL-BACK ACTS ON THE RECORDS: the owner's ruling on P-179, made by the math (GENESIS v1.48)

**Verdict: PROVED** (a ruling arc: the facts the ruling rests on are verified and locked; GENESIS amended through the
adoption step). cc (main), 2026-10-16. **0 of 19;** the price unchanged, 4 + 9 = 13.

> *Sharpened 2026-10-17 (Review 65, from its sample read).*
> - *"The sign is generated" holds given GM5b, the adopted reading; it is a consequence of that ruling, not an independent derivation.*
> - *F3 is enumerated to entries ≤ 40, but it holds for every word in L and R. A word in L and R has non-negative entries, so ad = 1 + bc ≥ 1 and a, d ≥ 1. Its trace is then 2 only when a = d = 1, and otherwise at least 3, while an element fixing i or ω has trace 0 or ±1.*
> - *"At equal strength only this reading never settles" compares two readings, A and B′. Under A the returns saturate (the walk is transient); under B′ they grow. "Only" is relative to those two. The same sentence in GENESIS GM5b is to be scoped through adoption/amend.py (R65-3).*
> - *The open question about the pull-back's strength p is partly answered by B1663: p sets the side and the speed, not the averaged defect.*

## 0. Seen first

`VERDICT topic-sweep /pull.back|inverse move|GM5b|negating the records|sign of the word|positivity/: 10 of 1433 arcs on main match (NEGATIVE 2, PROVED 8)`
— the precedents are B1482 (the sign is the cancelling move), B1479 (the bit is the sign of the word state), B1083
(positivity as the arrow's home), B1640 (positivity's reach), B1454 and B1422. The rest use "positivity" in other
senses. Read: `speculations/S_THE_PUSH_BACK.md` §§8–9 (firewalled; the owner's passages, main's analysis, the sweep).
**Literature:** Kesten (1959), Furstenberg (1963) for random walks on non-amenable groups; Milnor for SL(2, ℝ)/SL(2, ℤ)
as the trefoil's complement; Series (1985) for the cutting sequences.

## 0b. Disclosed

- **No preregistration.** This is a ruling arc. Its four exact facts are elementary. Its three walks are seeded
  illustrations of the cited theorems, smaller versions of main's explorations of the same day (`pullback_readings.py`,
  4000 walks; `arrow_escape.py`, 2000 walks), whose results they reproduce.
- **The ruling.** The owner, 2026-10-16: "lest elaborate, see the options and recomendations then we decide. its not a
  matter of my preferences but math", and then "i accept your recomendations all". Main's recommendation is
  `S_THE_PUSH_BACK.md` §9.1.
- **The sweep** of the 24 arcs whose findings cite positivity was made before the ruling by a reading agent, and its
  substantive items were checked by main (§9.3).

## 1. The facts (`verification/the_pull_back_acts.py`; `.json`)

| fact | what | result |
|---|---|---|
| **F1** | PF1's form at the root: [LR, RL] has trace −2 and equals −U with U unipotent; unchanged when either letter's sign flips | **HOLDS:** [[−7, 6], [−6, 5]]; the failed cancellation lands on the sign times the cusp |
| **F2** | the balance points: S = L R⁻¹ L fixes i, S² = −I, S⁴ = I; L⁻¹R fixes ω, (L⁻¹R)³ = −I | **HOLDS** |
| **F3** | no forward word reaches them: every determinant-1 matrix with non-negative entries (entries ≤ 40) has trace 2 or ≥ 3 | **HOLDS:** never −I, never trace 0 or ±1 |
| **F4** | the mirror: diag(1, −1) sends L to L⁻¹ and R to R⁻¹, and τ to −τ̄ | **HOLDS** |
| **W1** | reading A (the inverse move acts), equal strength: returns to the identity saturate | **HOLDS:** a mean of 0.477 at T = 500 and at T = 4000 (600 walks, seed 101) |
| **W2** | reading B′ (the pull-back only undoes the last step): returns grow | **HOLDS:** 33.5 → 97.0 (seed 202), like √T |
| **W3** | the escape under A: (1/n) E log‖Xₙ‖ > 0 | **HOLDS:** 0.0992 (n = 1500, 600 walks, seed 303) |

## 2. The ruling and what it does

- **The pull-back acts on the records: GM5b adopted.** The inverse moves are legal, as a reading of PF1's cancelling
  chosen by the math, not a derivation. PF1's own form is two steps and their pull-backs (F1). Only this reading never
  settles at equal strength (W1 against W2). A pull-back that does not act could be seen by no computation.
- **FK4 answered: the sign is generated.** A full turn round a balance point negates the records (F2), and no forward
  word reaches them (F3). So the place where a hand can be registered on a fermion (B1479, B1481) is generated, not
  added.
- **GM5d and FK6 re-read.** Positivity is no longer a rule on states. Step and pull-back are mirror images (F4), so it
  becomes the choice of side, still CHOSEN, a selection.
- **The arrow is the escape.** It is a positive rate with no preference (W3, Furstenberg), not non-invertibility.
  B1083's "never a choice" survives, re-homed.
- **The arena recorded (P-178 N1).** SE1's trace-1 solution, the trefoil's order-6 move L⁻¹R, is reached by the moves
  only under GM5b (F2, F3). GM3 keeps it from being a thread. The root is the motion, the arena the space it moves in. A
  reading recorded, with the classical facts cited.
- **Nothing banked about the threads changes.** Every hyperbolic class keeps a forward representative (Series).

## 3. Re-graded (dated addenda, the computations kept)

- **B1482:** "positivity excludes" holds of the forward semigroup only; S1–S4 stand.
- **B1479:** "not yet generated" superseded; P1–P3 stand.
- **B1083:** the arrow re-homed to escape; the C and P bits stand.
- **Scope sentences:** B1640 (anticipated the ruling), B1454 (the root's uniqueness holds with and without
  positivity), B1422 (the a = b = −1 branch reachable).
- **The other 18** use "positivity" in other senses.
- *Added 2026-10-22 (P-274; the web seat's map §4.10).* Two items the list missed:
  - **The SM seat's W76** (θ̄ = 0 on every mirror-symmetric thread; its census verified on main, B1690).
  - **IDENTIFICATION_LEDGER I-18** (the Chern–Simons 2-torsion read as θ̄).
  - Both rest on the + sign. By T-SIGN, an amphichiral thread's Chern–Simons bit is its monodromy's sign: + threads sit
    at 0 and − threads at ¼ (the web seat's; HARVEST_LEDGER row 1141).
  - With GM5b adopted and FK4 answered, the − states are generated too, and I-18 reads their ¼ as θ̄ = π.
  - So θ̄ ∈ {0, π}, CP-conserving either way, and which value holds is the sign's choice. θ̄ = 0 holds given the + side,
    not as a consequence of the moves. The computations stand.

## 4. What it does not show

- Any value: 0 of 19. The price is unchanged, because GM5b is not among the root's four inputs and no identification
  row moves.
- Which side our reality is on. CP violation would read it (S_THE_PUSH_BACK §8.3c, an argument not yet computed).
- The pull-back's strength p: transience and escape hold for every p, and anything that depends on p is open.
- That the push-back picture is right. It stays firewalled (P-177, P-179). Only the move's legality is adopted.
- *Added 2027-01-01 (the web seat's A222, row 2804; B2153, section 7).* W1's seeded mean of returns, 0.477, is low. Counted exactly, the mean number of returns within 26 steps is 0.5455 already, and the chance ever to return is at least 0.353 and about 0.36. What W1 tests, that the returns stop growing, is untouched.

Files: `verification/the_pull_back_acts.py` (with `.json` and `_run.txt`); `adoption/amend.py` with
`received/GENESIS_v1_47_main.md`; `verification/regrade.py`; the lock `tests/test_b1662_the_pull_back_acts.py`.
