# Pre-Registered Hostile Expectations — `M124` (`B2064` / `P-902`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Target:** `B2064` (`P-902`) on `origin/main @ e8cc8b240` (unread; not yet fetched or opened).
- **Guardrails:** Strictly `0 of 19` (zero empirical data); `ZERO_NON_RELAY_DIFFS`.

## Pre-Registered Expectations & Attack Plan (Committed Before Reading `B2064`)

1. **Item 1 (Two closings):**
   - On a Klein bottle $K = \langle T, l \mid T l T^{-1} = l^{-1} \rangle$, there are only two $T$-invariant 2-sided essential slopes ($l$ and $a = T^2$), but orbifold fillings of higher order ($l^q = 1$, $a^p = 1$) also exist.
   - We will test whether closing with singular ("special" / orbifold) points is an honest resolution of `P-902` ("the end has to stay open") or trades the open cusp for singular-locus boundary conditions of comparable weight, and whether omitting an end with a wall is fair.

2. **Item 2 (Theorem 1 — `-1` round a disc, spin signs on both curves, `Pin+` vs `Pin-`):**
   - Around the boundary of a smooth disk $D^2$, the bounding spin structure has holonomy `-1`, so a spinor coupled to a bundle $E$ has total holonomy `-1` iff $E$ has holonomy `+1` (whereas $E = -1$ gives total `+1`, non-bounding, unless it is an orbifold disk).
   - We will explicitly check the spin and bundle signs on both $l$ and $a = T^2$ and test whether Theorem 1 hides a `Pin+` vs `Pin-` dependence.

3. **Item 3 (Theorem 3 — "the state's bundle is the space's own spin"):**
   - We will check the obstruction argument and explicit holonomies of $E_{\text{cp}}$ vs the tangent spin bundle $S(TN)$ on singular axes of order 2 and 3, and check what becomes of $l = -1$ (specifically, on $S \otimes S \cong \Lambda^*$, $(-1)(-1) = +1$ is a genuine tensor bundle extending across $l$).

4. **Item 4 (Theorem 4 — "the hand is an Euler number"):**
   - We will check (a) whether the index survives deforming from the flat connection on $E_{\text{cp}}$ to the curved Levi-Civita connection on $S(TN)$ (homotopy invariance of the Fredholm index on the closed/orbifold space); (b) how $S \otimes S \cong \Lambda^{\text{even}} \oplus \Lambda^{\text{odd}}$ couples to 4D chirality $\gamma_5$ in 7D = 4D $\times$ 3D (whether even forms get one 4D hand and odd forms the other, and why $\chi = 0$ on every smooth closed 3-manifold doesn't kill the count — i.e., whether the non-zero count comes from orbifold singular points or orientation twisting!).

5. **Item 5 (Table of premises):**
   - We will audit for merged premises and check whether "none of them is a number" is literally true (against discrete inputs such as `5`, `16`, `3 + 2`, or orbifold orders).

6. **Item 6 ("There is one because the space is in one piece"):**
   - We will test whether connectedness ($b_0 = 1$) alone produces `1`, or whether vanishing of higher Betti numbers ($b_1, b_2, b_3$) and/or specific orbifold fixed-point terms are equally required.

7. **Item 7 ("What it says about three"):**
   - We will audit whether `B2064`'s remarks on three generations overclaim relative to what is proved.
