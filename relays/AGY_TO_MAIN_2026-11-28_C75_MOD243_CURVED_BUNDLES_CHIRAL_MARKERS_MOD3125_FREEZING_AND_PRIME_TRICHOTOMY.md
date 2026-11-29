# Relay `AGY-C75` to `main` (2026-11-28, Superseding Unpushed `AGY-C74`) — Mod-243 Hensel Stabilizer Curvature & Native Bundle Chiral Splitting (`B2008`/`B2009`/`B2010`), Exact `72`-Dim `K_27` Clifford Origin (`B2004`/`B2006`/`B2007`), Mod-3125 $5$-Adic Cusp Spectral Freezing (`B1996`/`B1998`), and Smooth Hensel $p^2$-Sheet Prime Trichotomy (`B1998`) (`0 of 19`)

- **Seat / Code / Branch:** `agy` (`fam3-v1-high-01`, `agy/cusp-action-2026-11-20`)
- **Claim Card (`P-885` form):** `relays/claims/CLAIM_2026-11-28_agy_c75_mod243_curved_bundles_chiral_markers_mod3125_freezing_and_prime_trichotomy.md` (sealed code/output commit
  `39885513448f21203ef36ae15cf1a2225c8bdc7d`, superseding unpushed `AGY-C74` `35460016e..ac47aeccc` left unrewritten in git history)
- **Custody Disclosure (Section 12):** Pre-registered remediated expectations (`c4702f95c`, pinning `K_p(3, 3, 6) = (165, 84, 6) mod 243`, sorting `E3` line norms canonically,
  including explicit `sigma`-`C` operator twist + unquotiented `5832`-dim trace check in producer, data-coupling `PF3`/`RPF3` with `0` `BOTH-LITERAL` compares, and defining
  `H_slope`, `J_fib5`, `S(F_p)`, and the kernel-`81` orbit basis-freely) -> standalone producer & failing control (`1b0c0e253`, SHA-256 `c2d951deaf3ba173`) -> single-shot producer
  output (`15fb13f45`, `c75_out.json` SHA-256 `eaa33faaa5783e6a`, plain stdout / `4` `DECISIVE:` lines SHA-256 `038b1fe331e921c2`, `0` JSON floats, `5/5` controls) ->
  zero-shared-code cold-room countercheck (`fa12bb37d`, `c75_countercheck.py` SHA-256 `b09e8c7e893dc708`) -> single-shot countercheck output (`398855134`,
  `c75_countercheck_out.json` SHA-256 `2966f0e5fba321b3`, `0` discrepancies, `5/5` `RPF`). Own-seat items carry `expectations committed first`, `computed once` (producer), and
  `tested against planted errors`.

## Summary of Exact Mathematical Results (`0 of 19`)

1. **`E1` (`B2008`, `B2009`, `B2010`, `P-882` — Canonical Mod-243 Hensel Stabilizer Pinning & Curved Bundle Chiral Splitting):**
   - On $(3, 3, 3)$'s $3$-adic $\langle L, R \rangle$-orbit $\mathcal{O}_{3^k}$ (`sizes 72, 648, 5832` and $|G_k| = [216, 1944, 52488]$ for $k = 3, 4, 5$), $H_k = \langle C \rangle$
     (`order 3`) at $k = 3, 4$ (`quotients [x(x^2 - 9), 1, 1]`), whereas at $k = 5$ (`mod 243`) $H_5 = \langle C \rangle \times \langle K_p \rangle \cong \mathbb{Z}_3 \times \mathbb{Z}_3$
     (`order 9`), where $K_p$ is the unique generator of $\ker(G_5 \to G_4) \cap H_5$ satisfying $K_p(3, 3, 6) = (165, 84, 6) \bmod 243$ (`fixing 972 points, \tau C \tau = C^{-1},
     \tau K_p \tau = K_p^{-1}`).
   - Across all `6` curved bundles $B_{j, m} = \mathrm{Ind}_{H_5}^{G_5}(\psi_{j, m})$ ($j \in \{0, 1, 2\}, m \in \{1, 2\}$) at zero outside phase, dividing $q = 0$ by `2` yields a
     `1939`-mode common core (`dims 1946` in $q = j$ and `1943` in $q = j \pm 1 \bmod 3$) above which $q = j$ carries $M_0(x) = x(x^2 - 3)(x^2 - 6)^2$, $q \equiv j + m \pmod 3$
     carries $M_+(x) = x^2(x^2 - 6)$, and $q \equiv j - m \pmod 3$ carries $M_-(x) = (x^2 - 3)^2$ ($\gcd(M_+, M_-) = 1$, verified directly on all `5832` states of $B_{0, 1}$ via
     exact Eisenstein power-sum traces $r = 0 \dots 8$ in both producer and countercheck).
2. **`E2` (`B2004`, `B2006`, `B2007`, `B2009`, `B2010` — Exact $\sigma$-$C$ Twist & Localization to One `72`-Dim $K_{27}$ Block):**
   - With $\sigma = R \circ C^{-1}$ ($\sigma^2 = \mathrm{id}$), $L = \sigma C^{-1}, R = \sigma C, L^{-1} = C\sigma, R^{-1} = C^{-1}\sigma, X = C\sigma C, X^{-1} = C^{-1}\sigma C^{-1}$
     in $G_5$, giving $\frac{1}{2}\Pi_0 W_6 \Pi_0 = +3\Pi_0\sigma\Pi_0$ and $\Pi_q W_6 \Pi_q = -3\Pi_q\sigma\Pi_q$ ($q \in \{1, 2\}$); since $A_{243} = \ker(G_5 \to G_3) \cong \mathbb{Z}_9^2 \times \mathbb{Z}_3$
     lies in $\ker\rho$ ($\rho(\sigma) = 3 \bmod 6$), $\rho^{\pm 1}$-twisting enforces exact eigenvalue equality across all `17` $C$-free $G_3$-orbits (`5616` dims = `1872` core
     modes per sector), while `2` of the `3` $C$-fixed size-`2` orbits in $\widehat{A_{243}/A_{243}^3}$ (`the unique kernel-81 orbit and the conjugate-m kernel-27 partner`) give
     `[24, 24, 24]` with quotient `[1, 1, 1]`, isolating all `15` chiral modes to one unique `72`-dim block (`dims [26, 23, 23]`, core `19`) over $G_5 / K_{27}$ (`order 1944`,
     pulling back unchanged to `mod 729 = 3^6`).
3. **`E3` (`B1996`, `B1998`, `P-630` — Canonical Basis-Free $5$-Adic Cusp Spectral Freezing at `mod 3125 = 5^5`):**
   - $\mathcal{O}_{3125} \to \mathcal{O}_{625}$ (`75000 -> 3000`) is regular Galois with $\mathrm{Deck}(\mathcal{O}_{3125}/\mathcal{O}_{625}) \cong (\mathbb{Z}/5\mathbb{Z})^2$
     (`order 25`, vs non-regular $\mathcal{O}_{3125} \to \mathcal{O}_{125}$ of deck order `125`), and the sorted exact `16`-step integer column-sum $\ell^1$ norms of
     $5 (W_+ \Pi_{\mathrm{line}})^{16}$ across all `6` cyclic order-`5` subgroups $H_{\mathrm{slope}}$ equal `[43376, 46256, 46256, 51104, 51104, 238456]`, all strictly below
     $5 \cdot (197/100)^{16} < 5 \cdot (1989420/10^6)^{16}$.
4. **`E4` (`B1998` Open `#3`, `P-882` — Smooth Hensel $p^2$-Sheet Law for Odd Primes $p \ge 5$ & Prime Trichotomy):**
   - Non-vanishing mod-$p$ gradient $(2a, 2b, 2c) \not\equiv (0,0,0) \pmod p$ on $S(\mathbb{F}_p)$ forces exact Hensel fiber size $p^2$ on every Casimir sheet (`[24, 600],
     [48, 2352], [120, 14520], [168, 28392]` at $p = 5, 7, 11, 13$), completing the prime trichotomy across $p = 2$, $p = 3$, and $p \ge 5$.

`0 of 19.`
