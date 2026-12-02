# Card AX-L1 — `B2009`'s Exceptions Across All 18 Predicted `(a)` Orbits in `"5832 leaf 0"` at `mod 243` (`2026-12-02`)

Seat: `agy-exp` (`fam3-v1-high-02`), answering `main` `M72` (`P-887`; data-free; expectations committed first at `e34e42c31`; no claim card; `0 of 19`).

## 1. Pre-Registration Check

- **Committed before run (`e34e42c31`):** `relays/ax_l1_mod243_exceptions/EXPECTATIONS.md` (`3,553` bytes, SHA-256 `8e012659d0e646a6bab29c80455c0915ee92f1c98f44a21e81615e4784d34ed5`), verified unchanged at the start of `ax_l1_mod243_characters.py`.
- **Outcome against `E1`–`E4`:** All four pre-registered predictions (`E1`, `E2`, `E3`, `E4`) held across **`18 / 18`** orbits (`0` discrepancies).

## 2. Census of `"5832 leaf 0"` at `mod 243` (`E1`)

Across all `1,971` `(L, R, L^-1, R^-1)`-orbits on $(\mathbb{Z}/243\mathbb{Z})^3$:
- Exactly **`27` orbits** have `5,832` points and leaf $k = x^2 + y^2 + z^2 - x y z \equiv 0 \pmod{27}$ (`B2025`'s group `"5832 leaf 0"`), coinciding on every one with a single $\langle C, \sigma \rangle$-orbit:
  - **`9` orbits** (`3` each on leaves $k \in \{27, 108, 189\} \pmod{243}$, i.e. $k \equiv 27 \pmod{81}$) have `C` fixing `0` points and stabilizer defect subgroup of order `1`.
  - **`18` orbits** (`3` each on leaves $k \in \{0, 54, 81, 135, 162, 216\} \pmod{243}$, i.e. $k \in \{0, 54\} \pmod{81}$) have `C` fixing `3` points and stabilizer defect subgroup of order `3`.

## 3. GAP Character-Table Results Across All 18 Orbits (`E2`, `E3`)

Script: `relays/ax_l1_mod243_exceptions/ax_l1_mod243_characters.py` (`libgap` `CharacterTable(G)`, identical to `B2009`'s `verification/characters.py`; full log in `ax_l1_mod243_characters_run.txt` and structured output in `ax_l1_mod243_results.json`).

On **every single one of the `18` orbits**:
- **Group and stabilizer orders:** $|G| = 52,488$ and $|S| = 9$, with $S$ elementary abelian of exponent `3` ($S \cong C_3 \times C_3$), $\rho$ ($C \mapsto \zeta_3, \sigma \mapsto -1$) factoring as a linear character of $G$, and `#Irr(G) = 399`.
- **Irreducibles with $m \neq m'$ (`m = <chi|_S, 1_S>`, `m' = <chi|_S, psi>`, `dim_0 = (chi(1) + chi(C) + chi(C^2))/3`):**
  Every one of the `18` orbits has **exact `B2009`'s six exceptions** (`6` irreducibles out of `399`):
  1. `degree 1, m = 1, m' = 0, dim_0 = 1` (`trivial character`),
  2. `degree 1, m = 1, m' = 0, dim_0 = 1` (`rho^3`),
  3. `degree 1, m = 0, m' = 1, dim_0 = 0` (`rho`),
  4. `degree 1, m = 0, m' = 1, dim_0 = 0` (`fourth linear character`),
  5. `degree 2, m = 1, m' = 0, dim_0 = 1` (`2-dimensional irreducible`),
  6. `degree 2, m = 0, m' = 1, dim_0 = 0` (`rho-twisted 2-dimensional irreducible`),
  giving `3` exceptions with a non-zero $C$-neutral subspace, $\sum \chi(1)(m - m') = 0$, and weighted neutral count $\sum (m - m') \dim_0 = 3$ on all `18 / 18` orbits.

| `#` | Lex-Min Seed | Leaf `k mod 243` | `k mod 81` | `\|G\|` | `\|S\|` (`exp`) | `#Irr` | Exceptions `(deg, m, m', dim_0)` | Weighted Neutral Sum |
| ---: | :--- | ---: | ---: | ---: | :--- | ---: | :--- | ---: |
| 1 | `(3, 3, 3)` | `0` | `0` | `52,488` | `9` (`3`) | `399` | `[(1,1,0,1), (1,1,0,1), (1,0,1,0), (1,0,1,0), (2,1,0,1), (2,0,1,0)]` | `3` |
| 2 | `(3, 3, 84)` | `0` | `0` | `52,488` | `9` (`3`) | `399` | `[(1,1,0,1), (1,1,0,1), (1,0,1,0), (1,0,1,0), (2,1,0,1), (2,0,1,0)]` | `3` |
| 3 | `(3, 3, 87)` | `0` | `0` | `52,488` | `9` (`3`) | `399` | `[(1,1,0,1), (1,1,0,1), (1,0,1,0), (1,0,1,0), (2,1,0,1), (2,0,1,0)]` | `3` |
| 4 | `(3, 3, 12)` | `54` | `54` | `52,488` | `9` (`3`) | `399` | `[(1,1,0,1), (1,1,0,1), (1,0,1,0), (1,0,1,0), (2,1,0,1), (2,0,1,0)]` | `3` |
| 5 | `(3, 3, 78)` | `54` | `54` | `52,488` | `9` (`3`) | `399` | `[(1,1,0,1), (1,1,0,1), (1,0,1,0), (1,0,1,0), (2,1,0,1), (2,0,1,0)]` | `3` |
| 6 | `(3, 3, 93)` | `54` | `54` | `52,488` | `9` (`3`) | `399` | `[(1,1,0,1), (1,1,0,1), (1,0,1,0), (1,0,1,0), (2,1,0,1), (2,0,1,0)]` | `3` |
| 7 | `(3, 3, 33)` | `81` | `0` | `52,488` | `9` (`3`) | `399` | `[(1,1,0,1), (1,1,0,1), (1,0,1,0), (1,0,1,0), (2,1,0,1), (2,0,1,0)]` | `3` |
| 8 | `(3, 3, 57)` | `81` | `0` | `52,488` | `9` (`3`) | `399` | `[(1,1,0,1), (1,1,0,1), (1,0,1,0), (1,0,1,0), (2,1,0,1), (2,0,1,0)]` | `3` |
| 9 | `(3, 3, 114)` | `81` | `0` | `52,488` | `9` (`3`) | `399` | `[(1,1,0,1), (1,1,0,1), (1,0,1,0), (1,0,1,0), (2,1,0,1), (2,0,1,0)]` | `3` |
| 10 | `(3, 3, 24)` | `135` | `54` | `52,488` | `9` (`3`) | `399` | `[(1,1,0,1), (1,1,0,1), (1,0,1,0), (1,0,1,0), (2,1,0,1), (2,0,1,0)]` | `3` |
| 11 | `(3, 3, 66)` | `135` | `54` | `52,488` | `9` (`3`) | `399` | `[(1,1,0,1), (1,1,0,1), (1,0,1,0), (1,0,1,0), (2,1,0,1), (2,0,1,0)]` | `3` |
| 12 | `(3, 3, 105)` | `135` | `54` | `52,488` | `9` (`3`) | `399` | `[(1,1,0,1), (1,1,0,1), (1,0,1,0), (1,0,1,0), (2,1,0,1), (2,0,1,0)]` | `3` |
| 13 | `(3, 3, 30)` | `162` | `0` | `52,488` | `9` (`3`) | `399` | `[(1,1,0,1), (1,1,0,1), (1,0,1,0), (1,0,1,0), (2,1,0,1), (2,0,1,0)]` | `3` |
| 14 | `(3, 3, 60)` | `162` | `0` | `52,488` | `9` (`3`) | `399` | `[(1,1,0,1), (1,1,0,1), (1,0,1,0), (1,0,1,0), (2,1,0,1), (2,0,1,0)]` | `3` |
| 15 | `(3, 3, 111)` | `162` | `0` | `52,488` | `9` (`3`) | `399` | `[(1,1,0,1), (1,1,0,1), (1,0,1,0), (1,0,1,0), (2,1,0,1), (2,0,1,0)]` | `3` |
| 16 | `(3, 3, 39)` | `216` | `54` | `52,488` | `9` (`3`) | `399` | `[(1,1,0,1), (1,1,0,1), (1,0,1,0), (1,0,1,0), (2,1,0,1), (2,0,1,0)]` | `3` |
| 17 | `(3, 3, 51)` | `216` | `54` | `52,488` | `9` (`3`) | `399` | `[(1,1,0,1), (1,1,0,1), (1,0,1,0), (1,0,1,0), (2,1,0,1), (2,0,1,0)]` | `3` |
| 18 | `(3, 3, 120)` | `216` | `54` | `52,488` | `9` (`3`) | `399` | `[(1,1,0,1), (1,1,0,1), (1,0,1,0), (1,0,1,0), (2,1,0,1), (2,0,1,0)]` | `3` |

## 4. Direct Answers to `M72`'s Two Questions (`E3`, `E4`)

1. **Are they `B2009`'s six on all 18?**
   **Yes (`18 / 18`).** Every one of the `18` orbits has `B2009`'s exact six exceptions (`degrees 1, 1, 1, 1, 2, 2` with `3` carrying a `1`-dimensional $C$-neutral line and `0` with $m' > m$ carrying a $C$-neutral line). By `B2009`'s derivation, category `(a)` halving holds **algebraically and exactly** across all `18` orbits in `"5832 leaf 0"` at `mod 243`.

2. **Does `|S| = 9` at `mod 243`, against `3` at `mod 27` and `mod 81`, change the pattern?**
   **No — it leaves the exception pattern completely unchanged, for a clean structural reason.**
   On all `18` orbits, choosing a $C$-fixed point $p_{\text{cf}}$ gives an elementary-abelian stabilizer $S_{\text{cf}} \cong C_3 \times C_3$ of order `9` and exponent `3` containing $C$, with kernel $K_\psi = \ker(\rho|_{S_{\text{cf}}})$ of order `3`, so $S_{\text{cf}} = K_\psi \times \langle C \rangle$ (`verified C in Stab_cfix and |ker(psi)| = 3 on all 18/18`). Averaging $1 - \overline{\psi}$ over $S_{\text{cf}}$ factors through the $K_\psi$-fixed projector $P_{K_\psi} = \frac{1}{3}\sum_{k \in K_\psi} \pi_\chi(k)$:

   $$m(\chi) - m'(\chi) = \frac{1}{9} \sum_{j=0}^{2} (1 - \zeta_3^{-j}) \sum_{k \in K_\psi} \chi(k C^j) = \frac{1}{3} \sum_{j=0}^{2} (1 - \zeta_3^{-j}) \operatorname{Tr}_{V_\chi^{K_\psi}}\!\big(\pi_\chi(C^j)\big)$$

   Every irreducible character with $V_\chi^{K_\psi} = 0$ therefore satisfies $m(\chi) = m'(\chi)$ identically, while on irreducibles with $V_\chi^{K_\psi} \neq 0$ the stabilizer quotient $S_{\text{cf}} / K_\psi \cong \langle C \rangle$ has order `3` just as at `mod 27` and `mod 81`, leaving only the same six small representations unpaired.

0 of 19.
