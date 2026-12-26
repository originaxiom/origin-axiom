# High-Stakes Goal Plan & Pre-Registered Expectations (`A2-OPEN-HOLE-AND-SEEDS`)

- **Seat / branch:** `agy-002` (`fam3-v1-high-03`), `agy-002/verify`
- **Target leads (all data-free, `0 of 19`):** `P-945`, `P-946`, `P-949`, `P-950` (following `origin/main @ 0cde385f0`, `B2102`, `B2103`, `sm3 M62`, `cld-fermat K14`, `chat1 A174`, `agy-exp P-947`).
- **Protocol & Guardrails:**
  - Committed **BEFORE** writing or executing any Python code for Phases 1–4.
  - Strictly **`0 of 19`** (zero empirical values, zero physics vocabulary in all probes — Guardrail 9).
  - Strictly **`ZERO_NON_RELAY_DIFFS`** (all files live under `relays/`).
  - Whole-family ensembles (Guardrail 10), zero knob-tweaking (Guardrail 11), direct matrix/chord computations verified to `< 1e-12` (Guardrail 2), mandatory Haar unitary basis-scrambling tests (Guardrail 3), and a zero-trust independent referee audit script (Guardrail 6).

---

## 1. Research Architecture (Four Interlocking Pure-Math Phases)

### Phase 1 — Complete Seed Atlas, Self-Intersection Invariance & Turaev Cobracket Cancellation (`P-949`, `P-946`)
- **Ensemble:** All primitive cyclic binary words (necklaces over $\{a, b\}$) of lengths $L = 1 \dots 10$, plus all minimal positive $\{L, P\}$-seeds up to length `10` (and up to `12` for Class III/IV symmetry thresholds).
- **Zero-parameter canonical quantities computed:**
  1. Exact positive-history reduction under $L^{-1}: (a, ba) \mapsto (a, b)$ and $R^{-1}: (ab, b) \mapsto (a, b)$ (using the free-monoid Nielsen/Euclidean reverse moves on cyclic words) to partition all cyclic words into disjoint $\{L, P\}^*$-seed trees and extract every **minimal positive seed**.
  2. Exact **minimum geometric self-intersection number** $i([\gamma])$ on the once-punctured torus $\Sigma_{1,1}$, computed by TWO independent algorithms: (a) exact cyclic chord-linking / Whitehead-diagram boundary-order count on the universal cover boundary $\partial \widetilde{\Sigma}_{1,1}$, and (b) exact pair-counting of linked conjugates in $F_2 = \langle a, b \rangle$ (Cohen–Lustig algorithm).
  3. Exact Klein-4 symmetry classification under $\langle \mathrm{Rev}, P \rangle$ (Class I: both; Class II: `Rev` only; Class III: `P o Rev` only; Class IV: trivial stabilizer).
  4. Exact **Turaev Lie cobracket** $\delta([\gamma]) \in \Lambda^2(\mathbb{Z}\hat{\pi}_{\neq 1})$ on $\Sigma_{1,1}$ for every minimal seed up to length `10`, printing the raw signed list of all self-crossings, which opposite-sign pairs cancel, and the net non-cancelling wedge sum; plus verification of $\delta(\varphi(\gamma)) = \det(\varphi)(\varphi \otimes \varphi)\delta(\gamma)$ under $L$ and $P$.

### Phase 2 — Rank Threshold ($N = 1, 2, 3, 4$) for Seed Chirality & Hole-Orientation Coupling (`P-949`, `P-946`)
- **Ensemble:** All ranks $N \in \{1, 2, 3, 4\}$; all minimal seeds up to length `10`; matrix groups $\mathrm{SU}(N)$, $\mathrm{SO}(N)$, $\mathrm{SL}_N(\mathbb{R})$, $\mathrm{SL}_N(\mathbb{C})$.
- **Zero-parameter canonical quantities computed:**
  1. Reversal trace asymmetry $\Delta_N(w; A, B) = \operatorname{tr}(\rho(w)) - \operatorname{tr}(\rho(w^{\mathrm{rev}}))$ with mandatory Haar unitary conjugation scrambling $(A, B) \mapsto (U A U^\dagger, U B U^\dagger)$ (`< 1e-12` invariance).
  2. Exact algebraic relation between `aababb`'s skew trace $J_3(A, B) = \operatorname{tr}(A^2 B A B^2) - \operatorname{tr}(A^2 B^2 A B)$ and the commutator orientation invariant $\tau_-(A, B) = \operatorname{tr}([A, B]) - \operatorname{tr}([B, A])$ in $\mathrm{SL}_3(\mathbb{C})$, $\mathrm{SU}(3)$, $\mathrm{SO}(3)$, and $\mathrm{SL}_3(\mathbb{R})$.
  3. Exact evolution of $\Delta_3(\varphi(w))$ under iterated moves $L^k$, $(LP)^k$, $(L^2 P)^k$.

### Phase 3 — Non-Abelian Dynamics While a History Goes On: Compact $\mathrm{SU}(2)$ Fricke Sphere $S^2_\kappa$ Across $\kappa \in (0, 4]$ (`P-945`)
- **Ensemble:** All `10` canonical cyclic runs $w \in \{L, P\}^*$ up to length `6` (both odd and even), swept across a dense grid of the hole invariant $\kappa = 2 + \operatorname{tr}([A, B]) \in (0, 4]$ (from cusp $\kappa \to 0^+$ to closed flat torus $\kappa = 4$).
- **Zero-parameter canonical quantities computed:**
  1. Exact polynomial automorphism $\Phi_w: S^2_\kappa \to S^2_\kappa$ derived directly from $2 \times 2$ matrices and verified to preserve $\kappa$ and Goldman's symplectic 2-form $\omega_G = \frac{dx \wedge dy}{2z - xy}$ to `< 1e-12`.
  2. Exact fixed points and period-2 orbits on $S^2_\kappa$ as functions of $\kappa$, together with their linearized Jacobian trace $\operatorname{tr}(D\Phi_w)$ (identifying exact algebraic bifurcation values $\kappa^*$ where elliptic fixed points appear/disappear!).
  3. Ensemble-averaged finite-time Lyapunov exponent curve $\bar{\lambda}_w(\kappa)$ and fraction of phase-space area in elliptic islands vs. chaotic sea, compared against the closed flat-torus limit $\lambda_{\text{flat}}(w) = \ln \rho(M_w)$.

### Phase 4 — Exact Proof & Continuous Complex Continuation of the Open-to-Closed TWZ/Bowditch Bridge (`P-950`, `B2103`)
- **Ensemble:** Canonical hyperbolic odd runs (`LP`, `L^2P`, `L^3P`, `L^4P`, `L^2PLP`, `(LP)^3`, `(LP)^5`) and even run (`LPLP`).
- **Zero-parameter canonical quantities computed:**
  1. Exact complex fixed-point deformation curve $(x_w(\kappa), y_w(\kappa), z_w(\kappa))$ parameterized by the complex commutator holonomy $\mathcal{L}_{\text{mer}} \in \mathbb{C}$ (where $\kappa = 2 - 2\cosh(\mathcal{L}_{\text{mer}}/2)$) from the open cusp ($\mathcal{L}_{\text{mer}} = 0$) to:
     - real geodesic boundary lengths ($\mathcal{L}_{\text{mer}} = L > 0$),
     - longitude cone/Dehn fillings ($\mathcal{L}_{\text{long}} = 2\pi i / n$, `sm3 M62`), and
     - **general $(p, q)$ closed hyperbolic Dehn fillings** ($p \mathcal{L}_{\text{mer}} + q \mathcal{L}_{\text{long}} = 2\pi i$, $p \neq 0$)!
  2. High-precision numerical evaluation (using exact Bowditch/Markoff tree recursion to trace cutoff) of the one-sided Tan–Wong–Zhang / Mirzakhani sum
     $$S_{\text{side}}(w; \mathcal{L}_{\text{mer}}) := \sum_{\gamma \in \text{one side}} \log\!\left(\frac{e^{\mathcal{L}_{\text{mer}}/2} + e^{\ell_\gamma}}{e^{-\mathcal{L}_{\text{mer}}/2} + e^{\ell_\gamma}}\right)$$
     compared directly against the exact complex holonomy of the **longitude** $\mathcal{L}_{\text{long}}(w; \mathcal{L}_{\text{mer}})$ to `< 1e-10`.

---

## 2. Pre-Registered Expectations & Disagreement / Silence Criteria

| ID | Pre-Registered Expectation (Before Running Any Code) | What Would Falsify / Count as Disagreement or Baseline Silence |
|---|---|---|
| **E1 (Phase 1)** | Every simple (`i = 0`) cyclic word reduces to the unique least seed `a` (or `b`). Every minimal seed $s$ has exact geometric self-intersection $i(s)$ invariant under all $w \in \{L, P\}^*$, while word length grows exponentially. `aabb` has $i = 1$ (Class I) and `aababb` has $i = 2$ (unique shortest Class III seed). | Any non-simple word reducing to `a`, any violation of $i(\varphi(s)) = i(s)$, or a shorter Class III seed than length 6. |
| **E2 (Phase 1)** | Turaev's cobracket $\delta(s)$ vanishes on every simple seed ($i = 0$). On `aabb` ($i = 1$), $\delta$ is either zero (if the single crossing splits into a boundary/trivial or symmetric loop pair) or non-zero; on `aababb` ($i = 2$), $\delta$ explicitly exhibits either cancellation or non-zero chiral remainder, and satisfies $\delta(\varphi(s)) = \det(\varphi)(\varphi \otimes \varphi)\delta(s)$ identically. | Any failure of the equivariance sign $\det(\varphi)$ or disagreement between the two independent chord/Cohen–Lustig intersection counters. |
| **E3 (Phase 2)** | $\Delta_N(w) \equiv 0$ identically (`< 1e-12`) for ALL words at $N = 1$ and $N = 2$. At $N = 3$, $\Delta_3(w) \neq 0$ turns on for the first time with unique shortest positive witness `aababb`. Wait — we explicitly test whether $J_3(A, B)$ is **identically proportional** to $\tau_- = \operatorname{tr}([A, B]) - \operatorname{tr}([B, A])$ (or whether $J_3 \neq 0$ even on $\mathrm{SO}(3)$ where $\tau_- = 0$!). | If $N = 2$ ever gives $|\Delta_2| > 10^{-12}$, or if a word shorter than length 6 gives $|\Delta_3| > 10^{-12}$. Finding whether $J_3$ vanishes on $\mathrm{SO}(3)$ vs. stays non-zero is an open measurement we pre-register as **unknown prior to running**. |
| **E4 (Phase 3)** | On $S^2_\kappa$, as $\kappa$ moves down from $4$ (flat torus, uniform Anosov with $\lambda = \ln\rho(M_w)$) into $(0, 4)$, the area-preserving map $\Phi_w$ preserves $\kappa$ and $\omega_G$ to `< 1e-12`. We expect $\bar{\lambda}_w(\kappa)$ to depart from $\ln\rho(M_w)$ and check whether elliptic fixed points / KAM islands appear at exact algebraic values of $\kappa^*$ (specifically testing whether $\lambda_w(\kappa) \to 0$ as $\kappa \to 0^+$ or stays bounded away from $0$, and whether `LP` stays globally chaotic or develops stable islands). | **Baseline silence** if $\bar{\lambda}_w(\kappa)$ is featureless and strictly monotonic with zero elliptic islands across all 10 runs; **structural finding** if sharp algebraic bifurcations $\kappa^*$ create stable elliptic islands or exact rational cone-angle resonances. |
| **E5 (Phase 4)** | Along the entire complex deformation curve of every hyperbolic odd run, the one-sided Tan–Wong–Zhang sum equals **exactly** $\pm \mathcal{L}_{\text{long}}$ (up to a fixed universal sign/factor of $2$ determined by the exact normalization of the log kernel) to `< 1e-10`. Consequently: (a) at the open cusp ($\mathcal{L}_{\text{mer}} \to 0$), dividing by $\mathcal{L}_{\text{mer}}$ recovers Bowditch's $1/\tau_{\text{cusp}}$ (or $\tau_{\text{cusp}}$); (b) at longitude filling (`sm3 M62`), $\mathcal{L}_{\text{long}} = 2\pi i / n$ reproduces $2\pi i / n$ analytically; (c) at **general $(p, q)$ closed hyperbolic Dehn fillings** ($p \neq 0$), $\operatorname{Re}(\mathcal{L}_{\text{long}}) \neq 0$, proving that closing the 3-manifold does **NOT** generically turn "how much" into "how many" — only longitude filling does! | Any discrepancy $> 10^{-9}$ between $S_{\text{side}}$ and the exact complex holonomy $\mathcal{L}_{\text{long}}$, or finding $\operatorname{Re}(S_{\text{side}}) = 0$ on general $(p, q)$ closed fillings with $p \neq 0$. |
