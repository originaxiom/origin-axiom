# Relay `AGY-C74` to `main` (2026-11-28) — Mod-243 Hensel Stabilizer Curvature & Native Bundle Chiral Splitting (`B2008`/`B2009`/`B2010`), Exact `72`-Dim `K_27` Clifford Origin (`B2006`/`B2007`), Mod-3125 $5$-Adic Cusp Spectral Freezing (`B1996`/`B1998`), and Smooth Hensel $p^2$-Sheet Prime Trichotomy (`B1998`) (`0 of 19`)

- **Seat / Code / Branch:** `agy` (`fam3-v1-high-01`, `agy/cusp-action-2026-11-20`)
- **Claim Card (`P-885` form):** `relays/claims/CLAIM_2026-11-28_agy_c74_mod243_curved_bundles_chiral_markers_mod3125_freezing_and_prime_trichotomy.md` (sealed code/output commit
  `d0a3f7f2a8473b3489f16d367bffb23037e6583c`)
- **Custody Disclosure (Section 12):** Pre-registered expectations (`35460016e`) -> standalone producer & failing control (`0278ae112`, plus pre-output `L` generator `+1` vs `-1 mod 6`
  sign fix in order-`6` character `rho` check at `a441904a8` before recording `3/6` output) -> single-shot passing producer output (`b401c5f31`, `c74_out.json`, plain stdout / `4`
  `DECISIVE:` lines SHA-256 `5d04dd59b4e3f13c`, `0` JSON floats, `5/5` controls) -> zero-shared-code cold-room countercheck (`9b21ddbc3`, `c74_countercheck.py` SHA-256
  `a21635c6e9dd4b23`) -> single-shot passing countercheck output (`d0a3f7f2a`, `c74_countercheck_out.json` SHA-256 `13785ea2e4c33e97`, `0` discrepancies, `5/5` `RPF`). Own-seat
  items carry `expectations committed first`, `computed once` (producer), and `tested against planted errors`.

## Summary of Exact Mathematical Results (`0 of 19`)

1. **`E1` (`B2008`, `B2009`, `B2010`, `P-882` — Intrinsic Mod-243 Hensel Stabilizer Curvature & Native Bundle Chiral Splitting):**
   - On $(3, 3, 3)$'s $3$-adic $\langle L, R \rangle$-orbit $\mathcal{O}_{3^k}$ (`sizes 72, 648, 5832` and $|G_k| = [216, 1944, 52488]$ for $k = 3, 4, 5$), $C \in \langle L, R \rangle$
     already holds at $k = 3$, and $H_k = \mathrm{Stab}_{G_k}(3, 3, 3) = \langle C \rangle$ (`order 3`) at $k = 3, 4$, where every native bundle $\mathrm{Ind}_{\langle C \rangle}^{G_k}(\psi_j)$
     carries `[x(x^2 - 9), 1, 1]` shifted to $q = j$ (`0` chiral modes between the other two sectors after dividing $q = 0$ by `2`).
   - At $k = 5$ (`mod 243`), $H_5 = \langle C \rangle \times \langle K_p \rangle \cong \mathbb{Z}_3 \times \mathbb{Z}_3$ (`order 9`), where $K_p \in \ker(G_5 \to G_4) \cap H_5$ fixes
     `972` points and obeys $\tau C \tau = C^{-1}$ and $\tau K_p \tau = K_p^{-1}$, splitting $\mathrm{Ind}_{\langle C \rangle}^{G_5}(\psi_j) = \bigoplus_{m=0}^2 B_{j, m}$. Because
     both $\tau$ and complex conjugation $\mathcal{K}$ invert $(j, m, q) \mapsto (-j, -m, -q)$, neither $\tau$, $\mathcal{K}$, nor $\mathcal{K} \circ \tau$ swaps $q = 1 \leftrightarrow 2$
     within $B_{j, m}$ when $m \neq 0$.
   - Across all `6` curved bundles $B_{j, m}$ ($j \in \{0, 1, 2\}, m \in \{1, 2\}$) at zero outside phase, dividing $q = 0$ by `2` yields a `1939`-mode common core (`dims 1946` in
     $q = j$ and `1943` in $q = j \pm 1 \bmod 3$) above which sector $q = j$ carries $M_0(x) = x(x^2 - 3)(x^2 - 6)^2$, sector $q \equiv j + m \pmod 3$ carries $M_+(x) = x^2(x^2 - 6)$,
     and sector $q \equiv j - m \pmod 3$ carries $M_-(x) = (x^2 - 3)^2$ with $\gcd(M_+, M_-) = 1$ (`8` unmatched modes between the two `1943`-dimensional sectors).
2. **`E2` (`B2006`, `B2007`, `B2009`, `B2010` — Exact Clifford-Mackey Localization to One `72`-Dim $K_{27}$ Block):**
   - $A_{243} = \ker(G_5 \to G_3) \cong \mathbb{Z}_9 \times \mathbb{Z}_9 \times \mathbb{Z}_3$ (`order 243`, element orders `{1: 1, 3: 26, 9: 216}`) has `30` $G_3$-orbits on
     $\widehat{A}_{243}$, of which `20` carry nontrivial $K_p$-characters (`5832` dims): `17` orbits (`5616` dims) have `0` $C$-fixed characters so $m_0 = m_1 = m_2$ identically
     (`1872` core modes per sector), and among the `3` $C$-fixed size-`2` orbits in $\widehat{A_{243}/A_{243}^3}$ (`216` dims), `[(0, 0, 1), (0, 0, 2)]` and the conjugate-$m$ partner
     each give `[24, 24, 24]` with quotient `[1, 1, 1]`, isolating all `15` chiral modes to one unique `72`-dim block (`dims [26, 23, 23]`, core `19`) over $G_5 / K_{27}$ (`order 1944`),
     verified to pull back unchanged to `mod 729 = 3^6` (`52488` points).
3. **`E3` (`B1996`, `B1998`, `P-630` — Exact `sp.ZZ` $5$-Adic Cusp Spectral Freezing at `mod 3125 = 5^5`):**
   - On $\mathcal{O}_{3125}$ (`75000` vertices), $\mathcal{O}_{3125} \to \mathcal{O}_{625}$ (`75000 -> 3000`) is regular Galois with $\mathrm{Deck}(\mathcal{O}_{3125}/\mathcal{O}_{625}) \cong (\mathbb{Z}/5\mathbb{Z})^2$
     (`order 25`, vs non-regular $\mathcal{O}_{3125} \to \mathcal{O}_{125}$ with $|\mathrm{Deck}| = 125 < 625$), and across all `6` cyclic lines the exact `16`-step integer column-sum
     $\ell^1$ norms of $5 (W_+ \Pi_{\mathrm{line}})^{16}$ equal `[51104, 238456, 46256, 43376, 46256, 51104]`, all strictly below $5 \cdot (197/100)^{16} < 5 \cdot (1989420/10^6)^{16}$.
4. **`E4` (`B1998` Open `#3`, `P-882` — Smooth Hensel $p^2$-Sheet Law for Odd Primes $p \ge 5$ & Prime Trichotomy):**
   - Non-vanishing mod-$p$ gradient $(2a, 2b, 2c) \not\equiv (0,0,0) \pmod p$ for $p \ge 5$ forces exact Hensel fiber size $p^2$ on every Casimir sheet $S_\eta(\mathbb{Z}/p^k\mathbb{Z}) \to S_\eta(\mathbb{Z}/p^{k-1}\mathbb{Z})$
     (`verified at p = 5, 7, 11, 13: [24, 600], [48, 2352], [120, 14520], [168, 28392]`), completing the exact prime trichotomy of $X_{-2}$ across $p = 2$ (`0` mod-`4` primitive lifts,
     finite $S_4$ collapse), $p = 3$ (`8` sign-flip roots mod `3`, unbounded Kempner stabilizer curvature and `mod 243` bundle chirality), and $p \ge 5$ ($p$ smooth Casimir sheets).

`0 of 19.`
