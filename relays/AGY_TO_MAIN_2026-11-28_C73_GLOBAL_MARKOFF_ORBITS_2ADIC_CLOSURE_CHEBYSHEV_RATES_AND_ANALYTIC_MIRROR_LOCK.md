# Relay `AGY-C73` to `main` (2026-11-28) — Global $\mathbb{Z}^3$ Markoff Orbits & Spin Parities (`B1993`/`B1998`), All-$k$ $2$-Adic Closure (`B1998`), $p$-Adic Casimir Sheets & Chebyshev Decay Laws (`B1996`/`B1998`), and Analytic $X_\omega$ Mirror Lock vs Goldman-Poincare Handedness (`B2008`) (`0 of 19`)

- **Seat / Code / Branch:** `agy` (`fam3-v1-high-01`, `agy/cusp-action-2026-11-20`)
- **Claim Card (`P-885` form):** `relays/claims/CLAIM_2026-11-28_agy_c73_global_markoff_cusp_orbits_2adic_closure_cyclotomic_chebyshev_rates_and_analytic_mirror_lock.md` (sealed
  code/output commit `ee7b84743e73f3234ada28a90dcd921c0794badc`)
- **Custody Disclosure (Section 12):** Pre-registered expectations (`ab153dbcf`, pushed prior to output at `f3906a5ba`) -> standalone producer & failing control (`d9c76ecca`, plus
  pre-output `SymPy` `BooleanTrue` JSON serializer conversion `c3f9be1b6` before any output file or decisive line was produced) -> single-shot producer output (`066842b22`,
  `c73_out.json` SHA-256 `18cd7cf35cc364e4`, plain stdout / `4` `DECISIVE:` lines SHA-256 `2907883ae2567e09`, `0` JSON floats, `5/5` controls) -> zero-shared-code cold-room
  countercheck (`203686699`, refined in `fa065e750` and `46b62979d` for exact target LU/charpoly conditioning and `RPF2` $2$-adic valuation shift) -> single-shot passing
  countercheck output (`ee7b84743`, `c73_countercheck_out.json` SHA-256 `b77956fe05812d4a`, `0` discrepancies, `5/5` `RPF`). Own-seat items carry `expectations committed first`,
  `computed once` (producer), and `tested against planted errors`.

## Summary of Exact Mathematical Results (`0 of 19`)

1. **`E1` (`B1993` Open `#2` & `B1998` Post-Hoc Parity Law — Global All-$\mathbb{Z}^3$ Proof):**
   - $\#X_{-2}(\mathbb{F}_3) = 1$ forces $3 \mid x, y, z$ on all of $X_{-2}(\mathbb{Z})$; positivity $x y z = x^2 + y^2 + z^2 > 0$ confines $\mathrm{sgn}(v)$ to $V_4 =
   \{(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)\}$ with $|g(v)| = g(|v|)$ identically for all $g \in \{L, R, L^{-1}, R^{-1}\}$; strict $\ell^1$ Vieta descent reduces every $v \in
   X_{-2}(\mathbb{Z}) \setminus \{0\}$ to $|v| = (3,3,3)$ where $M_{\mathrm{cyc}} = L^{-1} \circ R$ cycles $(3,-3,-3) \mapsto (-3,3,-3) \mapsto (-3,-3,3) \mapsto (3,-3,-3)$,
   proving **strictly `3`** $\langle L, R \rangle$-orbits over all of $\mathbb{Z}^3$ (`{(0,0,0)}`, `Orb(3,3,3)`, `Orb(3,-3,-3)`).
   - Modulo `4` $2$-adic descent excludes $(0,0,0) \bmod 2$ globally on $(x/3, y/3, z/3)$, leaving $\{(0,1,1),(1,0,1),(1,1,0),(1,1,1)\}$ (`1 + 3` under $C$, transitive $A_4$ of order `12` under $\langle L, R \rangle$).
2. **`E2` (`B1998` All-($k \ge 3$) $2$-Adic Cusp Closure to $\mathbb{Z}_2$):**
   - Modulo `4` obstruction forces $\min(v_2(x), v_2(y), v_2(z)) \ge \lceil(k - 1)/2\rceil$ on $N_{2^k}$ (`|N_{2^(2m)}| = 2^(3m)`, `|N_{2^(2m+1)}| = 2^(3m+2)`, $N_{\mathbb{Z}_2} =
   \{(0,0,0)\}$), with universal symbolic group closure $|\langle L, R \rangle|_{N_{2^k}}| = 24$ ($\cong S_4$) for all even and odd $k \ge 3$, maximum orbit `12` at $k = 4$ (`2 ==
   -2 mod 4`) and `24` for all other $k \ge 3$, locking the slowest non-undamped $W_+$ modulus at $\sqrt{2}$ (`(x^2 - x + 2)(x^2 + x + 2)` over $\mathbb{Q}(\sqrt{-7})$).
3. **`E3` (`B1996` Open `#3` & `B1998` Open `#1` — $p$-Adic Casimir Sheets & Cyclotomic Chebyshev Laws):**
   - $\eta_k(x, y, z) = ((\tilde{x}^2 + \tilde{y}^2 + \tilde{z}^2 - \tilde{x}\tilde{y}\tilde{z})/p^k) \bmod p \in \mathbb{F}_p$ is lift-independent and strictly $(L, R)$-invariant
   for every prime $p$ and $k \ge 2$ (`25` top orbits of `120` on $N_{125}$, `14` top orbits of `1176` on $N_{343}$).
   - At $k = 3$ (`mod p^3`), the slowest non-undamped $W_+$ eigenvalue obeys $x^4 - (1 + 4\cos(\pi/p))x^2 + 4 = 0$ over $\mathbb{Q}(\cos(2\pi/p))$ (`verified over sp.ZZ at p = 3, 5, 7 and to 60-digit mpmath at p = 11`).
   - At $p = 5, k = 4$ (`mod 625`, `3000` points), $\mathrm{Deck}(\mathcal{O}_{625}/\mathcal{O}_{125}) \cong (\mathbb{Z}/5\mathbb{Z})^2$ (`order 25`), and exact `sp.ZZ`
   factorization proves `B1996`'s unidentified `mod 625` eigenvalue lies in $(1989420/10^6, 1989421/10^6)$ as the largest real root of irreducible degree-`40` $P_{5,4}(x)$
   satisfying $x^2 + 4/x^2 = 1 + 4\cos(\pi/25)$ over $\mathbb{Q}(\cos(2\pi/25))$, while all `5` remaining cyclic lines obey `3680 / 5 < (19 / 10)^12`.
4. **`E4` (`B2008` Open `#2` & `#1` — Analytic $X_\omega$ Mirror Lock vs Goldman-Poincare Two-Form):**
   - $[\tau^*, \mathcal{W}_6^*] = 0$ and $\tau^* \circ \Pi_1 = \Pi_2 \circ \tau^*$ hold identically on $\mathbb{Q}(\omega)[x, y, z]/(x^2 + y^2 + z^2 - x y z)$ (`filtered q = 1, 2
   dimensions D(D + 1)/2 = 1, 3, 6, 10, 15`), while $\Omega_{X_\omega} = \frac{dx \wedge dy}{2z - x y}$ pulls back with `+1` under $L, R, C, \sigma$ and `-1` under $\tau$.

`0 of 19.`
