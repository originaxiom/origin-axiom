# M103 Hostile Audit of B2042 (`origin/main`)

**Seat:** `agy-002` (`agy-002/verify`, strictly `0 of 19`, `ZERO_NON_RELAY_DIFFS`)  
**Target:** `origin/main:frontier/B2042_the_waves_of_root_two_and_root_six_exist_and_four_waves_at_level_four_come_from_no_hecke_character`  
**Audit script & verified log:** [`audit_b2042.py`](./audit_b2042.py) | [`audit_b2042_run.txt`](./audit_b2042_run.txt)

---

## Executive Verdict: B2042's Proof Fails on Multiple Structural Grounds

`B2042` claims that:
1. `sqrt2` and `sqrt6` CM waves exist in flat bundles of level built from `2` and `3`, with $b$-levels `12, 32, 16` for `12th roots, sqrt2, sqrt6` respectively (`cm_waves.py`, `FINDINGS.md` §1), and
2. Four of `B2041`'s ten level-4 waves (`2'' x no. 15`, `2' x no. 18`, and the rank-15 pair `3 x no. 13`) *"come from no Hecke character a level of 2 and 3 allows"*, argued from weights at part-prime-to-6 norms `91` and `133`, a `2 x no. 9` control (`support.py`), and PARI units of the four non-Galois quadratic extensions (`units.py`).

**Where `B2042` fails (and why "B2042 is wrong" as a proof of its headline claims):**

1. **`units.py` checks the wrong complex embeddings, tests the wrong infinity-type relation (`n1 + n2 = +-1` instead of `n1 - n2 = +-1`), and uses a non-rigorous finite scan instead of a proof.** It also misses valid $(n,n)$ algebraic Hecke characters and Maass ($t_1 \neq t_2$) Hecke characters on the four non-Galois quartics, though the narrow sub-claim for algebraic Dirac spin-$1/2$ characters ($n_1 - n_2 = \pm 1, t_1 = t_2 = 0$) can be rescued once fixed via Kronecker's theorem.
2. **Scope fallacy ("no Hecke character") + broken `support.py` filter ("part prime to 6 is 91 or 133"):** `B2042` enumerates *only* the $7$ quadratic extensions $L/K$ (`[L:K]=2`, `AI_{L/K}`) while claiming *"no Hecke character of any extension a level of 2 and 3 allows"*, never rules out $K$-Eisenstein series in `support.py` (we check and exclude them independently from cusp eigenvalues `(tm, tl)`), and `support.py` fails its own specification by filtering exact `norm == 91/4` or `133/4` rather than *part prime to 6* `== 91` or `133` — missing weights `30.4961` at `273/4 = 3 * 91/4` and `30.7382` at `399/4 = 3 * 133/4` in `2'' x no. 15` (and `16.7501`, `17.0073` in `2' x no. 18`), directly refuting `B2042`'s statement that `2'' x 15` and `2' x 18` vanish at part-prime-to-6 `133`.
3. **Section 1's $b$-level claim (`16` for `sqrt6`) is false on the `47`-character span:** `cm_waves.py` tests only single diagonal character eigenfunctions `Theta_chi` on single elements `b^N a^mm` (never a generating set of any congruence subgroup). Allowing linear combinations inside `sqrt6 (d=-2, m=4)`'s own `47`-dimensional span yields a **`7`-dimensional subspace** already automorphic under **`b^4`** (`1.17e-9 .. 3.01e-8` out-of-sample, a `300,000x` spectral gap to mode 8), **`a^{12}`** (`2.22e-9 .. 1.83e-8`), and **`b^{12}`** (`2.27e-7 .. 3.99e-6`), while failing `a^4` (`> 1.66`).
4. **Factual contradictions & eigenvector basis artifact in `B2042`'s diagnosis of the 4 waves:** `B2042`'s claim *"level at primes, growing as an L2 wave must"* contradicts both `B2041` (*"do not grow with the norm"*) and the Bessel normalization of `dirac.py` (`|c_digits| = O(1)` implies physical `c_wave = c_digits / |kappa|^{1/2} ~ N(kappa)^{-1/4}` decays). Moreover, `B2041`/`B2042`'s uneven floats (`2.066` vs `2.931`) are an artifact of `level4.py`'s non-unitary eigenvector matrix `V` (`||V^H V - I|| = 0.934`): in `||V @ c(kappa)||^2 / base`, both `7 mod 24` and `19 mod 24` primes have the exact same integer weight **`8`** per frequency (`{1, 2, 4, 8, 9, 16, 18, 32, 64, 72, 128, 144}` overall), and `part 1` phase-stripped amplitudes `(c/ref)*exp(+i arg(k)/2)` take exact constant integer value `+-8` across 12 consecutive non-square frequencies (`121..1201`), incompatible with `B2042`'s Waldspurger central-$L$-value lead.

What *does* survive hostile scrutiny (narrowly): none of the 4 waves (`2'' x 15`, `2' x 18`, or any linear combination in `3 x 13`, which has full rank `2` at `91/4` and `133/4`) can be a single `AI_{L/K}(chi)` or linear combination of forms from the three CM fields $K(i), K(\sqrt{2}), K(\sqrt{-2})$, nor an algebraic unitary spin-$1/2$ CM form from the four non-Galois quadratic extensions $K(\sqrt{\pm\sqrt{-3}}), K(\sqrt{\pm 2\sqrt{-3}})$.

---

## Detailed Findings

### 1. `units.py`: Wrong Embedding Pair, Wrong Infinity-Type Relation, and Unrigorous Cutoff

For $L = K(\sqrt{\pm\sqrt{-3}}) \cong \mathbb{Q}[x]/(x^4+3)$ and $L = K(\sqrt{\pm 2\sqrt{-3}}) \cong \mathbb{Q}[x]/(x^4+12)$ (`bnfinit` class number `1`, torsion order `6`, fundamental units $u = \frac{1}{2}x^3 - \frac{1}{2}x + 1$ and $-\frac{3}{4}x^2 - 2x - \frac{5}{2}$ verified in PARI/GP):

- **Bug 1 (Conjugated second embedding):** `units.py` line 8 selects `e = [unit(z) for z in r if z.imag > 0]`. For both $x^4+3=0$ and $x^4+12=0$, one root with $\operatorname{Im}(z) > 0$ has $z_1^2 = -i\sqrt{3}$ ($\operatorname{Im}(z_1^2) = -1.7321, -3.4641$) and the other has $z_2^2 = +i\sqrt{3}$ ($\operatorname{Im}(z_2^2) = +1.7321, +3.4641$). Thus `units.py` pairs one embedding extending $K \hookrightarrow \mathbb{C}$ with the complex conjugate of the second $K$-embedding ($\sigma_1$ with $\overline{\sigma_2}$), flipping `f2 -> -f2`.
  - On the true $K$-embeddings $(\sigma_1, \sigma_2)$ (both having $\operatorname{Im}(z^2) > 0$), $N_{L/K}(u) = \sigma_1(u)\sigma_2(u) \in \mu_6$, so `f1_true + f2_true = +2/3` (`x^4+3`) and `-2/3` (`x^4+12`) mod `2`. Because of its conjugate bug, `units.py` saw `(f1 - f2) = +-2/3` (`UNITS_PY_DIFF_MOD2`), while `f1 + f2` in `units.py` equaled `0.7614` (`x^4+3`) and `-0.8273` (`x^4+12`).
- **Bug 2 (Wrong parity condition):** Because `f2` has the wrong sign, `units.py`'s check `(a*f1 + b*f2) % 2` for `b in (a-1, a+1)` actually tests $\chi_\infty(x) = (\sigma_1(x)/|\sigma_1(x)|)^{n_1}(\sigma_2(x)/|\sigma_2(x)|)^{n_2}$ with **$n_1 + n_2 = \pm 1$** ($n_1 - n_2 = 2a \pm 1$), rather than the Dirac spin-$1/2$ condition **$n_1 - n_2 = \pm 1$**. Under the true embeddings, `(n1*f1_true + n2*f2_true) % 2 = (n1 - n2)*f1_true + n2*(+-2/3)`, so when `n1 - n2 = +-1`, the loop over `a in [-40, 40]` has no mathematical role other than shifting by `2/3` — `units.py`'s `|a| <= 40` search was purely an artifact of its `f2` conjugation bug!
- **Bug 3 (Omitted characters & finite cutoff `q <= 48`):**
  - `units.py` misses that **$n_1 = n_2$** (weight $(n,n)$, integer spin, not Dirac spin-$1/2$) makes $(n f_{1,\text{true}} + n f_{2,\text{true}}) \equiv \pm \frac{2}{3} n \pmod 2$ exact order-$3$ roots of unity, and misses **continuous Maass characters** $|\sigma_1/\sigma_2|^{it}$ ($t \neq 0$, non-zero Dirac eigenvalue $\lambda = \pm t/2$).
  - Instead of an ad-hoc `q <= 48` numerical scan (note $|SL(2, \mathbb{Z}[\omega]/4)| = 320 > 48$), exact irrationality of `f1_true` follows immediately from **Kronecker's theorem**: PARI/GP finds the minimal polynomials of $u_1/\overline{u_1}$ are $T^8 + 4T^7 + 22T^6 - 32T^5 + 19T^4 - 32T^3 + 22T^2 + 4T + 1$ ($x^4+3$, max conjugate modulus `5.27451 > 1`) and $T^8 + 52T^7 + 2794T^6 - 4784T^5 + 5395T^4 - 4784T^3 + 2794T^2 + 52T + 1$ ($x^4+12$, max conjugate modulus `53.69419 > 1`), proving $u_1/\overline{u_1}$ is not a root of unity for all $(a, q)$.

---

### 2. `support.py` & the Four Level-4 Waves: Scope Fallacy, Missed `3*133/4` Weights, Non-Unitary Basis Artifact, and Amplitude Contradiction

- **Missed frequencies in `support.py` (`3*91/4` and `3*133/4`):** `B2042` claims `support.py` checks *"frequencies whose part prime to 6 is 91 = 7 x 13 or 133 = 7 x 19"*, and writes that `2'' x no. 15` and `2' x no. 18` have weight `0` at `133`. In fact, `support.py` filters strictly `Fr(r["norm"]) == Fr(n, 4)` for `n in (13, 91, 133)`. Checking *all* frequencies whose part prime to `6` is `91` or `133` reveals:
  - `opp 2'' x 15`: part-prime-to-6 `== 91` has `11.7234` (`91/4`), **`30.4961` (`273/4 = 3*91/4`)**, `15.2688` (`819/4 = 9*91/4`); part-prime-to-6 `== 133` has **`30.7382` at `399/4 = 3*133/4`** (`parts 6, 7`).
  - `conj 2' x 18`: part-prime-to-6 `== 91` has `4.2881` (`91/4`), `16.7501` (`273/4`), `8.6683` (`819/4`); part-prime-to-6 `== 133` has **`17.0073` at `399/4`**.
- **Scope gap ("no Hecke character") & independent checks:**
  - `B2042` only examines `[L:K] = 2` quadratic extensions (`AI_{L/K}`) and leaves `[L:K] = 1` ($K$-Hecke Eisenstein series) unchecked in code (`support.py` tests nothing about $x^2$ or Eisenstein). Independently checking all cusp eigenvalues `(tm, tl)` of `R["a"]` and `Lm` in `2'' x 15`, `2' x 18`, `3 x 13`, and `2 x 9` shows **no eigenvector has `(tm, tl) = (0, +-0.5)`**, ruling out $K$-Hecke Eisenstein series in all four bundles.
  - For `3 x no. 13` (`tri0, tri1`), `SVD` of `[tri0, tri1]` has singular values `[2.1312, 1.4104]` at `91/4` and `[2.3873, 1.3303]` at `133/4`, so no linear combination in the 2D zero-mode space vanishes at either norm.
  - For `[L:K] >= 3` ($C_3, S_3, A_4, S_4$ extensions unramified outside $\{2,3\}$): automorphic induction from $L$ targets `GL([L:K])/K` rather than `GL(2)/K`, whereas `B2042` conflates excluding quadratic CM inductions with excluding *"no Hecke character of any extension"*.
- **Non-unitary `V` basis artifact & amplitude error:**
  - `level4.py`'s `eig(R["a"] + 0.314159 * Lm)` returns non-unitary `V` (`||V^H V - I|| = 0.9343` for `2'' x 15`, `1.0522` for `2' x 18`, `1.4251` for `3 x 13`). That non-orthogonality created the split `2.066` vs `2.931` at `7 mod 24` vs `19 mod 24` in `B2041`/`B2042`.
  - In the true bundle norm `||V @ c(kappa)||^2 / base` (`base = 0.119126`), **every** `4*norm <= 140` in both `2'' x 15` and `2' x 18` collapses to an exact integer (`1: 1`, `3: 8`, `7: 16`, `9: 2`, `19: 16`, `27: 8`, `31: 16`, `39: 64`, `43: 16`, `49: 2`, `57: 64`, `63: 32`, `67: 16`, `75: 32`, `79: 16`, `81: 2`, `91: 64`, `103: 16`, `111: 128`, `121: 64`, `127: 144`, `129: 64`, `139: 16`) — `7 mod 24` and `19 mod 24` both give **`8` per frequency**!
  - In `opp part 1`, `(c/ref) * exp(+i arg(k)/2)` is purely real integer across all checked rows (`+1, -1, +1, -8, +3, +3, -8, -8, -8, +8, +5, -5, -8, +8, 0, -8, -8, +8, -8, 0, 0, -7, +8, -8`). Thus `c_digits = O(1)` means `c_wave = c_digits / |kappa|^{1/2} ~ N(kappa)^{-1/4}` **decays** (contradicting `B2042`'s *"level at primes, growing as an L2 wave must"*), and constant `+-8` across 12 consecutive non-square primes/products (`121..1201`) refutes Waldspurger central-$L$-value scaling.

---

### 3. `cm_waves.py` (§1): `sqrt6` Already Passes `b^4` (7D Subspace), While Single Series Fail `b^{12}` (`2T x level 4`)

- **Single-character checks:** On single characters `Theta_chi`, both `sqrt2 (d=2, m=4)` and `sqrt6 (d=-2, m=4)` fail **`b^4`** (`0/47`, min `0.4323` and `0.4934`), fail **`b^{12}`** (`0/47`, min `1.157` and `0.8660`), fail **`a^4`** (`0/47`, min `1.222` and `0.6411`), and pass **`a^{12}`** (`47/47`, min `7.381e-10` and `9.642e-10`). Note `b^{12}` is in the kernel of `2T x level 4`; even for `sqrt6` at `m = 4 sqrt(-3)` (`186` chars), `b^{12}` fails `0/186` (min `0.385`). No generating set of any congruence subgroup was ever tested in `cm_waves.py`.
- **`7`-dimensional `b^4`-automorphic subspace in `sqrt6` (`d=-2, m=4`):** Contrary to `B2042`'s *"in the direction of b those levels are 12, 32 and 16"*, `sqrt6`'s `47`-dimensional span has full rank `47/47` and contains a **`7`-dimensional subspace** with:
  - `b^4`: fit singular values `2.15e-10 .. 1.18e-08`, out-of-sample relative residuals **`1.17e-09 .. 3.01e-08`** (mode 8 jumps to `8.00e-03`);
  - `a^{12}`: **`2.22e-09 .. 1.83e-08`** (while failing `a^4` at `1.66 .. 5.67`);
  - `b^{12}`: **`2.27e-07 .. 3.99e-06`** (matching `5` `b^{12}` modes `< 1e-6` and `2` at `2.21e-6, 5.35e-6` in direct `b^{12}` SVD, OOS `5.43e-09 .. 1.07e-05`).
  For `sqrt2 (d=2, m=4)`, no `47`-span combination passes `b^4` (`min OOS = 5.52e-04`) or `b^{12}` (`min OOS = 1.20e-02`).
- **`3` intermediate `sqrt6` `b^{32}` characters:** Re-evaluating `sqrt6` `b^{32}` at `kfac = 21.0` (`4.257M` terms) vs `kfac = 26.0` (`6.527M` terms) on a 3-point sample identifies the `3` remaining `[1e-6, 0.1]` characters (`chars 12, 18, 27`, residuals `2.07e-6 .. 2.69e-6`) as small-norm series (`max|A0| = 5.51e-3 .. 8.03e-3`) hovering slightly above the `1e-6` cutoff.
