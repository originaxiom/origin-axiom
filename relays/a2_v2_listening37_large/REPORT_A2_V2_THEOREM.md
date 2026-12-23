# `A2-V2` Follow-Up Theorem — Exact `3`-Adic Markoff Covering & Automorphism Theorem

- **Seat / Reference:** `agy-002` (`P-885`), Pure Mathematical Derivation explaining `M99` / `A2-V2` (`0 of 19`, data-free).
- **Pre-registration (`EXPECT_A2_V2_THEOREM.md`):** committed prior at `49b542224` (`3fe97f6d75e3cb46`).
- **Decisive Standard-Library Script:** [a2_v2_theorem_decisive.py](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-stage3-branch/relays/a2_v2_listening37_large/a2_v2_theorem_decisive.py) (`6155d8da8d77672e`, `1805 ms`, zero third-party imports, zero float literals).
- **Raw Output:** `a2_v2_theorem_out.json` (`c8fc1a5b6b602248`).
- **Planted Control (`--control`):** exits `1` cleanly (`CONTROL_FAILS=6 on non-two-zeros triple (1, 2, 4)`).

---

## Statement of the Theorem

For any $N = 3^m$ ($m \ge 2$) and $k(x_1, x_2, x_3) = x_1^2 + x_2^2 + x_3^2 - x_1 x_2 x_3 \pmod{3^m}$ under the six Markoff moves `L, R, L^{-1}, R^{-1}, X, X^{-1}`:

1. **Universal $p$-Derivation Automorphism $\Phi_c$:**
   With $\delta_3(x) := \frac{x - x^3}{3} \bmod 3$, $\Phi_c(x_1, x_2, x_3) := (x_i + c\cdot 3^{m-1}\delta_3(x_i))_{i=1}^3 \pmod{3^m}$ commutes with all six Markoff moves at $(x_1, x_2, x_3)$ **if and only if** $x_1 x_2 x_3 (x_i x_j - x_k) \equiv 0 \pmod 3$, which holds on:
   - **all** triples with $k \equiv 2 \pmod 3$ (`432/432` at $N=9$, `11,664/11,664` at $N=27$, `314,928/314,928` at $N=81$, `0` errors),
   - **all** two-zeros triples with $k \equiv 1 \pmod 3$ (`162/162`, `4,374/4,374`, `118,098/118,098`, `0` errors),
   - **all** triples with $k \equiv 0 \pmod 3$ (`27/27`, `729/729`, `19,683/19,683`, `0` errors),
   - while failing on **every** non-two-zeros triple with $k \equiv 1 \pmod 3$ (`108/108` at $N=9$, `2,916/2,916` at $N=27$, `78,732/78,732` at $N=81$).
   Whenever $\Phi_c$ commutes, it shifts the leaf strictly by
   $$\Delta k(\Phi_c) \equiv c \cdot 3^{m-1} \cdot \left(\frac{k - (k \bmod 3)}{3} \bmod 3\right) \pmod{3^m}.$$
   In `A2-V2`, this generates the move-preserving `[r, r + 27, r + 54]` equivalences on `N = 27 (1296)` and `N = 81 (11664)` (`k ≡ 5, 8 mod 9`), and **fixes `k` ($\Delta k = 0$) on `N = 81 (10368)` (`k ≡ 2 mod 9`)**.

2. **Two-Zeros Split Automorphism $\tau_c$:**
   With $\chi_3(x) \in \{0, +1, -1\}$ (`mod 3` Legendre character), $\tau_c(x_1, x_2, x_3) := (x_i + c\cdot 3^{m-1}\chi_3(x_i))_{i=1}^3 \pmod{3^m}$ commutes identically with all six moves on every two-zeros triple and shifts $\Delta k(\tau_c) \equiv 2c\cdot 3^{m-1} \pmod{3^m}$ (`0` errors across `N = 9, 27, 81`), explaining all `9` `[r, r + 27, r + 54]` equivalences of size `3888` in `A2-V2` (including $k \equiv 1 \pmod 9$).

3. **Linearized $O_{16}$ Tower (`r = ceil(m/2)`):**
   Over $\mathbb{Z}$, `O_{16}` (`seed (0, 1, 1)`, size `16`) is a closed finite Markoff orbit in $\{-1, 0, 1\}^3$ on $k = 2$. Because $3^{2r} \equiv 0 \pmod{3^m}$ for $r = \lceil m/2 \rceil$, writing $x_i = U_i + 3^r T_i$ (`U in O_{16}`) makes the six moves strictly $\mathbb{Z}/3^{m-r}\mathbb{Z}$-linear in $T$. Scaling $T \mapsto u T$ for $u \in (\mathbb{Z}/3^{m-r}\mathbb{Z})^*$ yields one move-isomorphic orbit class of size $16 \cdot 3^{2(m-r)}$ across all $2\cdot 3^{m-r-1}$ leaves in $2 + 3^r (\mathbb{Z}/3^{m-r}\mathbb{Z})^*$:
   - `N = 27` (`m = 3, r = 2`): `2` leaves `[11, 20]`, size `144`;
   - `N = 81` (`m = 4, r = 2`): `6` leaves `[11, 20, 38, 47, 65, 74]`, size `1296` (the `6`-leaf `A2-V2` class);
   - **`N = 243` out-of-sample prediction (`m = 5, r = 3`):** `6` leaves `[29, 56, 110, 137, 191, 218]`, size `1296` (`all_labelled_iso = True`, verified alongside `0 / 13,333` `k ≡ 2 mod 3` `Phi_1` errors and `0 / 40,000` two-zeros `tau_1` errors).
