# Pre-Registered Hostile Expectations — `M130` (`THE_HALF_TURN.md`, `P-904` + `P-910`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Target:** `sm/banking @ f03eeada3:relays/sm_thoughts_2026-12-24/THE_HALF_TURN.md` (unread; not yet fetched or opened).
- **Guardrails:** Strictly `0 of 19` (zero empirical data); `P-905` untouched; `ZERO_NON_RELAY_DIFFS`.

## Pre-Registered Expectations & Attack Plan (Committed Before Reading `THE_HALF_TURN.md`)

1. **Item 1 (Reading a closed run up to the half-turn $-I$):**
   - Although $-I \in \mathrm{SL}(2, \mathbb{Z})$ acts trivially on $\mathrm{PGL}(2, \mathbb{Z})$ and preserves the $Q_8$ character, on the punctured torus $\Sigma_1$ it is the hyperelliptic involution $(a, b) \mapsto (a^{-1}, b^{-1})$ (with 3 interior fixed points on $T^2 \setminus \{0\}$).
   - Replacing $\psi$ by $-\psi$ generally changes the 3-manifold $N_\psi$ (e.g. `m004` vs `m003` for even runs) and flips the sign of $\operatorname{tr}(\psi)$ — we will check explicitly on odd-swap runs whether $N_{-H}$ is homeomorphic to $N_H$ or a different closed space, and whether quotienting by $-I$ creates new orbifold fixed loci!

2. **Item 2 (Does $-I$, with 4 swaps, have the same sign on both halves of $\Lambda^*(\mathbb{C}^5)$? Is `main` right?):**
   - Since each swap carries $i M$ ($M = +1$ on `16`, $-1$ on `16bar`) and `L, R` carry no $M$, any product with **4** swaps carries $(i M)^4 = +I_{32}$ — the **exact same sign** on both halves of $\Lambda^*(\mathbb{C}^5)$!
   - Thus we expect `main` to be **right**: giving $-I$ an opposite sign (or a split sign) on the two halves asks for an extra sign choice not given by the moves. We will check explicitly against §3 of `THE_HALF_TURN.md`.

3. **Item 3 (§4 — "if matter says which of the three it belongs to" vs "matter carries a direction"):**
   - We will test whether this is mathematically equivalent to "matter carries a direction" ($TN^3 = \chi_x \oplus \chi_y \oplus \chi_z$, or the 3 interior fixed points of $-I$ on $T^2 \setminus \{0\}$) — i.e., renaming the 3-copy / triplet premise rather than reducing it.

4. **Item 4 (Beyond 4D anomalies along the three lines):**
   - We will check 7D symplectic-Majorana $\mathcal{C}_7$ survival under the half-turn $-I$, 7D $\mathrm{Pin}^+$ / $\mathbb{Z}_4$ / discrete global anomalies, and any orbifold fixed-point / localized-mode obstructions created by $-I$ on the fibre or closed space.
