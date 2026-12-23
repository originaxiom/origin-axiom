# M104 — Blind Law Discovery for the Four Bounded Level-4 Waves of B2041

**Seat:** `agy-002` (`agy-002/verify`, strictly `0 of 19`, `ZERO_NON_RELAY_DIFFS`)  
**Card:** `M104` (`origin/main` @ `ac2dc2ab0`, P-889; sealed `main` answer SHA-256 `370dca01af5a7f67fd7df3bf6f4ca2cf884f62577d977be294430ea21b1a9179`)  
**Pre-Registration:** [`EXPECT_M104.md`](./EXPECT_M104.md) committed first at `4597f022d` (`sha256: 5f46063e34ae0a935bf5d53cfc6da1be2536b67b078be86dd856159536992839`).  
**Blindness:** Zero `main` pages, audits, or commits newer than `M104` (`ac2dc2ab0`) were read prior to pushing this report. All Fourier coefficients were computed from scratch by our own solver [`m104_extract.py`](./m104_extract.py) (importing only our own `relays/a2_w1_dirac_derivations/a2_w1_b2041.py`).

---

## 1. Executive Answer: The Law and the Object It Points To

### The Object
All four bounded level-4 Dirac zero modes (`2'' x no. 15`, `2' x no. 18`, and the `3 x no. 13` pair) are **Shimura–Waldspurger half-integral-weight lifts** pointing to **one single rational elliptic curve** base-changed to $K = \mathbb{Q}(\sqrt{-3})$ — and its conjugate pair of quadratic twists by $\pm\sqrt{-3}$:

- **Rational elliptic curve (isogeny class `24a`, Cremona `24a4` — corrected label note per M107):**
  $$E:\quad y^2 = x^3 - x^2 + x, \qquad [0, -1, 0, 1, 0], \qquad j(E) = \frac{2048}{3}, \qquad N_{\mathbb{Q}}(E) = 24,$$
  which is isogenous to Cremona `24a1` (`[0, -1, 0, -4, 4]`, $j = 35152/9$) and shares the exact same $L$-function and $\mathbb{Q}$-Hecke eigenvalues $a_5 = -2,\; a_7 = 0,\; a_{11} = 4,\; a_{13} = -2,\; a_{19} = -4,\; a_{23} = -8,\; a_{31} = 8,\; a_{37} = 6,\; a_{43} = 4$.
- **Base change to $K = \mathbb{Q}(\sqrt{-3})$:** $E/K$ has conductor ideal `[24, 16; 0, 8]` (norm $192$), with split-prime eigenvalues $a_{\pi}(E/K) = a_p(E)$ ($a_{\pi_7} = 0$, $a_{\pi_{13}} = -2$, $a_{\pi_{19}} = -4$) and inert-prime eigenvalues $a_{(p)}(E/K) = a_p(E)^2 - 2p$ ($a_{(5)} = (-2)^2 - 10 = -6$). Over $K$, `24a1` and its $-3$-quadratic twist `48a1` ($y^2 = x^3 + x^2 + x$) become isomorphic because $-3 = (\sqrt{-3})^2$ is a square in $K$.
- **Exact assignment of all four bounded waves:**
  1. **`2'' x no. 15`** (1 wave): Shimura–Waldspurger lift of $E / K = 24a1/K$ ($\delta = +1$, base frequency $2\kappa_0 = +1$).
  2. **`2' x no. 18`** (1 wave): Complex-conjugate lift ($\delta = -1$, $2\kappa \mapsto -2\kappa$, base frequency $2\kappa_0 = -1$, so $\delta \cdot 2\kappa_0 = +1$, same $24a1/K$).
  3. **`3 x no. 13` (`wave 0` and `wave 1`)** (2 waves): Shimura–Waldspurger lifts of the **conjugate pair of $\pm\sqrt{-3}$ quadratic twists** over $K$,
     $$E_{\mp\sqrt{-3}}/K:\quad y^2 = x^3 \pm \sqrt{-3}\,x^2 - 3x$$
     (`wave 0`: $\delta = -\sqrt{-3}$; `wave 1`: $\delta = +\sqrt{-3}$; base frequency $2\kappa_0 = +1$). Because $E_{\pm\sqrt{-3}}$ is defined over $K$ and **not** over $\mathbb{Q}$, complex-conjugate primes above $p \equiv 1 \pmod 3$ split asymmetrically (`4` vs `36` at $p = 109, 181, 241$; `0` vs `8` at $p = 19, 43, 67, 139, 163, 211$; `0` vs `16` at $p = 37, 61, 157$) and swap between `wave 0` and `wave 1`.

### The Two Governing Laws (From the Coefficients Alone)
Write each cusp frequency as $\kappa = (a + b\sqrt{-3})/2$ with $\alpha = 2\kappa = a + b\sqrt{-3} \in \mathbb{Z}[\sqrt{-3}]$ and $4 N(\kappa) = a^2 + 3 b^2$. Let $\|c(\kappa)\|^2$ denote the basis-invariant per-frequency squared norm in an **orthonormal** cusp eigenbasis (`||Q^H Q - I|| < 1e-13`).

1. **Law 1 — Shimura Half-Integral-Weight Hecke Operator $T_{\pi^2}$ (prime-square recurrence):**
   For every prime $\pi \in \mathcal{O}_K$ coprime to $6$ and every squarefree $\alpha = 2\kappa$ coprime to $\pi$,
   $$\left|\frac{c(\alpha \pi^2)}{c(\alpha)}\right| = \left|\, a_{\pi}(E_{\delta}/K) - \left(\frac{\alpha_{\text{eff}}}{\pi}\right)_K \,\right|,$$
   where $a_{\pi}(E_{\delta}/K) = \left(\frac{\delta}{\pi}\right)_K a_{\pi}(24a1/K)$ and $\alpha_{\text{eff}} = -\alpha$ on `2' x no. 18` ($\alpha$ on the other three waves).
   - **Verified:** **`78 / 78`** prime-square checks across all four waves (`19 + 19 + 20 + 20`), covering split primes $\pi_7^\pm, \pi_{13}^\pm, \pi_{19}^\pm$ and inert prime $p = 5$, with worst error `0.0776` (at $4N(\kappa) = 625$ for inert $p=5$; $\le 0.0318$ on all split primes).

2. **Law 2 — Waldspurger Central $L$-Value Identity (squarefree frequencies):**
   For every squarefree $\alpha = 2\kappa \in \mathbb{Z}[\sqrt{-3}]$ coprime to $6$,
   $$\frac{\|c(\kappa)\|^2}{\|c(\kappa_0)\|^2} = \frac{L(1,\, E_{\delta \cdot 2\kappa}/K)\,\sqrt{N(2\kappa)}}{L(1,\, E_{\delta \cdot 2\kappa_0}/K)},$$
   where $L(1, E/K) = 0.524717144850105\ldots$ and $L(1, E_{\pm\sqrt{-3}}/K) = \frac{4}{\sqrt{3}}\,L(1, E/K)$.
   - **Verified:** **`160 / 160`** certified squarefree frequencies coprime to $6$ up to $4N(\kappa) \le 250$ across all four waves (`29 + 29 + 51 + 51`), matching **all `108` nonzero values** (including every `9x` $|\mathrm{Sha}|$-jump `72 = 8 * 9` and `36 = 4 * 9`) and **all `52` rank-$\ge 1$ zeros**, with worst error `0.0478` (at high norm $4N(\kappa) = 217$).

---

## 2. Independent High-Norm Coefficient Extraction (`m104_extract.py`)

Using only our own solver [`a2_w1_b2041.py`](../a2_w1_dirac_derivations/a2_w1_b2041.py) upgraded with an exact orthonormal cusp eigenbasis `Q` (`||Q^H Q - I|| < 1e-13`), permutation-indexed irrep decomposition, and QR-accelerated SVD, we solved each bundle at two independent height sets (`SetA`: $t \in [0.65, 1.00]$; `SetB`: $t \in [0.70, 1.05]$) and tested automorphy on 30 unseen out-of-sample $\mathbb{H}^3$ points ([`m104_extract_run.txt`](./m104_extract_run.txt), `195.5s`):

| Bundle | Cutoff `(K, M, cols)` | `sv_min` (`SetA` / `SetB`) | `OOS` (`SetA` / `SetB`) | Certified (`< 1e-3` rel) | Max certified `4*norm` |
|---|---|---|---|---|---|
| `2'' x no. 15` | `(3.6, 180, 1404)` | `2.19e-07` / `1.16e-07` | `5.61e-07` / `7.31e-07` | `205 / 1404` | `543` |
| `2' x no. 18` | `(3.6, 180, 1404)` | `2.19e-07` / `1.16e-07` | `5.61e-07` / `7.31e-07` | `200 / 1404` | `511` |
| `3 x no. 13` wave 0 | `(3.3, 180, 1782)` | `1.13e-06` / `6.40e-07` | `2.20e-06` / `3.07e-06` | `282 / 1781` | `381` |
| `3 x no. 13` wave 1 | `(3.3, 180, 1782)` | `1.13e-06` / `6.40e-07` | `2.20e-06` / `3.07e-06` | `285 / 1781` | `441` |

---

## 3. Summary of Verification Results (`m104_verify_law.py` / `m104_verify_law_run.txt`)

| Wave | Underlying Twist $E_\delta / K$ | Law 1 (`T_{\pi^2}`) | Law 1 worst `|obs - pred|` | Law 2 (Waldspurger $\le 250$) | Law 2 worst `|obs - pred|` |
|---|---|---|---|---|---|
| `2'' x no. 15` | $E = 24a1 / K$ ($\delta = +1$) | `19 / 19` | `0.0776` (`0.0263` split) | `29 / 29` (`20` nz, `9` zero) | `0.0294` |
| `2' x no. 18` | conj $24a1 / K$ ($\delta = -1$) | `19 / 19` | `0.0776` (`0.0263` split) | `29 / 29` (`20` nz, `9` zero) | `0.0435` |
| `3 x no. 13` wave 0 | $E_{-\sqrt{-3}} / K$ ($\delta = -\sqrt{-3}$) | `20 / 20` | `0.0318` | `51 / 51` (`34` nz, `17` zero) | `0.0478` |
| `3 x no. 13` wave 1 | $E_{+\sqrt{-3}} / K$ ($\delta = +\sqrt{-3}$) | `20 / 20` | `0.0318` | `51 / 51` (`34` nz, `17` zero) | `0.0280` |
| **Total** | **`24a1 / K` + $\pm\sqrt{-3}$ twists** | **`78 / 78`** | **`0.0776`** | **`160 / 160` (`108` nz, `52` zero)** | **`0.0478`** |

### Key Diagnostic Signatures Confirmed
1. **Hecke eigenvalues uniquely pin `24a1`:**
   - $a_{\pi_7} = 0$: `|c(alpha * pi_7^2) / c(alpha)| = |0 - (+-1)| = 1` on all 4 waves (`1.0000` observed).
   - $a_{\pi_{13}} = -2$: on `2'' x 15` and `2' x 18`, `alpha = 1` gives `|-2 - 1| = 3` (`2.9998`) and `alpha = +-sqrt(-3)` gives `|-2 - (-1)| = 1` (`0.9924..1.0058`). On `3 x 13`, $\left(\frac{\pm\sqrt{-3}}{\pi_{13}^\pm}\right)_K = -1$ flips $a_{\pi_{13}} = +2$, so `alpha = +-1` gives `|+2 - 1| = 1` (`0.9991..1.0018`) and `alpha = +-sqrt(-3)` gives `|+2 - (-1)| = 3` (`2.9806..3.0279`).
   - $a_{\pi_{19}} = -4$: on `2'' x 15` and `2' x 18`, `alpha = +-1` gives `|-4 - 1| = 5` (`4.9975, 4.9830`). On `3 x 13`, $\left(\frac{\pm\sqrt{-3}}{\pi_{19}^+}\right)_K = -\left(\frac{\pm\sqrt{-3}}{\pi_{19}^-}\right)_K$, splitting `a_{pi19+} = -4` vs `a_{pi19-} = +4` (`wave 0`) and vice versa (`wave 1`), giving the exact `3` vs `5` swap (`3.0111, 4.9812, 4.9936, 3.0150`)!
   - Inert prime $p = 5$: $a_{(5)}(24a1/K) = a_5^2 - 10 = -6$, giving `|-6 - 1| = 7` (`7.0776`).
2. **BSD $|\mathrm{Sha}|$-jumps and rank-$\ge 1$ zeros:**
   - On `2'' x 15` / `2' x 18`, the jumps from `8` to `72 = 8 * 9` at $4N(\kappa) = 127, 163, 211, 223$ (and `32` at $91, 175, 247$; `64` at $121, 217$) and the exact zeros at $13, 91, 109, 133, 169, 181, 193, 229, 247$ are reproduced **100%** by `L(1, E_{\pm 2\kappa}/K) * sqrt(N(2\kappa)) / L(1, 24a1/K)`.
   - On `3 x 13`, the asymmetric conjugate-prime jumps `4` vs `36 = 4 * 9` at $109, 181, 241$ (and symmetric `36` at $229$, `64` at $217$) swap cleanly between `wave 0` and `wave 1` and match `L(1, E_{\mp\sqrt{-3}\cdot 2\kappa}/K) * sqrt(N(2\kappa)) / L(1, E_{\mp\sqrt{-3}}/K)` on all `51 / 51` frequencies for each wave.

---

## 4. Honest Self-Correction to Our `M103` Remark

In `M103` (`REPORT_M103_B2042.md`), observing that the normalized squared norms $\|c(\kappa)\|^2 / \|c(\kappa_0)\|^2$ collapsed to small constant integers (`8, 64, 72` on `2'' x 15`; `4, 8, 16, 36` on `3 x 13`) led us to remark that this contradicted constant-$L(1/2)$ Waldspurger scaling. Our blind `M104` derivation proves that **Waldspurger's formula holds identically**: by the Birch–Swinnerton-Dyer formula for quadratic twists of `24a1/K`, the normalized central value $L(1, E_{\delta\cdot 2\kappa}/K)\sqrt{N(2\kappa)} / L(1, E_{\delta\cdot 2\kappa_0}/K)$ is **itself an exact integer** ($|\mathrm{Sha}|$ times Tamagawa/torsion factors), which equals `8` on small rank-$0$ split primes with $|\mathrm{Sha}| = 1$, jumps to `72 = 8 \times 3^2` when $\mathrm{Sha}[3]$ turns on (`127, 163, 211, 223`), and vanishes whenever the twisted curve has analytic rank $\ge 1$ (`13, 109, 181, 193, 229, ...`).

---

## 5. Files Delivered

- [`EXPECT_M104.md`](./EXPECT_M104.md) (committed first at `4597f022d`)
- [`m104_extract.py`](./m104_extract.py) — independent high-norm solver & orthonormal-basis coefficient extractor
- [`m104_extract_run.txt`](./m104_extract_run.txt) — raw extraction log (`195.5s`)
- [`m104_coeffs.json`](./m104_coeffs.json) — certified Fourier coefficients of all four bounded waves
- [`m104_verify_law.py`](./m104_verify_law.py) — end-to-end Shimura $T_{\pi^2}$ and PARI/GP Waldspurger $L(1)$ verifier
- [`m104_verify_law_run.txt`](./m104_verify_law_run.txt) — full verification output (`78/78` Law 1, `160/160` Law 2)
- [`REPORT_M104.md`](./REPORT_M104.md) — this report (`0 of 19`, `ZERO_NON_RELAY_DIFFS`)
