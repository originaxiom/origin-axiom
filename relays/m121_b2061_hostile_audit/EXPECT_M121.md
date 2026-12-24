# Pre-Registered Hostile Expectations — `M121` (`B2061` / `P-900`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Target:** `B2061` (`P-900`) on `origin/main @ 9f2d163c7` (unread; not yet fetched or opened).
- **Guardrails:** Strictly `0 of 19` (zero empirical data); `ZERO_NON_RELAY_DIFFS`.

## Pre-Registered Expectations & Attack Plan (Committed Before Reading `B2061`)

1. **Item 1 (One homomorphism over all unturned runs):**
   - A single homomorphism $\phi: \Gamma_{\text{unt}} \to U(1)$ factors through $H_1(\Sigma_{\text{unt}}, \mathbb{Z}) \cong \mathbb{Z}^3$ (for $\Sigma_{\text{unt}} = \mathbb{R}P^2 \setminus \{3\text{ pts}\}$).
   - Imposing a single homomorphism forces $\phi(g^k) = k\,\phi(g)$ for every run $g$, which simultaneously creates the forcing of 3 on $F^3$ (if $F$ acts on the phase) and the wall on $F^9 = (F^3)^3$.
   - We will test whether this premise is fairly stated or smuggles in the answer, and explicitly identify what is lost if each run carries its own phase as in `B2058`.

2. **Item 2 ("The tick keeps the matter" vs every move):**
   - We will compute the invariants of $H_1(\Sigma_{\text{unt}}, \mathbb{Z})$ under all of $S_4$ vs under $\langle F \rangle \cong \mathbb{Z}_3 \subset S_4$, checking whether $S_4$-invariance really kills everything and whether restricting to $\langle F \rangle$ alone is an honest premise (the single-tick act $F = LP$) or a disguised way to pick order 3 (one of 4 conjugate $\mathbb{Z}_3$ subgroups in $S_4$).

3. **Item 3 ("Consistent on the space of three ticks" and nowhere else — title vs §5):**
   - We will test the exact set of unturned runs (including higher odd powers $F^{3k}$ and general words in $\Gamma_{\text{unt}}$) where a consistent generation survives vs fails, and audit whether `B2061`'s title accurately reflects how narrow the claim is.

4. **Item 4 ("Three copies are three generations"):**
   - We will check whether this dictionary identification is explicitly named and priced (as `I-31` was in `B2058`), and check what is alike vs unlike among the three copies (in particular, whether adding the `3 + 2` fibre parity $P^{\chi_a}$ breaks the $\mathbb{Z}_3$ ring into `1 + 2` on $(Q, L)$, and whether the three copies have distinct phases or distinct fibre characters).

5. **Item 5 (Section 6: a half for each line — closing 3 punctures with phase `-1`):**
   - We will audit the closing-the-punctures argument with zero trust (even though it matches our own `M120` note!): specifically checking (a) whether capping three anti-periodic (`-1`) cusps gives exact $\eta = \pm 1/2$ or only $\pm 1/2 \pmod{2\mathbb{Z}}$ (spectral flow of zero modes along the deformation from cusped hyperbolic $\Sigma_{\text{unt}}$ to round $\mathbb{R}P^2$!), and (b) whether the continuous-spectrum / scattering phase at the three cusps vanishes identically at $E = 0$ because $-1 \neq +1$ gaps the cusps.

6. **Item 6 (Section 4's small fact: whole once and never whole three times over):**
   - We will verify the exact interval arithmetic: the consistent set $C = (1/6, 1/4) \cup (3/4, 5/6)$ satisfies $3C \pmod 1 = (1/2, 3/4) \cup (1/4, 1/2)$, which is completely disjoint from $C$ ($3C \cap C = \emptyset$).
   - We will check whether this single fact is genuinely the one reason for *both* the forcing of 3 *and* the wall, or whether other obstructions (such as non-abelian/commutator relations or higher odd powers $k = 5, 7, 11$) also intervene.
