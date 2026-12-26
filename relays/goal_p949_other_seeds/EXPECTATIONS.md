# Pre-Registered Expectations — P-949: What Do the Other Seeds Do?

- **Status:** Research thought / campaign (`P-949`, strictly data-free, **0 of 19**, zero physics vocabulary).
- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`.
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `P-949`.

## The Question

In `B2102` §7, every cyclic word (ring) in $\{a, b\}^+$ reduces uniquely by undoing the two moves $L, P$ to a **seed**: either the least seed `a` (zero self-intersections, no orientation memory — which generates all simple closed curves / Christoffel words), or a higher seed in which both `aa` and `bb` appear (`aabb`, `aaabb`, `aababb`, ...). The first seed that **remembers orientation** (`u` not cyclically equal to `u^rev`) is **`aababb`** (length `6`, `2` self-intersections, where swapping `a <-> b` equals reading backwards).

**What do the other seeds do — across the entire family of all primitive cyclic words up to length `10` (and seeds up to length `10`) — under:**
1. **Combinatorics & dynamics under closed runs $H$:** exact census of seeds by length, self-intersection number $i(\gamma, \gamma)$, orientation memory, swap symmetry, and asymptotic word-length ratio $|H^k(u)| / |H^k(a)|$?
2. **Hyperbolic traces and linear representations ($\mathrm{SL}_2$ vs $\mathrm{SL}_3$ vs finite groups):** can any $\mathrm{SL}_2(\mathbb{C})$ trace / hyperbolic length ever distinguish a chiral seed (`aababb`) from its reverse (`aabbab`), and what is the **exact minimum linear dimension $d$** where orientation memory splits the spectrum?
3. **Higher-seed all-paths sums on the hyperbolic punctured torus (`P-949` $\times$ `B2103`):** on a punctured torus with Markoff triple $(x, y, z)$, the $\mathrm{GL}_2(\mathbb{Z})$-orbit of seed `a` satisfies McShane's constant identity $\sum_{\gamma \in \mathcal{O}(a)} \frac{2}{1 + e^{\ell(\gamma)}} = 1$ (independent of $(x, y, z)$!). What happens to the exact same sum $\Phi_u(x, y, z) = \sum_{\gamma \in \mathcal{O}(u)} \frac{2}{1 + e^{\ell(\gamma)}}$ over the $\mathrm{GL}_2(\mathbb{Z})$-orbit of a higher seed $u \in \{\text{aabb}, \text{aaabb}, \text{aababb}, \dots\}$? Does it converge, is it constant over Teichmüller space or a non-constant Teichmüller function, and where does it attain its extremum?

## Pre-Registered Expectations (Before Code)

- **E1 (Exact Seed Census & Asymptotic Growth Law):**
  - Across all primitive cyclic words in $\{a, b\}^+$ up to length `10`, undoing $L, P$ produces a unique seed (except for `ab`, which undoes to `a` or `b`).
  - Self-intersection number $i(u, u) = 0$ holds **if and only if** the seed is `a`; the first chiral (orientation-remembering) seed pair is uniquely `{aababb, aabbab}` at length `6` (`i = 2`), followed by chiral seeds at lengths `7, 8, 9, 10`.
  - Under iteration of any hyperbolic run $H$ (Perron–Frobenius eigenvalue $\lambda(H) > 1$), the word-length ratio $|H^k(u)| / |H^k(a)|$ converges to a finite algebraic constant depending only on the abelianization $(p, q)$ of $u$ (specifically $p + q \cdot (\text{eigenvector ratio})$) — wait: **we test whether higher seeds have strictly larger or identical abelianized length ratios compared to simple curves of the same $(p, q)$!** (Because $L, P$ act on positive words with ZERO cancellation, $|H^k(u)|$ depends **ONLY** on the abelianization $(p, q)$ of $u$!! Wait — let's check if that's an exact identity: on positive words $\{a, b\}^+$, $L$ and $P$ NEVER cancel letters, so $|w(u)|$ is **strictly linear** in the letter counts $(n_a(u), n_b(u))$! Let's verify that exact invariance!)

- **E2 (Hyperelliptic Blindness in $\mathrm{SL}_2$ & Exact Rank-3 Threshold):**
  - Because the hyperelliptic involution $\iota: (a, b) \mapsto (a^{-1}, b^{-1})$ satisfies $\iota(u) = (u^{\text{rev}})^{-1}$ and $\operatorname{tr}(M^{-1}) = \operatorname{tr}(M)$ for all $M \in \mathrm{SL}_2(\mathbb{C})$, **every** chiral seed pair `{u, u^rev}` (including `aababb` vs `aabbab` and all length `7..10` chiral seeds) has **IDENTICAL** Fricke trace polynomials $\operatorname{tr}_2(u) \equiv \operatorname{tr}_2(u^{\text{rev}}) \in \mathbb{Z}[x, y, z, \kappa]$! Hence **no 2D or 3D $\mathrm{SL}_2(\mathbb{C})$ hyperbolic length can ever detect orientation memory of any seed!**
  - In **$\mathrm{SL}_3(\mathbb{C})$**, $\operatorname{tr}(M^{-1}) \neq \operatorname{tr}(M)$ generically, so we predict that **`d = 3` is the exact minimum matrix dimension** where $\operatorname{tr}_3(\text{aababb}) \neq \operatorname{tr}_3(\text{aabbab})$ (and generically $\operatorname{tr}_3(u) \neq \operatorname{tr}_3(u^{\text{rev}})$ for chiral seeds!), and we will check whether `aababb` vs `aabbab` are conjugate or split in finite groups ($S_4, A_5, \mathrm{PSL}_2(\mathbb{F}_7)$)!

- **E3 (Higher-Seed All-Paths Sums $\Phi_u(x, y, z)$ on Teichmüller Space — Constant or Non-Constant?):**
  - For higher seeds (`aabb`, `aaabb`, `aababb`), the $\mathrm{GL}_2(\mathbb{Z})$-orbit $\mathcal{O}(u)$ consists of non-simple geodesics whose lengths $\ell(\gamma)$ grow faster than simple curves (by roughly a factor of `2` for `aabb` since `aabb` has twice the abelianization of `ab`!), so $\Phi_u(x, y, z) = \sum_{\gamma \in \mathcal{O}(u)} \frac{2}{1 + e^{\ell(\gamma)}}$ **converges rapidly** (in fact faster than McShane's series for `a`!).
  - **Key falsifiable test:** Unlike McShane's constant `1` for seed `a`, we predict that $\Phi_u(x, y, z)$ for `u = aabb`, `aaabb`, `aababb` is **NOT constant** over the Markoff surface $x^2 + y^2 + z^2 = xyz$ — it is a genuine, non-constant, $\mathrm{GL}_2(\mathbb{Z})$-invariant real function on the moduli space of the punctured torus, attaining a sharp extremum at the symmetric point $(x, y, z) = (3, 3, 3)$! (If it turns out to be constant — e.g. a hidden generalized McShane/Mirzakhani identity! — that would be an extraordinary surprise!)

- **E4 (Strict Scope):** Strictly data-free (`0 of 19`), zero physics vocabulary, whole-family census with zero knob-tweaking.
