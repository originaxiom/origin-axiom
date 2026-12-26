# Pre-Registered Expectations — P-950: All Paths Together When the Hole Is Closed

- **Status:** Research thought / campaign (`P-950`, strictly data-free, **0 of 19**, zero physics vocabulary).
- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`.
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `P-950`.

## The Question

In `B2103`, the once-punctured torus has an open hole ($\kappa = \operatorname{tr}([a, b]) = -2$, $x^2 + y^2 + z^2 = xyz$), and the all-paths sum satisfies McShane's identity $\sum_\gamma \frac{2}{1 + e^{\ell(\gamma)}} = 1$ on the 2D surface and Bowditch's identity $\sum = 0$ over two rounds of a closed odd history $H$ (with one round purely imaginary and non-zero).

Now **close the hole**:
1. On a 2D torus with **cone angle $\theta = 2\pi/n$** ($\kappa = -2\cos(\pi/n)$) or **geodesic boundary length $L$** ($\kappa = -2\cosh(L/2)$), what is the exact all-paths identity in terms of the Markoff tree coordinate $x^2 + y^2 + z^2 - xyz = 2 + \kappa$, and does Bowditch's local tree-telescoping law survive for arbitrary complex $\kappa \in \mathbb{C}$?
2. On a **3D closed odd history $M(H, n)$** closed along $T^{2n} = 1$ (`B2064`) across the whole family of short odd runs ($H \in \{LP, L^2 P, L^3 P, L^4 P, (LP)^3, L^5 P, \dots\}$) and closing orders $n = 1, 2, 3, 4, 5, 6, \dots, \infty$:
   - What is the exact rigid complex commutator trace $\kappa(H, n) = \operatorname{tr}(\rho([a, b]))$ and complex geodesic length $L_l(H, n)$ of the closed loop $l = [a, b]$?
   - For which $(H, n)$ does the closed-hole Markoff tree satisfy the Bowditch convergence (BQ) condition, and where does it break down?
   - When it converges, what does the generalized complex Tan–Wong–Zhang / Bowditch all-paths sum give after **one round** (`S_1`), after **two rounds** (`S_2`), and on **one side** of the axis of $H$ (`S_side`)? Does closing the hole keep the two-round cancellation `S_2 = 0`, or leave a non-zero remainder tied to $L_l(H, n)$?

## Pre-Registered Expectations (Before Code)

- **E1 (2D Exact Tree-Telescoping & Generalized McShane Law):**
  - On a 2D torus with geodesic boundary length $L > 0$ ($\kappa = -2\cosh(L/2) < -2$) or cone angle $\theta \in (0, 2\pi)$ ($\kappa = -2\cos(\theta/2) \in (-2, 2)$), the exact Tan–Wong–Zhang summand
    $$h(\ell;\; L) = \log\frac{e^{L/2} + e^{\ell}}{e^{-L/2} + e^{\ell}} = 2\operatorname{artanh}\!\left(\frac{\sinh(L/2)}{\cosh(L/2) + e^{\ell}}\right)$$
    (with $L = i\theta$ for a cone point, giving $2\arctan\frac{\sin(\theta/2)}{\cos(\theta/2) + e^{\ell}}$ — we will verify the exact factor $\ell$ vs $\ell/2$ and $L$ vs $L/2$ directly from hyperbolic trigonometry!) sums over all simple closed curves $\gamma$ to $L$ (resp. $\theta$), and its $L \to 0$ derivative recovers McShane's $\sum_\gamma \frac{2}{1 + e^{\ell(\gamma)}} = 1$ to `< 1e-12`.
  - Moreover, the **exact Markoff-node telescoping identity** holds algebraically for **arbitrary complex $\kappa \in \mathbb{C}$** (allowing direct complex evaluation on 3D closed orbifolds!).

- **E2 (3D Closed Odd Orbifold Holonomies $\kappa(H, n)$ & Critical Convergence Threshold):**
  - Across the family $H \in \{LP, L^2 P, L^3 P, L^4 P, (LP)^3, L^5 P\}$, as $n \to \infty$, the rigid complex commutator trace $\kappa(H, n) \to -2$ (the open-cusp value) and $L_l(H, n) \to 0$ at rate $O(1/n^2)$ (consistent with hyperbolic Dehn-surgery asymptotics).
  - On `LP`, the hyperbolic closed-hole branch exists for $n \ge 4$ (with $n = 3$ flat degenerate, $n = 1, 2$ spherical); on `(LP)^3`, for $n \ge 2$ ($n = 1$ flat degenerate); on `L^3 P`, `L^4 P`, `L^5 P`, we expect hyperbolic closed orbifolds even at small $n$ (and will test down to $n = 1$).
  - At large $n$ (near the open cusp), the Bowditch BQ-condition (`|x| > 2`, exponential growth along the tree) will hold; we expect a sharp critical threshold $n_{\text{crit}}(H)$ below which the Markoff tree loses BQ convergence (or enters the elliptic/flat regime).

- **E3 (Two-Round Cancellation vs Closed-Hole Remainder `S_1, S_2, S_side`):**
  - Because $H$ is an **odd** run (reversing orientation of the 3-orbifold $M(H, n)$), it conjugates the complex lengths of paths and sends $L_l \mapsto \overline{L_l}$ (or $-\overline{L_l}$ depending on the orientation sign of $l \mapsto l^{-1}$).
  - **Prediction:** Over **one round** of $H$, the closed-hole all-paths sum `S_1(H, n)` will be **purely imaginary** (matching `B2103` Theorem 3 as $n \to \infty$, once normalized by $L_l$!). Over **two rounds** of $H$, `S_2(H, n) = S_1 + \overline{S_1}` (wait: or `S_1 - \overline{S_1}` depending on whether $L_l$ is real, imaginary, or general complex!) — we explicitly test whether `S_2(H, n)` **cancels identically to `0`** for ALL hyperbolic $(H, n)$ where the sum converges, OR leaves a non-zero remainder proportional to $L_l(H, n)$ (or $2\pi i / n$)!
  - **Crucial falsifiable test:** On **one side** of the axis of $H$, we expect the normalized one-side sum $S_{\text{side}}(H, n) / L_l(H, n)$ to converge smoothly as $n \to \infty$ to `B2103`'s exact cusp shape (e.g. $\frac{1}{2\sqrt{3}}$ on `LP`), while at finite $n$ it takes a **rigid, real/complex finite-$n$ closed-orbifold value** determined solely by $(H, n)$!

- **E4 (Strict Scope & Zero-Trust Verification):**
  - Strictly data-free (`0 of 19`), zero physics vocabulary, every holonomy verified by direct matrix relations to `< 1e-13`, and every series checked for explicit truncation error bounds.
