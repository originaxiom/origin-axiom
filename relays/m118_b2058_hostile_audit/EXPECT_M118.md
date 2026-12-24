# Pre-Registered Hostile Expectations — `M118` (`B2058` / `P-896`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Target:** `B2058` (`P-896`) on `origin/main @ b935cb6d2` (unread; not yet fetched or opened).
- **Guardrails:** Strictly `0 of 19` (zero empirical data); `ZERO_NON_RELAY_DIFFS`.

## Pre-Registered Expectations & Attack Plan (Committed Before Reading `B2058`)

1. **Item 1 — Completeness of "What is put in" & hidden inputs:**
   - With `T` in the center of `SU(5)` ($V_T = e^{2\pi i/5} I_5$), `T` leaves `SU(5)` unbroken; breaking `SU(5) -> SU(3) x SU(2) x U(1)` requires a discrete `3 + 2` parity holonomy $P_Y = \operatorname{diag}(+1,+1,+1,-1,-1) \in SU(5)$ on the fibre.
   - **Expected hidden / uncounted inputs to check:**
     - (a) Choosing the `3 + 2` conjugacy class of order-2 elements in `SU(5)` over the other two flat choices (`4 + 1` and trivial `5 + 0`), unless forced by the level-5 Weil representation.
     - (b) Choosing which monodromy-invariant $\mathbb{Z}_2$ character in $H^1(\Sigma_1, \mathbb{Z}_2)^\psi$ (or $H^1(N, \mathbb{Z}_2)$) carries $P_Y$ — and verifying whether *every* unturned run actually admits a non-trivial $\psi$-invariant $\mathbb{Z}_2$ fibre character!
     - (c) Whether `B2058` silently imports `B2057`'s unproved cusp-energy selection of `1/5`, `B2056`'s 7D symplectic-Majorana condition, `Pin+`, 7D product operator, and inner lift of `T`.

2. **Item 2 — Does the 7D symplectic-Majorana reality condition survive the fibre parity, especially on `Q` and `L`?**
   - $P_Y = \operatorname{diag}(+1,+1,+1,-1,-1)$ is real ($P_Y^* = P_Y$), acting as $-1$ on $Q, Q^c, L, L^c$ and $+1$ on $u, u^c, d, d^c, e, e^c, \nu$.
   - We will explicitly construct the 7D charge conjugation operator $\mathcal{C}_7$ and the fibre parity $\chi_F \otimes P_Y$ on $E_{\text{cp}} \otimes \Lambda^*(\mathbb{C}^5)$, checking:
     - Whether $\mathcal{C}_7$ commutes with $\chi_F \otimes P_Y$ on $Q$ and $L$ (expected: yes if $\chi_F$ is a real $\mathbb{Z}_2$ character, since $\overline{\chi_F} = \chi_F$ and Hodge-star conjugation preserves the $P_Y$-eigenvalue $-1$);
     - Whether $E_{\text{cp}} \otimes \chi_F$ remains pseudoreal ($\nu_2 = -1$) and whether `T` still commutes with $\chi_F \otimes P_Y$ and preserves the $\mathcal{C}_7$-invariant subspace on `Q` and `L` without hitting a wall or flipping the hand!

3. **Item 3 — 7D anomalies (bulk, cusp, fibre):**
   - Perturbative 7D local gauge/gravitational anomalies vanish identically (odd dimension), and 4D zero-mode anomalies cancel for one complete generation ($\overline{\mathbf{5}} \oplus \mathbf{10}$, including Witten $SU(2)$: $3 + 1 = 4$ doublets, even).
   - We will check what is **left over** in 7D:
     - (a) 7D parity / global (Dai–Freed / $\eta$-invariant) anomalies for a single symplectic-Majorana fermion in a pseudoreal representation on a non-orientable $\mathrm{Pin}^+$ 3-manifold;
     - (b) Cusp/boundary anomaly inflow and whether the gapless $\nu$ on the wall or the parity-twisted fibre ($Q, L$ vs $u, d, e$) creates an uncancelled boundary/inflow or discrete $\mathrm{Pin}^+$ anomaly;
     - (c) Whether the 7D `SU(5)` Chern–Simons / parity anomaly requires cancellation when `SU(5)` is broken by the fibre parity.

4. **Item 4 — Section 5 ("three for each piece if the generations sit on the triplet, 'the three being put in'"):**
   - We will test whether tensoring with the triplet actually multiplies **every** piece's net hand by `3` (which requires `T` to act with trace `+3` on the triplet, or the triplet to be a trivial 3-copy multiplicity!), whether the triplet is real ($\nu_2 = +1$, preserving the 7D symplectic-Majorana condition) or complex/pseudoreal, and whether putting generations on a non-trivial triplet introduces wall crossings, vector-like pairs, or hidden assumptions beyond simply "putting in 3".
