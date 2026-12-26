# Pre-Registered Expectations — Card M132: How Many Numbers Stay Free Where the Turn Takes Two Letters Over (Blind, B2095, P-933, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Card:** `M132` (blind, `B2095, P-933`, strictly data-free, `0 of 19`; only `B2095/FINDINGS.md` and public `B2095/verification/whole_list_two_out.txt` were read for the exact section 2 sorted list; main's sealed answer `803955b8...` was NOT read)
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M132`.

## Exact `B2095` Section 2 Field Lists (Merged by Like Complex Fields Under $G_{\text{SM}}$)

- **Force:** `12` states: $(\mathbf{8},\mathbf{1})_0 \oplus (\mathbf{1},\mathbf{3})_0 \oplus (\mathbf{1},\mathbf{1})_0$ ($g_3, g_2, g_1, \theta_3, \theta_2$: `3` strengths + `2` angles = `5` raw gauge parameters).
- **Matter:** `48` Weyl states: `3 × (Q, u^c, d^c, L, e^c, nu^c)`.
- **Reading 1 — Ordinary changes as scalars (`112` states, grouping conjugate complex reps as like fields):**
  - Self-conjugate ($Y = 0$): `1 × (8,1)_0`, `1 × (1,3)_0`, `4 × (1,1)_0` (`1` from $S_1$ + `3` from places) (`15` states).
  - Complex: `5 × (1,2)_{-3}`, `4 × (3,2)_{+1}`, `4 × (3,1)_{+4}`, `3 × (3,1)_{-2}`, `3 × (1,1)_{-6}`, `1 × (3bar,3)_{-4}`, `1 × (8,1)_{+6}`, `1 × (8,2)_{+3}`, `1 × (3bar,2)_{-7}` (`97` states; `15 + 97 = 112`).
- **Reading 2 — Odd changes as scalars ("changes of the law", `113` states = `65` letters + `48` places):**
  - Self-conjugate ($Y = 0$): `3 × (1,1)_0` (`3` states).
  - Complex: `5 × (3bar,1)_{+2}`, `4 × (3bar,2)_{-1}`, `3 × (1,2)_{+3}`, `3 × (3bar,1)_{-4}`, `3 × (1,1)_{+6}`, `2 × (3,2)_{-5}`, `1 × (3,3)_{-2}`, `1 × (3bar,1)_{+8}`, `1 × (6bar,1)_{-2}`, `1 × (1,3)_{-6}`, `1 × (6bar,1)_{+4}`, `1 × (1,2)_{-9}`, `1 × (6,2)_{+1}` (`110` states; `3 + 110 = 113`).

## Pre-Registered Expectations (Testable Predictions + Explicit Pass / Fail Criteria)

- **E1 (Q1 — Standard Model calibration & exact 4D $G_{\text{SM}}$ parameter counts for `B2095`):**
  - **Standard Model calibration (with `3` strengths + `2` angles $\theta_3, \theta_2$):** Raw = `5` gauge + `54` Yukawas + `2` scalar pot = `61`; $G_F = \mathrm{U}(3)^5 \times \mathrm{U}(1)_H$ (`dim 46`) has `4` unbroken symmetries ($\mathrm{U}(1)_Y$, $\mathrm{U}(1)_{B-L}$, $L_e - L_\mu$, $L_\mu - L_\tau$; $B + L$ rotates $\theta_2$ away!) $\implies$ `42` broken $\implies$ **`61 - 42 = 19`** EXACT!
  - **Both `B2095` readings (with `B` and `L` completely broken by color-triplet leptoquarks and $\nu^c$ Majorana masses):**
    - Only gauged $\mathrm{U}(1)_Y$ (`1` generator) stays unbroken in $G_F$, so **BOTH $\theta_3$ AND $\theta_2$ stay physical** (`5` gauge parameters, not rotated away!).
    - Because $G_{\text{SM}}$ forbids far less than $\mathrm{SU}(5)$, the free real numbers will **explode far beyond `M126`'s `1,693` and `2,618`** — into the **tens of thousands** for BOTH ordinary scalars (`112`) and odd-change scalars (`113`), both with neutral scalars real and with neutral scalars complex!
    - We will compute the **exact integer** for all four required cases (ordinary & odd-change; neutral real & neutral complex, plus checking all-self-conjugate-complex for completeness) via exact Polya–Molien + Weyl-$(S_3 \times S_2 \times \mathrm{U}(1)_Y)$ integration, independently cross-checked by multinomial species expansion!
  - **Pass / Fail for E1:** PASS if SM calibration gives exact **`19`** (with `3` strengths + `2` angles), multinomial cross-check agrees to the exact integer on every theory, and all four `B2095` counts substantially exceed `M126`'s `1,693` / `2,618`.

- **E2 (Q2 — Laws $d + X$ beside $d$ left invariant by the turn $T = (-I_3;\; +1,+1,+1,-1,-1)$):**
  - At $p = 0$ ($T_x = +1$), $T(X) = X$ restricts $X \in S(0|5)_{\text{odd}}$ to the $\mathbb{Z}_2$-even (integer-weak-spin) sub-superalgebra $S(0|5)^+ = S_{\text{even}}^+ \oplus S_{\text{odd}}^+$ (`32` even [`12` in $S_1^+$ + `20` in $S_3^+$], `33` odd [`3` in $S_0^+$ + `21` in $S_2^+$ + `9` in $S_4^+$]).
  - **Degree `+1` ($X_2 \in S_2^+$ [`21`] mod $S_1^+ = S(\mathrm{GL}(3)\times\mathrm{GL}(2))$ [`12`]):** These are **5D unimodular Lie algebras carrying a `(3, 2)` symmetric involution** ($[\mathfrak{g}_+, \mathfrak{g}_+] \subset \mathfrak{g}_+$, $[\mathfrak{g}_+, \mathfrak{g}_-] \subset \mathfrak{g}_-$, $[\mathfrak{g}_-, \mathfrak{g}_-] \subset \mathfrak{g}_+$). We predict **at most `2`** continuous numbers (same as `M126`!), achieved on $A_{5,7}^\lambda$ (`e_1, e_2, e_3 \in \mathfrak{g}_+`, `e_4, e_5 \in \mathfrak{g}_-`); plus `1` on $A_{5,19}^\alpha$ and `0` on rigid $\mathfrak{sl}(2)\ltimes V_2$, $\mathfrak{sl}(2)\oplus\mathbb{C}^2$, $A_{5,33}^{-1,-1}$.
  - **Without degree `+1` ($X = X_0 + X_2 + X_4 \in S_0^+ \oplus S_2^+ \oplus S_4^+$ [`33`] mod $\exp(S_1^+ \oplus S_3^+)$ [`32`]):** We predict **at most `3`** continuous numbers (`3` on $A_{5,7}^\lambda + X_4$ and $A_{5,33}^{-1,-1} + X_4$; `1` on the acyclic $X_0 \neq 0$ branch), confirmed by exact matrix cohomology + randomized Gauss–Newton MC sampling! *(We will also explicitly note the twisted volume-form sector $\mathrm{vol}_3 \otimes S_{\text{even}}^-$ [`32` odd derivations with $T = (-1)(-1) = +1$ on the double cover] and check whether it contributes additional moduli if retained!)*
  - **Pass / Fail for E2:** PASS if exact matrix cohomology + `30` random MC samples confirm `max = 2` (degree `+1`) and `max = 3` (unrestricted on $S(0|5)^+$).

- **E3 (Q3 — States that can have no mass):**
  - Under *"whatever can have a mass has one"* with unbroken $G_{\text{SM}}$: **`12`** forces + **`45`** chiral SM fermions + **`0`** scalars = **exact same `57` states (all `57` known!)** out of `160` (`172` if the `12` force adjoints are also counted as scalars, or `173` in the odd-change reading).
  - **Pass / Fail for E3:** PASS if algorithmic $G_{\text{SM}}$ weight pairing confirms exact `12 + 45 + 0 = 57` massless states.

- **E4 (Q4 — Comparison beside `M126`):**
  - Turning two letters moves the `3 + 2` split into the turn (removing `2` choices on the input ledger in `B2095`), **but in the language of books it makes the `M126` parameter chasm dramatically WORSE**: the history's own language still has only **`2`** (or **`3`**) numbers beside $d$, while the book count explodes from `1,693` / `2,618` up to **tens of thousands** because breaking $\mathrm{SU}(5) \to G_{\text{SM}}$ splits every $\mathrm{SU}(5)$ multiplet into separate SM fields without cutting the `112` / `113` total scalar count! Meanwhile the massless sector stays **identical (`57`, all known)** — still with `0` protected scalars and `16` of `19` numbers riding on the unprotected doublet.

- **E5 (Strict scope — `0 of 19`):** Strictly blind, data-free, zero empirical inputs, sealed `803955b8...` untouched.
