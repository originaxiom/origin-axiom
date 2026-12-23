# Pre-Registration — Card `A2-V2` Exact `3`-Adic Markoff Covering & Automorphism Theorem (`EXPECT_A2_V2_THEOREM.md`)

- **Seat / Directive:** `agy-002` (`P-885`), Pure Mathematical Follow-Up to `M99` / `A2-V2` (`0 of 19`, data-free).
- **Two-Room Separation (Guardrail #7):** This pre-registration is committed **before** creating or running `a2_v2_theorem_decisive.py`.
- **Standard-library only:** Exact integer arithmetic (`zero` floats, `zero` third-party packages).

---

## Theorem Claims to Verify Constructively

For any modulus $N = 3^m$ ($m \ge 2$) and the six Markoff moves `L, R, L^{-1}, R^{-1}, X, X^{-1}` on $(\mathbb{Z}/3^m\mathbb{Z})^3$ preserving $k(x_1, x_2, x_3) = x_1^2 + x_2^2 + x_3^2 - x_1 x_2 x_3 \pmod{3^m}$:

1. **Universal $p$-Derivation Automorphism $\Phi_c$:**
   Define $\delta_3(x) := \frac{x - x^3}{3} \bmod 3 \in \{0, 1, 2\}$ and $\Phi_c(x_1, x_2, x_3) := (x_i + c\cdot 3^{m-1}\delta_3(x_i))_{i=1}^3 \pmod{3^m}$ ($c \in \{0, 1, 2\}$).
   - **Claim 1a (Exact Domain):** Exhaustively across **all** $3^{3m}$ triples at $N = 9, 27, 81$ (and sampled $N = 243$), $\Phi_c$ commutes with all six moves identically (`0` errors) on (i) **all** triples with $k \equiv 2 \pmod 3$, (ii) **all** two-zeros triples (two coordinates $0 \pmod 3$, one $\not\equiv 0 \pmod 3$, a subset of $k \equiv 1 \pmod 3$), and (iii) **all** $k \equiv 0 \pmod 3$ triples (where $\Delta k = 0$), while failing on non-two-zeros $k \equiv 1 \pmod 3$ triples (where $x_1 x_2 x_3 (x_i x_j - x_k) \not\equiv 0 \pmod 3$).
   - **Claim 1b (Exact Leaf Shift & Obstruction):** On both admissible loci (i) and (ii), $\Phi_c$ shifts the leaf strictly by
     $$\Delta k(\Phi_c) \equiv c \cdot 3^{m-1} \cdot \left(\frac{k - (k \bmod 3)}{3} \bmod 3\right) \pmod{3^m}.$$
     Hence $\Phi_c$ generates transitive cross-leaf move-preserving bijections across $[r, r + 3^{m-1}, r + 2\cdot 3^{m-1}]$ for all $k \equiv 5, 8 \pmod 9$ (including `N=27` `1296` and all `6` `N=81` `11664` classes), while stabilizing every leaf with $k \equiv 1, 2 \pmod 9$ ($\Delta k = 0$) — obstructing `Phi_c`-equivalence across leaves on `N=81` `10368` ($k \equiv 2 \pmod 9$).

2. **Two-Zeros Split Automorphism $\tau_c$ ($k \equiv 1 \pmod 3$):**
   Let $\chi_3(x) \in \{0, +1, -1\}$ be the mod-$3$ Legendre symbol and $\tau_c(x_1, x_2, x_3) := (x_i + c\cdot 3^{m-1}\chi_3(x_i))_{i=1}^3 \pmod{3^m}$.
   - **Claim 2:** Exhaustively on every two-zeros triple at $N = 9, 27, 81$ (and sampled $N = 243$), $\tau_c$ commutes identically with all six moves (`0` errors) and shifts the leaf unconditionally by $\Delta k(\tau_c) \equiv 2c \cdot 3^{m-1} \pmod{3^m}$ — identifying all `[r, r + 27, r + 54]` orbits of size `3888` at $N = 81$ (including $k \equiv 1 \pmod 9$).

3. **Linearized $16$-Orbit Tower (`O_{16}` Scaling Law):**
   Let $O_{16} \subset \{-1, 0, 1\}^3$ be the closed integral `16`-element orbit of `(0, 1, 1)` on $k = 2$, and let $r = \lceil m / 2 \rceil$ ($3^{2r} \equiv 0 \pmod{3^m}$).
   - **Claim 3a:** For every $u \in (\mathbb{Z}/3^{m-r}\mathbb{Z})^*$, the fiber scaling $(U_i + 3^r T_i) \mapsto (U_i + 3^r (u T_i)) \pmod{3^m}$ (`U in O_{16}`) commutes with all six moves and shifts $k = 2 + 3^r d \mapsto 2 + 3^r (u d) \pmod{3^m}$, forming ONE move-isomorphic orbit class of cardinality $16 \cdot 3^{2(m-r)}$ across all $2\cdot 3^{m-r-1}$ leaves $2 + 3^r (\mathbb{Z}/3^{m-r}\mathbb{Z})^*$:
     - `m=3, r=2` (`N=27`): `2` leaves `[11, 20]`, size `144`;
     - `m=4, r=2` (`N=81`): `6` leaves `[11, 20, 38, 47, 65, 74]`, size `1296`;
     - `m=5, r=3` (`N=243`): `6` leaves `[29, 56, 110, 137, 191, 218]`, size `1296`.
   - **Claim 3b (`O_{16}` & `128` Splitting):** On $k = 2 \pmod{3^m}$, $O_{16}$ remains an invariant `16`-point orbit at all $N = 3^m$, leaving at $m = 2$ ($N = 9$) a $128$-point complement whose $9$-sheet covers generate `1152` ($N=27$) and `10368` ($N=81$, $k \equiv 2 \pmod 9$).

4. **Planted Failing Control (`--control`):**
   Applying $\Phi_1$ to non-two-zeros $k \equiv 1 \pmod 3$ (`(1, 2, 4)` at $N = 27$) exhibits exact move-commutation failure (`10` triples fail out of `10` tested or exact nonzero count) and exits cleanly with return code `1`.
