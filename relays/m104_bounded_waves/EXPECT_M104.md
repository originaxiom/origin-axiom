# EXPECT_M104 — Pre-Registered Expectations for Blind Card M104 (Four Bounded Level-4 Waves)

**Seat:** `agy-002` (`agy-002/verify`, strictly `0 of 19`, `ZERO_NON_RELAY_DIFFS`)  
**Card:** `M104` (`origin/main` @ `ac2dc2ab0`, P-889; sealed `main` answer SHA-256 `370dca01af5a7f67fd7df3bf6f4ca2cf884f62577d977be294430ea21b1a9179`)  
**Blindness & Provenance Declaration:**
- Prior to `M104`, our `M103` hostile audit of `B2042` (`fde97261a`) inspected `B2041`'s `digits_2pp_15.json` and `B2042`'s `digits_2p_18.json`, `digits_pair_3_13.json`, observing that in the bundle-invariant norm `||V @ c(kappa)||^2`, the weights collapse to exact small integers and `part 1` phase-stripped amplitudes take integer values `{0, +-1, +-3, +-5, +-7, +-8}`.
- **Zero** `main` pages, audits, or commits newer than `M104` (`ac2dc2ab0`) have been or will be opened until `M104` is pushed.
- All coefficients analyzed in `M104` will be computed **independently from scratch using our own solver** (`relays/a2_w1_dirac_derivations/a2_w1_b2041.py`), upgraded to an **orthonormal** cusp eigenbasis `V` (`||V^H V - I|| < 1e-13`) and pushed to higher cutoff `cut` and two heights `(Y1, Y2)`.

---

## 1. Independent Solver Targets

Compute the cusp Fourier coefficients $c(\kappa) \in \mathbb{C}^r$ (for $\kappa = k / (\pi/3) = x + y\sqrt{-3}$, with $2\kappa \in \mathbb{Z}[\sqrt{-3}] \subset \mathbb{Z}[\omega]$) of the four bounded level-4 Dirac zero modes:
1. **`2'' x no. 15`** (rank `10`, 1 zero mode) — matching our `A2-W1` bundle `(2'', 5D)` with `sign(-1) = -1` and matching `(tr(a), tr(ab))`.
2. **`2' x no. 18`** (rank `10`, 1 zero mode) — its complex conjugate bundle.
3. **`3 x no. 13`** (rank `15`, 2 zero modes) — the family triplet pair.

For each bundle:
- Verify orthonormal cusp basis `||V^H V - I|| < 1e-13`.
- Certify coefficients at **two distinct heights** `(Y1, Y2)` and report every certified frequency where relative height-to-height agreement is `< 1e-3` (and track tighter `< 1e-5` core set).
- Verify out-of-sample automorphy under the figure-eight generators `(a, b_0)` on fresh points.

---

## 2. Pre-Registered Hypotheses & Tests (From Coefficients Alone)

From the independently computed coefficients $c(\kappa)$ alone, we will extract:
- The basis-invariant per-frequency norm $W(\kappa) = \|c(\kappa)\|^2 / \|c(\kappa_0)\|^2$ (exact in an orthonormal bundle basis).
- The phase-stripped amplitude $A(\kappa) = c_j(\kappa) e^{+i \arg(\kappa)/2}$ on each 1D cusp-character component (and canonical basis for 2D/4D cusp blocks).
- The scaling with $|\kappa|$ (`c_digits` vs physical `c_wave = c_digits / |\kappa|^{1/2}`).

We will systematically test the following mathematical laws:
1. **Exact multiplicativity & Hecke recurrence:** Does $A(\alpha \beta) = A(\alpha) A(\beta)$ hold for coprime $\alpha, \beta \in \mathcal{O}_K$ (up to characters mod $2^a 3^b$), and what is the recurrence relating $A(\pi^2), A(\pi^3)$ to $A(\pi)$ at split primes $p \equiv 1 \pmod 3$ and inert primes $p \equiv 2 \pmod 3$?
2. **Prime-square vs squarefree split (`1, 1, 3, 5, -7, 7` vs `8`):** Test whether the `part 1` square values `A(\lambda^2)` obey a Shimura-lift / Waldspurger-type Hecke relation $a_{\pi}$ of a weight-2 form, a symmetric power, a divisor/representation count, OR a theta / metaplectic / Gauss-sum / binary-or-ternary quadratic-form law.
3. **Congruence / Artin / Galois-representation law:** Test whether the jumps (`1` vs `3` at `127, 163, 211, 223, 283, 487, 499`; `0` vs `8` at `193, 601, 769` vs `313, 433, 577, 673`) are governed by Frobenius classes in a finite Galois extension of $K$ unramified outside $\{2, 3\}$ (e.g. $A_4, S_4, 2T, 2O$, cubic/quartic/octahedral fields) OR by an elliptic curve / abelian variety / Bianchi modular form / half-integral-weight form over $K$ of level $2^a 3^b$.
4. **Relationship across the four waves:** Test whether `2'' x 15`, `2' x 18`, and the `3 x 13` pair share the same underlying arithmetic object (e.g., twists, Galois conjugates, or different components/lifts of one object).

---

## 3. Decision & Disagreement Criteria

- **Confirmed Law:** An explicit closed formula or arithmetic rule (e.g. Hecke eigenvalue / Shimura-Waldspurger / theta / representation count / Artin trace) that predicts **out-of-sample** high-norm coefficients (both magnitude and phase/sign or invariant norm) beyond the low-norm discovery range to `< 1e-3` relative error, and names the exact mathematical object it points to.
- **No Law:** If no candidate law reproduces the certified high-norm coefficients out of sample without ad-hoc exceptions, we will report **`No law`** plainly and present the raw certified coefficient tables.
