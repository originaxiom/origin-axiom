# Card A2-V1 — Pre-Registered Expectations: Listening Further to Voice 1 Up the 3-Adic Markoff Tower (`M95`, `0 of 19`)

- **Seat:** `agy-002` (`fam3-v1-high-03`), branch `agy-002/verify`
- **Date:** `2026-12-02`
- **Protocol:** Expectations committed **prior** to running any computation at Markoff mod `729` (`n = 6`), mod `2,187` (`n = 7`), or higher (`n >= 8`). Strictly data-free, object-terms only, **no Claim Card**, **0 of 19** (per `M95` and the author's pure-listening rule).

---

## 1. Exact Dual Modulus Convention & Baseline (`n = 1..5`, Already in Voice 1)

Because every point on the trace Markoff orbit of $(3, 3, 3) \pmod{3^{n+1}}$ writes uniquely as $(x, y, z) = (3a, 3b, 3c)$ with $(a, b, c) \pmod{3^n}$ solving $a^2 + b^2 + c^2 \equiv 3 a b c \pmod{3^n}$ (starting at $(1, 1, 1)$), every level is indexed unambiguously by **both** moduli:

| Level `n` | Markoff mod `3^n` | Trace mod `3^{n+1}` | Orbit size `8 * 9^{n-1}` | Voice 1 status |
|---:|---:|---:|---:|---|
| `1..5` | `3, 9, 27, 81, 243` | `9, 27, 81, 243, 729` | `8, 72, 648, 5832, 52488` | Baseline (`voice1_3adic_bridge.py`) |
| **`6`** | **`729`** | **`2,187`** | **`472,392`** | **New run (full orbit, BFS, `M_a`, global & new-fiber spectra)** |
| **`7`** | **`2,187`** | **`6,561`** | **`4,251,528`** | **New run (full orbit, BFS, `M_a`, global & new-fiber spectra)** |
| **`8`** | **`6,561`** | **`19,683`** | **`38,263,752`** | **New run (`M_a` exact branching/weights/spectrum via direct 1D fiber count)** |

---

## 2. Pre-Registered Predictions (Derived Before Running `n >= 6`)

### A. 1-Coordinate Lumped Chain `M_a`: Exact Branching & Multi-Tier Weight Law (Falsifiable Prediction)
On $a = 1$, the conic $b^2 + c^2 - 3bc + 1 \equiv 0 \pmod{3^n}$ and Vieta jump $a' = 3bc - 1 = 3t - 1 \pmod{3^n}$ satisfy $(b - c)^2 \equiv t - 1$ and $(b + c)^2 \equiv 5t - 1 \pmod{3^n}$. Because $t \equiv 1$ or $2 \pmod 3$, one of $(t - 1, 5t - 1)$ is automatically a unit square $\equiv 1 \pmod 3$ and the other must be a square in $3\mathbb{Z}/3^{n-1}\mathbb{Z}$. Counting squares in $3\mathbb{Z}/3^m\mathbb{Z}$ ($m = n - 1$) yields:
$$S(m) = 1 + \sum_{k=1}^{\lfloor (m-1)/2 \rfloor} 3^{m - 1 - 2k}, \qquad \deg(a = 1) = 2 S(n - 1).$$
- **Prediction B1 (Branching degree does NOT simply double — it jumps to `22`, `62`, `184`):**
  - `n = 6` (Markoff mod `729`, trace `2,187`): **`22`** targets from $a = 1$ (NOT `16`!), with a **brand-new 3-tier weight hierarchy `36 : 54 : 108` (`2 : 3 : 6`)** in counts **`18 : 2 : 2`** (sum `972`), because the $v_3 = 4$ shell opens for the first time with weight `108` — *larger* than the two ramified endpoints of weight `54`!
  - `n = 7` (Markoff mod `2,187`, trace `6,561`): **`62`** targets from $a = 1$, weights **`36 : 108 : 162` (`2 : 6 : 9`)** in counts **`54 : 6 : 2`** (sum `2,916`).
  - `n = 8` (Markoff mod `6,561`, trace `19,683`): **`184`** targets from $a = 1$, **4-tier weights `36 : 108 : 162 : 324` (`2 : 6 : 9 : 18`)** in counts **`162 : 18 : 2 : 2`** (sum `8,748`).
- **Open listening question B2 (Uniformity across all states $a$ of $M_a$):** Does every state $a \in (\mathbb{Z}/3^n\mathbb{Z})^\times$ have the exact same branching degree and weight multiset as $a = 1$, or do different residue classes of $a$ (e.g. $a \bmod 9$ or $a^2 \bmod 27$) split into distinct branching profiles? We will check **all** states of $M_a$, not just $a = 1$.
- **Open listening question B3 (Cycles & new-fiber spectrum of $M_a$):** Global $\lambda_2(M_a)$ is expected to stay frozen at $(2 + \cos(2\pi/18))/3 = 0.9798975403$ (mod-27 $C_{18}$ bottleneck). We will compute the **new-fiber eigenvalues of $M_a$** (orthogonal to level $n - 1$) across $n = 2..8$ to listen to what $M_a$ does on its own new fibers!

### B. Orbit Size, Eccentricity, Distance Profile, and Local Cycles/Girth
- **Prediction E1 (Orbit size):** $|M_{3^n}| = 8 \cdot 9^{n-1}$ (`472,392` at `n = 6`, `4,251,528` at `n = 7`), with `0` cubic violations and `0` `L, R` escapes.
- **Open listening question E2 (Eccentricity & BFS shells):** Through `n = 5` (`52,488`), `ecc_from_111(T_V)` was `3, 8, 24, 24, 25`. Because the 3-regular Moore bound $\log_2(|M_{3^n}|)$ rises to `18.85` at `n = 6` and `22.02` at `n = 7` (approaching and soon overtaking the mod-27 bottleneck `24`), we listen openly to whether `ecc_from_111(T_V)` stays near `25`, begins growing linearly by `~3`–`4` per level (logarithmic in $|M_{3^n}|$), or shifts its shell distribution / mean distance / `W_sym` eccentricity!
- **Open listening question E3 (Graph girth & short cycles):** We will measure the exact shortest cycle length passing through `(1, 1, 1)` (and the cycle lengths of the Vieta-pair / 2-generator walks `(V_0 V_1)` etc.) at `n = 1..7` to see whether the 3-regular graph girth grows up the tower!

### C. Global and New-Fiber Spectra (`T_V` and `W_sym`)
- **Prediction S1 (Global bottleneck):** Global $\lambda_2(T_V) = 0.9865073342$ and $\lambda_2(W_{\text{sym}}) = 0.9898805006$ remain pinned by the mod-27 (`n = 3`) pullback, and $\lambda_{\min} = -1$ (bipartiteness? Wait — we will check exact bipartiteness / sign symmetry too!) remains invariant.
- **Open listening question S2 (New-fiber eigenvalue $\lambda_{\text{new}}(T_V)$ vs the Alon–Boppana / Ramanujan edge $2\sqrt{2}/3 = 0.9428090416$):**
  - At `n = 3, 4, 5`, $\lambda_{\text{new}}(T_V)$ dropped `0.98650733 -> 0.94534774 -> 0.93674103` (strictly below $2\sqrt{2}/3$).
  - By Alon–Boppana, if the local girth grows (approaching the 3-regular tree), $\liminf_{n \to \infty} \max(|\lambda_{\text{new}}^+|, |\lambda_{\text{new}}^-|) \ge 2\sqrt{2}/3 = 0.9428090416$. We listen openly at `n = 6` (`472,392`) and `n = 7` (`4,251,528`) to see:
    1. Does $\lambda_{\text{new}}(T_V)$ **turn back upward** toward $2\sqrt{2}/3$ from below, stay strictly below it, or rise above it?
    2. What does the **bottom** new-fiber eigenvalue $\lambda_{\text{new},\min}(T_V)$ do (symmetric around $0$, or asymmetric)?
    3. What do both top and bottom new-fiber eigenvalues of `W_sym` do, and does the `3/4` gap scaling $1 - \lambda_{\text{new}}(W_{\text{sym}}) = \frac{3}{4}(1 - \lambda_{\text{new}}(T_V))$ hold on the new fibers?

### D. Stopping Criterion (`M95`)
- We will explicitly name every feature that **changes** at `n = 6` (Markoff `729`), `n = 7` (Markoff `2,187`), and `n = 8` (Markoff `6,561`), and every feature that **stays**, and explicitly state whether `"nothing new from mod N on"` is reached or whether new behaviour is still emerging at the highest level reached.

0 of 19.
