# FOUNDATIONS-WIDE PURE LISTENING CAMPAIGN — EXHAUSTION ATLAS (ARCS A–G)

- **Seat:** `agy-002` (`fam3-v1-high-03`), branch `agy-002/verify`
- **Date:** `2026-12-02`
- **Pre-Registered Charter:** `relays/foundations_listening_campaign/CHARTER.md` (committed prior to computation at `b86f3154b`, SHA-256 `aad9c61eb280`)
- **Producers Sealed:** `1dc29ffed` (`7/7` zero-float, zero-RNG, deterministic, `--control rc = 1, stderr = 0`)
- **Independent Cold-Room Zero-Trust Audit:** **`7 / 7 VERDICT: PASS`** (**`2,238 / 2,238` independent checks passed, `0` failed, `0` discrepancies**)
- **Scope & Firewall:** Strictly **`0 of 19`**, zero physics or expectation-proxy vocabulary (Guardrails 7–11), zero unsolicited Claim Cards (`M87` item 3), `ZERO_NON_RELAY_DIFFS`.

---

## 1. Verification Ledger (All 7 Foundational Arcs)

| Arc | Foundational Scope (`GENESIS.md`) | Producer Script (SHA-12) | Cold-Room Referee (SHA-12) | Checks | Verdict | Listening Status |
|---|---|---|---|---|---|---|
| **Arc A** | Prematrix aperiodic substitutions ($d=2,3,4$), Cayley–Dickson ($\mathbb{R}\dots\mathbb{S}$), Artin braids $B_2\dots B_5$ (`PF1–PF2`) | `arcA_prematrix_foundations.py` (`9f89ade08bdb`) | `referee_arcA.py` (`9300110ab378`) | `438 / 438` | **PASS** | **EARNED SILENCE** |
| **Arc B** | Symplectic weaves $\mathrm{Sp}(2g, \mathbb{Z})$ ($g=1,2$), Product Replacement $\Gamma_n(G)$, Heisenberg prime tower $H(p)$ (`GM1`, beyond `B1680`) | `arcB_higher_rank_weaves.py` (`c920a32aef27`) | `referee_arcB.py` (`9d2ee6a28ac2`) | `323 / 323` | **PASS** | **EARNED SILENCE** |
| **Arc C** | Whole coupled weave $X_{\text{gen}}$ ($L \le 10$ / $L \le 8$) + formal `PF5` self-consistency fixed-point audit (`THE_WEAVE`, `PF5`, `FK8`, `FK9`, `FK16`) | `arcC_whole_weave_pf5.py` (`8829a8039d5f`) | `referee_arcC.py` (`f2d9ad5d5737`) | `124 / 124` | **PASS** | **EARNED SILENCE** |
| **Arc D** | Faithful non-abelian $\mathrm{Aut}(F_n)$, Witt Free Lie tower, Torelli $\mathrm{IA}_n$ & Johnson $\tau_1$ ($n=2,3,4$) (`FK5`, `FK12`) | `arcD_faithful_aut_fn.py` (`67aa3caf3ba0`) | `referee_arcD.py` (`7e5e9bdaf0b6`) | `304 / 304` | **PASS** | **EARNED SILENCE** |
| **Arc E** | Full modular triad (Selberg/Mayer $\det(1-\mathcal{L}_s)\det(1+\mathcal{L}_s)$), $P$-parity split, non-orientable $\mathrm{GL}(2,\mathbb{Z})$ & signed seeds $-u^{2k}$ (`GM3`, `GM5c`, `FK2`, `FK3`) | `arcE_triad_selberg_nonorientable.py` (`5d8a5bb7d4cc`) | `referee_arcE.py` (`e723ed9af78a`) | `79 / 79` | **PASS** | **EARNED SILENCE** |
| **Arc F** | Complete *dessins d'enfants* census ($d=1..8$) & Chevalley–Weil homology across finite-rung ladder + $X(6)$, Bolza, Klein (`R1`, `FK7`, `FK14`) | `arcF_ladder_dessins_covers.py` (`cb621864141c`) | `referee_arcF.py` (`036d64ec721b`) | `550 / 550` | **PASS** | **EARNED SILENCE** |
| **Arc G** | Emergent $C^*$-algebras, ordered $K_0$-dimension groups ($d=2,3,4$), Cuntz–Krieger & Bost–Connes / $\mathrm{GL}_n$-Connes–Marcolli KMS phase transitions (`PF1–PF2`, `FK15`, `FK16`) | `arcG_cstar_ktheory_kms.py` (`721b667d980a`) | `referee_arcG.py` (`c80edec8241e`) | `420 / 420` | **PASS** | **EARNED SILENCE** |

---

## 2. Exact Mathematical Findings & Proved Departures (Arc by Arc)

### Arc A — Prematrix Foundations (`PF1–PF2` Raw)
1. **A1 (Aperiodic Substitutions Across $d = 2, 3, 4$):**
   - Unimodular irreducible Pisot linear-complexity $(d-1)k + 1$ languages exist at **every** alphabet rank tested: $d=2$ (`Fibonacci`, `Silver`, `Bronze`: $k+1$), $d=3$ (`Tribonacci`, `SilverTribo`: $2k+1$), and $d=4$ (`Tetranacci`: $3k+1$). Thus $d = 2$ is **not** singled out by Pisot unimodularity or minimal linear complexity.
   - **Sharp departure (word order vs. matrix):** `d3_Tribonacci` ($a\mapsto ab, b\mapsto ac, c\mapsto a$) and `d3_ArnouxRauzy_alt` ($a\mapsto ab, b\mapsto ca, c\mapsto a$) share the **identical** unimodular Pisot incidence matrix ($\det = 1$, $\lambda_1 = 1.83928675521$), yet swapping `ac` $\to$ `ca` breaks linear complexity (`[3,5,7,9,11,13]` vs `[3,5,7,10,12,14]`). Explained exactly in Arc D3 below!
2. **A2 (Cayley–Dickson Non-Associative Tower $\mathbb{R}, \mathbb{C}, \mathbb{H}, \mathbb{O}, \mathbb{S}$):**
   - Exact non-commuting pair fraction: `0, 0, 3/8, 21/32, 105/128`. Exact non-associating triple fraction: `0, 0, 0, 21/64, 231/512`.
   - Moufang identities hold identically through $\mathbb{O}$ ($d \le 8$) and break sharply at $\mathbb{S}$ ($d=16$) with exactly **`672`** failing basis triples (each of Left, Middle, Right Moufang) and **`168`** unordered projective 2-term zero divisors (`336` ordered pairs; `0` for $d \le 8$). Cold-room referee further verified that while basis-pair alternativity holds (`0` failures) because any two basis units generate $\subseteq \mathbb{H}$, quadratic alternativity on 2-term sums `(e_a + e_b)^2 e_c != (e_a + e_b)((e_a + e_b) e_c)` has `[0, 0, 0, 0, 336]` failures across $d = 1..16$.
   - Exact compact semisimple derivation Lie algebra dimensions: **`0, 0, 3 [so(3)], 14 [G_2], 14 [G_2]`** (Schafer's stabilization theorem: $\mathrm{Der}(\mathcal{A}_{2^m}) \cong G_2$ freezes at $14$ for all $m \ge 3$, verified over both $\mathbb{Q}$ and large primes with negative-definite Killing form).
3. **A3 (Artin Braid Monoids $B_n^+$, $n = 2, 3, 4, 5$):**
   - Exact Garside half-twist length $\binom{n}{2} = [1, 3, 6, 10]$, central $\Delta_n^2 = t^n I_{n-1}$, Coxeter charpoly $\sum_{k=0}^{n-1} t^k x^{n-1-k}$, and unique Squier Hermitian form $H_n(t)$ with $\det H_n(t) = \sum_{k=0}^{n-1} t^k$ (verified invariant under dense unimodular basis scrambling).
   - **Even/odd specialization dichotomy at $t = -1$:** $\det H_n(-1) = 0$ (degenerate) for all even $n = 2, 4, \dots$, and $\det H_n(-1) = 1$ (unimodular) for all odd $n = 3, 5, \dots$ (`B_3` at $t = -1$ recovers $\mathrm{SL}(2, \mathbb{Z})$ with $\Delta_3^2 = -I_2$; `B_5` at $t = -1$ gives unimodular $4 \times 4$ action with $\Delta_5^2 = -I_4$).

### Arc B — Higher-Rank Record Weaves, Symplectic `Sp(2g)` Common Points, Product Replacement & $H(p)$ Tower
1. **B1 (Direct Refinement of `B1680` — Symplectic Common Points Exist at EVERY Even Rank $n = 2g$!):**
   - `B1680` proved that under $\mathrm{SL}(n, \mathbb{Z})$, only $n = 2$ has a fixed non-trivial Heisenberg point.
   - Arc B1 proves constructively (via explicit Kronecker Weyl operators, explicit Clifford/metaplectic intertwiners $U_M$, and dense non-Clifford Householder unitary basis scrambling in $U(p^g)$) that under the **symplectic surface weave $\mathrm{Sp}(2g, \mathbb{Z})$**, **EVERY even record count $n = 2g$** ($g = 1, 2$ explicitly verified at $p = 2, 3$: dims $2, 4, 3, 9$) preserves the exact common Heisenberg character $H_g(p)$ (`symp_ok = True, clifford_U_ok = True`), whereas non-symplectic $\mathrm{SL}(4, \mathbb{Z})$ breaks it (`False`).
   - Exact commutation graphs on $\mathbb{F}_2^{2g} \setminus \{0\}$ (`g = 1, 2, 3`):
     - $g = 1$ ($n = 2$): `3` pts, `0` iso lines, $\mathrm{SRG}(3, 0, 0, 0)$, spec `{0: 3}`, $|\mathrm{Sp}(2, \mathbb{F}_2)| = 6$.
     - $g = 2$ ($n = 4$): `15` pts, `15` iso lines ($W(2)$), $\mathrm{SRG}(15, 6, 1, 3)$, spec `{6: 1, 1: 9, -3: 5}`, $|\mathrm{Sp}(4, \mathbb{F}_2)| = 720 \cong |S_6|$.
     - $g = 3$ ($n = 6$): `63` pts, `315` iso lines, $\mathrm{SRG}(63, 30, 13, 15)$, spec `{30: 1, 3: 35, -5: 27}`.
2. **B2 (Product Replacement Graphs $\Gamma_n(G) = \mathrm{Epi}(F_n, G)/\mathrm{Aut}(G)$, $n = 2, 3$):**
   - Across all 12 `(G, n)` pairs (`n=2`: $S_3, Q_8, D_4, A_4, 2T, S_4, A_5$; `n=3`: $S_3, Q_8, D_4, A_4, 2T$), **only `(Q_8, n=2)` has a 1-point fixed class** (`classes = 1`, `diam = 0`).
   - Every solvable group has a single connected $T_n$-system (`T_sys = 1`), whereas **$A_5$ at $n = 2$ splits into 2 disjoint $T_2$-systems (`19 = 10 + 9`)** separated exactly by Higman's commutator-order invariant: `(size 10, diam 2, ord([a,b]) = 5)` and `(size 9, diam 3, ord([a,b]) = 3)`.
3. **B3 (Heisenberg Prime Tower $H(p)$ at $n = 2$ Across $p = 2, 3, 5, 7, 11$):**
   - Exact $[W_+, W_-] = 0$ holds at every prime $p \in \{2, 3, 5, 7, 11\}$ on $\mathbb{F}_p^2 \setminus \{0\}$.
   - **Sharp prime-3 singularity:** `fix_C3 = 2` occurs **uniquely at $p = 3$** (`0` at $p = 2, 5, 7, 11$, because $\det(C_3 - I) = 3 \equiv 0 \pmod p \iff p = 3$), and the halving trace-moment defect $\Delta_{2m} = \mathrm{Tr}(W_6|_{H_0}^{2m}) - 2^{2m}\mathrm{Tr}(W_6|_{H_1}^{2m})$ vanishes **uniquely at $p = 3$** (`0, 0, 0`, vs `+36, +1296, +46656` at $p = 2$ and strictly negative for $p \ge 5$). Cold-room referee proved the exact spectral mechanism: at $p = 3$, $\mathrm{spec}(W_6|_{H_0}) = \{6^1, (-2)^1, 0^2\}$ and $\mathrm{spec}(W_6|_{H_1}) = \{3^1, 1^1\}$, giving exact squared-spectrum halving $\{36, 4\} = 4 \cdot \{9, 1\}$ for all even moments $2m \ge 2$ (while the sign flip $-2$ breaks odd moments: $\mathrm{Tr}_{H_0}(W_6) = 4 \ne 8$).

### Arc C — The Whole Weave $X_{\text{gen}}$ & Formal `PF5` Self-Consistency Audit
1. **C1 (Coupled Global $X_{\text{gen}}$ Operators, $L \le 10$ / $L \le 8$):**
   - Exact Lyndon enumeration yields `224` primitive hyperbolic classes for $L = 2..10$ (`[1, 2, 3, 6, 9, 18, 30, 56, 99]`; `98` odd-trace, `126` even-trace) and `7` signed-seed classes $-u^{2k}$ up to total length `8`.
   - On the `69`-node coupled $L \le 8$ weave graphs (`194` word-extension edges; `258` extension+swap+isotrace edges):
     - The pure word-extension graph is strictly **bipartite** by word-length parity (`43` even, `26` odd; exact eigenvalue `-1`, zero spectral gap; exact period-2 power-iteration oscillation `187/26772 = 0.00698491`). Adding swap and isotrace edges breaks bipartiteness (`104` triangles) and opens a clean random-walk spectral gap `0.1771209469` (`adj_lam1 = 9.0090965`).
     - **Critical structural finding:** Under unweighted zero-parameter global coupling of all allowed threads, **`LR` (`m004`) is NEVER an attractor** — it sinks to the very bottom of the stationary and Perron weights (`walk_LR_rank = 62/69` and `adj_LR_rank = 67/69` on extension; `walk_LR_rank = 67/69` and **dead last `adj_LR_rank = 69/69`** on the full coupled graph, weight `0.000493`), while weight concentrates on high-connectivity bulk threads (`L = 7`, `tr = 20`).
2. **C2 (`PF5` Self-Consistency Fixed-Point Audit):**
   - On symmetric quadratic replicators, pure off-diagonal mirror swap `K2_pure` locks uniquely to the mirror-even fixed point `(1/2, 1/2)`, whereas self-reinforcing diagonal coupling (`K2_self_reinforced`, bifurcation at $c = 1$) breaks symmetry cleanly into ONE mirror-exchanged orbit of 2 stable pure states `(1,0), (0,1)` (`FK16` mechanism).
   - **Non-uniqueness obstruction for `PF5`:** Under the canonical zero-parameter spectral-projector self-map on a finite group $G$, **every subgroup $H \le G$** yields an exact orthogonal projector fixed point $P_H$ (`6` fixed points in **`4` distinct conjugacy classes** on $S_3$: orders `1, 2, 3, 6`, invariant under $O(6, \mathbb{Q})$ basis scrambling). Thus self-consistency alone (`PF5`) does **not** force a unique orbit without an external weight/selection rule (`FK9`).

### Arc D — Faithful Non-Abelian $\mathrm{Aut}(F_n)$, Free Lie Tower & Johnson Homomorphism (`FK5`, `FK12`)
1. **D1 (Witt / Free Lie Algebra Tower $\mathrm{gr}_k(F_n)$, $n = 2, 3, 4$):**
   - Exact Witt ranks `k = 1..6` verified by direct Lie bracket span, Lyndon words, and Dynkin–Specht–Wever projectors:
     - $n = 2$: `[2, 1, 2, 3, 6, 9]` (degree 2 is the unique 1D commutator $[a, b]$).
     - $n = 3$: `[3, 3, 8, 18, 48, 116]` (degree 2 is 3D $\Lambda^2 \mathbb{Z}^3$; degree 3 is the exact 8D $\mathrm{SL}(3)$ adjoint $V_{(2,1)}$).
     - $n = 4$: `[4, 6, 20, 60, 204, 670]`.
2. **D2 (Exact Torelli Phase Transition at $n = 3$ via First Johnson Homomorphism $\tau_1$):**
   - Verified identically via Magnus expansion, Fox free differential calculus, and class-2 nilpotent Heisenberg group arithmetic, with dense $\mathrm{SL}(n, \mathbb{Z})$ basis-scrambling equivariance:
     - **$n = 2$:** $\dim \mathrm{Hom}(H, \Lambda^2 H) = 2$, $\mathrm{rk}(\tau_1(\mathrm{IA}_2)) = 2 = \mathrm{rk}(\mathrm{Inn})$, **$\mathrm{rk}(\tau_1(\mathrm{IO}_2)) = 0$** (Nielsen's theorem: ALL outer word-order automorphisms collapse onto $\mathrm{GL}(2, \mathbb{Z})$!).
     - **$n = 3$:** $\dim \mathrm{Hom} = 9$, $\mathrm{rk}(\mathrm{IA}_3) = 9$, $\mathrm{rk}(\mathrm{Inn}) = 3$, **$\mathrm{rk}(\tau_1(\mathrm{IO}_3)) = 6$** — exact $\mathrm{SL}(3)$-invariant direct sum $\mathrm{Hom}(H, \Lambda^2 H) = \mathbf{3}_{\text{Inn}} \oplus \mathbf{6}_{\ker(\mathrm{tr})}$ ($\mathrm{Sym}^2 H^*$, exact contraction $C M_{\text{Inn}} = -(n-1) I_n$).
     - **$n = 4$:** $\dim \mathrm{Hom} = 24$, $\mathrm{rk}(\mathrm{IA}_4) = 24$, $\mathrm{rk}(\mathrm{Inn}) = 4$, **$\mathrm{rk}(\tau_1(\mathrm{IO}_4)) = 20$** ($\mathbf{4}_{\text{Inn}} \oplus \mathbf{20}_{\ker(\mathrm{tr})}$).
3. **D3 (Exact Bridge to Arc A1):**
   - The two $d = 3$ Tribonacci substitutions from Arc A1 (identical $\mathrm{SL}(3, \mathbb{Z})$ matrix, different symbolic complexities) have exact ratio $\sigma_1^{-1} \circ \sigma_2 = K_{1,2}^{-1} \in \mathrm{IA}_3$, strictly **non-inner** in $\mathrm{Out}(F_3)$ (`tau1 = [0,0,0,0,0,1,0,0,0]`), proving that the `6D` outer Torelli space $\mathrm{IO}_3$ turns on at $n = 3$ and immediately separates abelianization-identical substitutions.

### Arc E — Full Modular Triad, Mayer/Selberg Duality & Non-Orientable `GL(2, Z)` (`GM3`, `GM5c`, `FK2`, `FK3`)
1. **E1 (All Hyperbolic Threads Simultaneously = Mayer Operator $\det(1 - \mathcal{L}_s)\det(1 + \mathcal{L}_s)$):**
   - Exact census of ALL primitive hyperbolic conjugacy classes in $\mathrm{PSL}(2, \mathbb{Z})$ up to $T \le 50$ (verified independently via Gauss reduction of indefinite binary quadratic forms): **`363`** total (`15` reciprocal, `348` non-reciprocal chiral, `7` $P$-self-dual). Chiral non-reciprocal pairs turn on immediately at **`T = 4`, `D = 12`** (`[1, 2]` vs `[2, 1]`, because $h^+(12) = 2$ with fundamental unit norm $+1$).
   - Exact Selberg zeta factorization $Z_{\mathrm{PSL}(2,\mathbb{Z})}(s) = \det(I - \mathcal{L}_s)\det(I + \mathcal{L}_s)$ matches the direct Euler product over all `363` threads to `4.30e-5` ($s=2$), `7.95e-9` ($s=3$), and `2.28e-12` ($s=4$, referee $z_0=3/4, N=45$; producer $N=24$: `1.31e-10`).
   - **Exact $P$-even vs $P$-odd parity splitting of the entire weave:**
     - At $s = 1$: $\lambda_1(\mathcal{L}_1) = 1$ (Gauss invariant measure), $\lambda_2 = -0.303663002898733$ (GKW constant); $\det(I - \mathcal{L}_1) = 0$ (**$P$-even**) while $\det(I + \mathcal{L}_1) = 1.492576145438593$ (strictly nonzero in **$P$-odd**).
     - First $P$-odd Maass cusp eigenvalue: $r_1 = 9.533695261353558$ ($|\det(I + \mathcal{L})| = 1.74 \times 10^{-21}$, $|\det(I - \mathcal{L})| = 1.811$).
     - First $P$-even Maass cusp eigenvalue: $r_2 = 13.779751351890739$ ($|\det(I - \mathcal{L})| = 1.94 \times 10^{-17}$ in referee $N=55$; producer $N=42$: `13.779750879`, $|\det(I + \mathcal{L})| = 2.190$).
     - First Riemann zeta scattering zero ($s = 1/4 + i\gamma_1/2$, $\gamma_1/2 = 7.067362570867347$): lies strictly in **$P$-even** ($|\det(I - \mathcal{L})| = 8.55 \times 10^{-25}$ vs $|\det(I + \mathcal{L})| = 1.681$).
2. **E2 (Non-Orientable $\det = -1$ Classes & Signed-Seed $2T$ Explosion):**
   - Exact count of primitive $\det = -1$ hyperbolic classes for $|\mathrm{tr}| \le 30$: **`79`**. All **`7 / 7`** with square trace $\le 50$ (`[1]`/`m000` $\to$ `m004` $T=3$, `[2]` $\to$ $T=6$, ..., `[6]` $\to$ $T=38$) form an **exact bijection** with the `7` $P$-self-dual classes of $\mathrm{PSL}(2, \mathbb{Z})$!
   - Among signed-seed bundles $-u^{2k}$: `m004` (`+LR`), `m003` (`-LR`), `+(LR)^2`, `-(LR)^4` each have `Epi(2T) = 48` (`2` Aut-orbits), `-(LLR)^2` and `-(LLRR)^2` have **`0`**, while **`m207 = -(LR)^2`** (`H_1 = Z (+) Z/3 (+) Z/3`) explodes 5-fold to **`Epi(2T) = 240` (`10` Aut-orbits)**!

### Arc F — Grothendieck *Dessins d'Enfants* & Chevalley–Weil Homology Across the Whole Ladder (`R1`, `FK7`, `FK14`)
1. **F1 (Complete Census of Transitive *Dessins d'Enfants* = Subgroups of $\mathrm{PSL}(2, \mathbb{Z})$ up to Conjugacy, $d = 1..8$):**
   - Exact conjugacy-class sequence (independently confirmed by Hall recursion + Burnside + rooted Schreier coset graphs): **`[1, 1, 2, 2, 1, 8, 6, 7]`** (rooted index-$d$ subgroup counts `M(1..8) = [1, 1, 4, 8, 5, 22, 42, 40]`).
   - **Exact structural thresholds in the universal dessin lattice:**
     - **`d = 6`**: first clean torsion-free dessins (`3`), first positive-genus subgroup (`g = 1`, commutator subgroup $\Gamma'$ / $C_6$ quotient alongside regular $S_3$).
     - **`d = 7`**: **ZERO chiral dessins exist for $d \le 6$!** Chirality (`chiral = 4`, two mirror pairs) AND non-trivial $\mathrm{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})$ multi-dessin passports turn on simultaneously at **`d = 7`**, whose **very first chiral Galois orbit has monodromy $\mathrm{PSL}(2, 7)$ (order 168)** (`passport [[3,3,1],[2,2,1,1,1],[7]]`, alongside `AGL(1, 7)` order `42`)!
     - **`d = 8`**: 4-dessin passport splits into 2 achiral `PGL(2, 7)` (`336`) + 1 chiral mirror pair `GL(2, 3)` (`48`, Bolza)!
2. **F2 (Unconditional `FK7` + `FK14` Chevalley–Weil Theorem Across Regular Covers):**
   - Across the **entire finite-rung ladder** ($C_1, C_2, C_3, S_3, A_4, S_4, A_5$): **$g = 0$ and $H_1 = 0$ identically**!
   - Crossing $N \ge 6$ turns on exact conjugate-pair irreducible $G$-modules ($\langle\chi_{H_1}, \chi_{H_1}\rangle = 2$ on all three, verified via exact Burnside–Dixon–Schneider character tables and cyclotomic Chevalley–Weil):
     - $X(6) = \mathrm{PSL}(2, \mathbb{Z}/6)$ (`|G|=72, N=6, g=1`): $H^{1,0} = \mathbf{1}$, $H_1 = \mathbf{1} \oplus \overline{\mathbf{1}}$.
     - Bolza $\mathrm{GL}(2, \mathbb{F}_3)$ (`|G|=48, N=8, g=2`): $H^{1,0} = \mathbf{2}$, $H_1 = \mathbf{2} \oplus \overline{\mathbf{2}}$.
     - Klein $\mathrm{PSL}(2, \mathbb{F}_7)$ (`|G|=168, N=7, g=3`): $H^{1,0} = \mathbf{3}$, $H_1 = \mathbf{3} \oplus \overline{\mathbf{3}}$.
   - **Deck-gauging law (`FK7`):** Across **all 10 regular covers**, `dim H_1^G = 0` identically! Gauging the deck group kills 100% of first homology on every regular cover of $\mathrm{PSL}(2, \mathbb{Z})$; nontrivial homology survives ONLY when the deck group is kept (`FK7`).

### Arc G — Emergent $C^*$-Algebras, Ordered $K_0$-Dimension Groups & KMS Phase Transitions (`PF1–PF2`, `FK15`, `FK16`)
1. **G1 (Ordered $K_0$-Dimension Groups & Cuntz–Krieger KMS Temperatures Across $d = 2, 3, 4$):**
   - All 6 unimodular irreducible Pisot substitutions (`Fibonacci`, `Silver`, `Bronze`, `Tribonacci`, `SilverTribo`, `Tetranacci`) yield purely algebraic $K_0 \cong \mathbb{Z}^d$, zero $p$-adic denominators, **zero infinitesimal subgroup** (`inf_rk = 0`), unique trace $u_{\text{PF}}$, and unique Cuntz–Krieger KMS$_{\beta_c}$ state at $\beta_c = \ln \lambda_{\text{PF}}$ (`0.481212`, `0.881374`, `1.194763`, `0.609378`, `0.934845`, `0.656256`).
   - Automatic non-unimodular/singular sequences (`PeriodDoubling`, `ThueMorse`, `RudinShapiro`) all lock to $\beta_c = \ln 2 = 0.69314718$, acquire 2-adic localization, and open nontrivial infinitesimal subgroups (`inf_rk = 1` for PeriodDoubling, `inf_rk = 2` for RudinShapiro). Cold-room referee SNF refined `PeriodDoubling` to exact direct-limit abelian group $K_0 \cong \mathbb{Z}[1/2] \oplus \mathbb{Z} \subsetneq \mathbb{Z}^2[1/2]$ (unit eigenvalue $\lambda_2 = -1$ leaves the infinitesimal summand unlocalized), whereas `RudinShapiro` has $K_0 \cong \mathbb{Z}[1/2]^3$.
2. **G2 (Bost–Connes & Connes–Marcolli $\mathrm{GL}_n$-Hecke KMS Phase Transitions Across $n = 1, 2, 3, 4$):**
   - Directly from the non-invertible integer update semigroup $M_n^+(\mathbb{Z}) / \mathrm{GL}_n(\mathbb{Z})$ (exact sublattice / HNF coset counts $a_n(m)$ verified by 3 disjoint methods including brute-force subgroup enumeration, $q$-Pascal recursion, and Gaussian $q$-binomials):
     - Exact partition function $Z_{\mathrm{GL}_n}(\beta) = \sum_{m \ge 1} a_n(m) m^{-\beta} = \prod_{j=0}^{n-1} \zeta(\beta - j)$ verified at both $\beta = n + 6$ (`< 6.8e-12`) and out-of-sample $\beta = n + 4$ (`< 1e-11` at $M=1000$).
     - Exact prime-$p$ coset count $a_n(p) = |\mathbb{P}^{n-1}(\mathbb{F}_p)|$ (at $p = 2$: `1, 3, 7, 15` = exact parity counts $2^n - 1$ for $n = 1, 2, 3, 4$!).
     - Exact pole ladder `{1, ..., n}` with critical inverse temperature **$\beta_c(n) = n$**, exact residue $\prod_{m=2}^n \zeta(m)$ (`1.0, 1.644934, 1.977304, 2.140082`), and zero-parameter spontaneous symmetry breaking for $\beta > n$ ($\hat{\mathbb{Z}}^\times$ at $n=1$; modular curve $Y(1)$ with $\mathrm{GL}_2(\hat{\mathbb{Z}})$ at $n=2$; $\mathrm{GL}_n(\hat{\mathbb{Z}})$ at $n=3, 4$) — emerging **before any 3-manifold or Lagrangian is introduced**.

---

## 3. Last Word Per Arc in the Object's Own Terms (Author's Criterion, `56fbac2be` / `M89`)

Restated strictly in each object's own terms (no physics-selection yardstick):

- **Arc A:** **No new behaviour from $d = 2$ on** for unimodular Pisot linear-complexity $(d-1)k+1$ substitutions (all ranks $d = 2, 3, 4$ support them); **new behaviour at $d = 3$** (matrix-identical substitutions split by word order); **new behaviour at $d = 8$ and $d = 16$** in Cayley–Dickson (`G_2` derivation lock from $d = 8$ on, Moufang/alternativity failure + `168` zero divisors at $d = 16$, no new derivation dim from $d = 8$ on by Schafer); **no new behaviour from $n = 2$ on** in the braid even/odd unimodularity dichotomy ($\det H_n(-1) = 0$ even, $1$ odd).
- **Arc B:** **No new behaviour from $g = 1$ on** in symplectic Heisenberg preservation ($\mathrm{Sp}(2g, \mathbb{Z})$ fixes $H_g(p)$ at every even $n = 2g$, refining `B1680`); **new behaviour at $G = A_5$ ($n = 2$)** in product replacement (`19 = 10 + 9` split by Higman commutator order); **no new behaviour from $p = 5$ on** in the $H(p)$ prime tower (`fix_C3 = 0` and negative halving defects for all $p \ge 5$, uniquely vanishing at $p = 3$).
- **Arc C:** **New behaviour on adding swap/isotrace edges** to the coupled $X_{\text{gen}}$ graph (breaking length-parity bipartiteness and opening walk gap `0.17712`, with `LR` at rank `69/69`); **no new behaviour from $S_3$ on** in subgroup-projector `PF5` multiplicity (every subgroup conjugacy class yields an exact fixed point).
- **Arc D:** **New behaviour at $n = 3$** (outer Torelli $\tau_1(\mathrm{IO}_n)$ turns on from `0` at $n = 2$ to `6` at $n = 3$ and `20` at $n = 4$, separating matrix-identical $d = 3$ substitutions); **no new behaviour from $n = 3$ on** in the $\mathrm{Hom}(H, \Lambda^2 H) = \mathrm{Inn} \oplus \ker(\mathrm{tr})$ direct-sum split.
- **Arc E:** **New behaviour at $T = 4$ ($D = 12$)** (first chiral non-reciprocal geodesic pair in $\mathrm{PSL}(2,\mathbb{Z})$) and at **$m207 = -(LR)^2$** (`Epi(2T)` jumps `48 -> 240`); **no new behaviour from $s = 1$ on** in Mayer's exact $P$-even/$P$-odd factorization $\det(1 - \mathcal{L}_s)\det(1 + \mathcal{L}_s)$ across the tested range.
- **Arc F:** **New behaviour at $d = 6$** (first $g = 1$ and clean dessins), **at $d = 7$** (first chiral dessins and nontrivial $\mathrm{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})$ orbits, led by `PSL(2, 7)`), and **at $N \ge 6$** in regular covers ($H_1 = \rho \oplus \bar{\rho}$ turns on as `1+1bar`, `2+2bar`, `3+3bar` while deck-gauged $H_1^G = 0$ identically across all 10 covers); **higher degrees $d \ge 9$ and covers $N \ge 9$ remain open**.
- **Arc G:** **No new behaviour from $d = 2$ on** for unimodular Pisot $K_0 = \mathbb{Z}^d$ (`inf_rk = 0`, unique KMS $\beta_c = \ln\lambda_{\text{PF}}$); **new behaviour on non-unimodular/singular substitutions** (2-adic localization and nonzero infinitesimal rank `1, 2`, with SNF refining `PeriodDoubling` to $\mathbb{Z}[1/2]\oplus\mathbb{Z}$); **no new behaviour from $n = 1$ on** in the $\mathrm{GL}_n$-Hecke partition-function law $Z_{\mathrm{GL}_n}(\beta) = \prod_{j=0}^{n-1}\zeta(\beta - j)$ with critical pole $\beta_c = n$.

0 of 19.
