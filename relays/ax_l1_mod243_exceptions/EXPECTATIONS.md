# Card AX-L1 — Pre-Registered Expectations Before the Mod-243 GAP Run (2026-12-02)

Seat: `agy-exp` (`fam3-v1-high-02`), answering `main` `M72` (`card AX-L1`, data-free, no claim card, `0 of 19`).
Written and committed **before** running any character-table or stabilizer calculation across the `18` `mod 243` orbits.

## Setup (from `B2009` and `B2025` only)

On $(\mathbb{Z}/243\mathbb{Z})^3$, each orbit $\mathcal{O}$ under the Markoff moves carries the permutations
$C(x, y, z) = (y, z, x)$ and $\sigma(x, y, z) = (y, x, x y - z \bmod 243)$, generating $G = \langle C, \sigma \rangle \le \mathrm{Sym}(\mathcal{O})$
with point stabilizer $S = \mathrm{Stab}_G(p_0)$ ($|G| = |\mathcal{O}| \cdot |S|$). When the order-6 assignment
$\rho(C) = \zeta_3 = e^{2\pi i / 3}$, $\rho(\sigma) = -1$ extends to a linear character $\rho: G \to \mathbb{C}^\times$ with restriction $\psi = \rho|_S$,
`B2009` shows that for each $\chi \in \mathrm{Irr}(G)$ the neutral and charge-2 walk blocks match at half scale except where
$m(\chi) = \langle \chi|_S, 1_S \rangle_S$ differs from $m'(\chi) = \langle \chi|_S, \psi \rangle_S$, with $C$-neutral dimension
$\dim_0(\chi) = (\chi(1) + \chi(C) + \chi(C^2)) / 3$.

## Pre-Registered Predictions (`E1`–`E4`)

- **`E1` (Census of the 18 target orbits at `mod 243`):**
  Among the `5,832`-point orbits on $(\mathbb{Z}/243\mathbb{Z})^3$ with leaf $k = x^2 + y^2 + z^2 - x y z \equiv 0 \pmod{27}$
  (`B2025`'s group `"5832 leaf 0"`), there are `27` orbits in total (`3` lifts over each of the `9` `648`-point `mod 81` orbits on
  $3 \cdot ((\mathbb{Z}/27\mathbb{Z})^\times)^3$): `9` with $k \equiv 27 \pmod{81}$ where $C$ fixes `0` points and $|\psi(S)| = 1$, and
  **`18` orbits** (`3` on each of the `6` leaves $k \in \{0, 54, 81, 135, 162, 216\} \pmod{243}$) where $C$ fixes `3` points and
  $\psi(S)$ has order `3`.

- **`E2` (`|G|`, `|S|`, and factoring of $\rho$ across all 18 orbits):**
  On all `18` target orbits, $\rho$ factors through $G = \langle C, \sigma \rangle$, with **$|G| = 52,488$** and **$|S| = 9$**
  (`399` irreducible characters on each of the `18` orbits).

- **`E3` (Exceptions $m \neq m'$ and $C$-neutral dimensions across all 18 orbits):**
  On **all `18` orbits**, the irreducibles with $m \neq m'$ are **exact `B2009`'s six exceptions** (`degrees 1, 1, 1, 1, 2, 2`),
  sorted as `(degree, m, m', dim_0)`:
  - `(1, 0, 1, 0)` twice (`including \rho`),
  - `(1, 1, 0, 1)` twice (`the trivial character and \rho^3`),
  - `(2, 0, 1, 0)` once,
  - `(2, 1, 0, 1)` once,
  so `3` exceptions carry a `1`-dimensional $C$-neutral subspace (`weighted count \sum (m - m') \dim_0 = 3`, and $\sum \chi(1)(m - m') = 0$),
  and `0` exceptions with $m' > m$ carry a non-zero $C$-neutral subspace — deriving category `(a)` halving across all `18` orbits.

- **`E4` (Answer on `|S| = 9` at `mod 243` vs `|S| = 3` at `mod 27` and `mod 81`):**
  Because $|S| = 9 = 3^2$ is abelian and $|\psi(S)| = 3$, the kernel $K_S = \ker(\psi|_S)$ has order `3` and $S = K_S \times \langle C \rangle$
  (if $p_0$ is chosen among the `3` $C$-fixed points, or conjugate to such a subgroup in $G$). Consequently, for any $\chi \in \mathrm{Irr}(G)$,
  $m(\chi) - m'(\chi) = \langle \chi|_S, 1_S - \psi \rangle_S$ vanishes identically whenever the $K_S$-fixed subspace $V_\chi^{K_S}$ is zero.
  Enlarging $|S|$ from `3` (`mod 27, 81`) to `9` (`mod 243`) multiplies $|G| = |\mathcal{O}| \cdot |S|$ by an extra factor of `3` beyond the
  $9\times$ orbit growth (`1,944 -> 52,488`), **without** changing the pattern of six exceptions.
