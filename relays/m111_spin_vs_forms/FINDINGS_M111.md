# Card M111 (Blind, P-906, 0 of 19): Can a Wave with Spin Have a Hand by Itself, and Where Can It Live?

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Pre-registered expectations commit:** `693e9ea3c8dac67d7e609fd2a5b493e2520f3497` ([EXPECTATIONS.md](EXPECTATIONS.md), committed & pushed before any code was written or run; untouched since)
- **Blind & scope discipline:** `0 of 19` (strictly data-free). Main's sealed answer (`053e3a7a...`) and `A164` were NOT read.
- **Verification script & outputs:**
  - [m111_spin_vs_forms.py](m111_spin_vs_forms.py)
  - [m111_spin_vs_forms_run.json](m111_spin_vs_forms_run.json)
  - [m111_spinor_special_point_index.plate-data.json](m111_spinor_special_point_index.plate-data.json) (`seat_data_problems == []`)
  - [m111_kwaves_max_hand.plate-data.json](m111_kwaves_max_hand.plate-data.json) (`seat_data_problems == []`)

---

## Executive Answers

1. **Question 1 — One wave with spin ($\mathbb{C}^2$) on $X_n$ (closed along $T^2$ with axis of any order $n \ge 1$):**
   - **Allowed phases:** At a special point $g(z, u) = (e^{i\pi/n} z, -u)$, the 3D spinor lift $\widetilde{U}(g) = \lambda \operatorname{diag}(e^{i\pi/(2n)}, -e^{-i\pi/(2n)})$ satisfies $\widetilde{U}(g)^{2n} = -\lambda^{2n} I_2$ (because a full $2\pi$ turn acts as $-I_2$ on spin). Closing therefore requires $\lambda^{2n} = -1$, i.e. $\lambda = e^{i\frac{2m+1}{2n}\pi}$ ($m = 0, \dots, 2n-1$).
   - **What EACH of the two special points gives to the net hand $n_L - n_R$:** **Always $\pm \dfrac{1}{4}$** — independent of $n \ge 1$ and independent of which allowed phase $\lambda$ is chosen!
     $$I_{\text{pt}}(n, \lambda) = \frac{i}{4n}\sum_{\substack{k=1 \\ k\text{ odd}}}^{2n-1} \frac{\lambda^k}{\sin\bigl(\frac{k\pi}{2n}\bigr)} = \begin{cases} -\dfrac{1}{4} & \text{if } \operatorname{Im}(\lambda) > 0, \\[6pt] +\dfrac{1}{4} & \text{if } \operatorname{Im}(\lambda) < 0. \end{cases}$$
   - **Can ONE wave with spin have a net hand on $X_n$?** **NO!**
     1. *Index integrality:* Two special points of $\pm \frac{1}{4}$ with the same sign would sum to $\pm \frac{1}{2} \notin \mathbb{Z}$, which is impossible for an integer index $n_L - n_R$.
     2. *Exact holonomy mechanism:* The bounding spin structure on the meridian $m = [A, B] = \partial\Sigma_{1,1}$ is antiperiodic ($\widetilde{U}(m) = -I_2$), whereas every 1D abelian phase satisfies $\chi([A, B]) = +1$. Thus $p_0$ (stabilizer $\langle g \rangle$) and $p_1$ (stabilizer $\langle m g \rangle$) carry **opposite** lifts $+\widetilde{U}(g)$ and $-\widetilde{U}(g)$, giving exact net hand $+\frac{1}{4} - \frac{1}{4} = \mathbf{0}$.
   - **How many such waves together CAN have a hand?**
     - **With abelian phases only ($\rho([A, B]) = +I_k$):** **NO number of waves** (every wave cancels to `0`).
     - **With a flat non-abelian $\mathrm{U}(k)$ bundle:** **At least `2` waves together (a doublet, $S_3 \otimes \mathbb{C}^2$)**, carrying a non-abelian $\mathrm{SU}(2)$ bundle with $\rho([A, B]) = -I_2$ (canceling $\widetilde{U}(m) = -I_2$ so both special points align and give $2(\frac{1}{4}) + 2(\frac{1}{4}) = \pm 1 \in \mathbb{Z}$). In general, because $\det(\rho([A, B])) = +1$, the $-1$ eigenspace of $\rho([A, B])$ must have **even** dimension $k_- \in \{2, 4, \dots, 2\lfloor k/2 \rfloor\}$, so **any $k \ge 2$ waves together** can achieve maximum net hand $\lfloor k/2 \rfloor$ (`1` for $k=2,3$; `2` for $k=4,5$; ...), while an **even number $k = 2r$** is required if all $k$ waves participate symmetrically with $\rho([A, B]) = -I_k$.

2. **Question 2 — Reading the history up to the half-turn $h$ (`B2074`, $X_n / \langle h \rangle$):**
   - **Which kinds of field CAN live on $X_n / \langle h \rangle$ with nothing added?**
     - **Integer-spin / tensorial fields** (representations of $\mathrm{O}(3)$, returning to $+1$ after one full $2\pi$ turn): scalars (0-forms), vectors (1-forms), **differential forms $\Omega^\bullet$**, symmetric tensors, and even-tensor-power spinor bundles whose action factors through $\mathrm{O}(3)$.
   - **Which kinds of field CANNOT live on $X_n / \langle h \rangle$ with nothing added?**
     - **Any half-integer-spin field** (a single 2-component wave with spin, or any spin-$1/2, 3/2, \dots$ field returning to $-1$ after one full $2\pi$ turn), because on the bulk order-2 cone circles of $h$ (the closed 3-braid / figure-eight knot / Borromean rings of `B2074`), each half-turn generator $c_j$ is a $\pi$-rotation satisfying $c_j^2 = 1$ in $\pi_1^{\text{orb}}$ but $\widetilde{U}(c_j)^2 = -I_2$ on spin!
   - **What would have to be added for spin to live on $X_n / \langle h \rangle$?**
     - **NOT a $\mathrm{U}(1)$ phase ($\mathrm{Pin}^c$ / $\mathrm{Spin}^c$ is ALSO impossible for 1 wave with spin!):** Canceling $\widetilde{U}(c_j)^2 = -I_2$ at the three cone points requires $\phi(c_1), \phi(c_2), \phi(c_3) \in \{\pm i\}$. Because $3$ is odd, on **every** odd-swap run $H$ (`42/42` runs for $N \le 8$), the orbits of $M_H \pmod 2$ on $\{c_1, c_2, c_3\}$ include at least one **odd-length** orbit ($L \in \{1, 3\}$); traversing it applies $L$ orientation-reversing reflections that negate $\widetilde{U}(c_j) = i\sigma_3 \mapsto -i\sigma_3$ while leaving scalar phases unchanged, forcing $\phi_j = (-1)^L \phi_j = -\phi_j$ (**`0` solutions across all 42 runs**!).
     - **NOT $\mathrm{SU}(5)$ on $\Lambda^{\text{even}}(\mathbb{C}^5)$:** No $S \in \mathrm{SU}(5)$ satisfies $S^2 = -I_5$ ($\det = (\pm i)^5 = \pm i \neq 1$), and $\Lambda^0 = \mathbf{1}$ is gauge-neutral.
     - **WHAT MUST BE ADDED:** A **second wave with spin coupled by a non-abelian $\mathrm{SU}(2)$ doublet bundle** (specifically the `2O` / quaternion lift $\rho(c_1) = i\sigma_1, \rho(c_2) = i\sigma_2, \rho(c_3) = i\sigma_3 \in \mathrm{SU}(2)$, where $\rho(P)$ supplies a second minus sign that cancels $\widetilde{U}(P)$'s minus sign on $S_3 \otimes \mathbb{C}^2$, closes all cone circles, aligns both special points via $\rho([A, B]) = -I_2$, and yields net hand `+1` — **which is locally the forms $\Lambda^{\text{even}} T^* X_n$**!). *(An $\mathrm{O}(2)$ charge-conjugating 2-wave doublet also closes the cone circles, but stays abelian on $F_2$ so its net hand is still `0`!)*

3. **Question 3 — What this does to the choice "matter is the forms", strictly counted:**
   - **Kills the "one full turn vs two full turns" fork (`1` of `A164`'s three points):** With nothing added, a single spinor cannot have a hand on $X_n$ and cannot even live on $X_n / \langle h \rangle$ (not even as $\mathrm{Pin}^c$); rescuing spin with a hand requires adding an $\mathrm{SU}(2)$ doublet, which puts you back in the 1-turn / integer-spin class ($S_3 \otimes \mathbb{C}^2 \cong \Lambda^{\text{even}}$).
   - **Strictly counted against `B2071`'s Row 3 (`2` choices: *"matter is the forms; one half of them, the hand by the parity, and not both"*):**
     - **Takes `1` choice off** if Row 3's first choice is strictly the binary fork between the two minimal first-order operators (*Dirac on one spinor vs $d + d^*$ on forms*), leaving `1` choice in Row 3 (*"the hand by the parity of the degree"*).
     - **Takes `0` choices off** under the strictest count where choosing *forms with $d + d^*$* over other $\mathrm{O}(3)$ integer-spin fields (scalars alone, higher tensors, or twisted forms / a direction of `B2071` §4) still costs `1` choice (plus *"hand by parity"* = `2`). Both readings are stated plainly so nothing is overclaimed.

---

## 1. Question 1: Exact $\pm \frac{1}{4}$ Special-Point Index & Multi-Wave Threshold

### 1.1 Exact proof of $I_{\text{pt}}(n, \lambda) = \pm \frac{1}{4}$ for all $n \ge 1$

At a special point of $X_n$ with local isotropy $\langle g \rangle \cong \mathbb{Z}_{2n}$, $g(z, u) = (e^{i\pi/n} z, -u)$, an orientation-reversing power $g^k$ ($k \in \{1, 3, \dots, 2n-1\}$) acts on the 3D Dirac spinor $S_3 = \mathbb{C}^2$ with phase $\lambda = e^{i\frac{2m+1}{2n}\pi}$ ($\lambda^{2n} = -1$) by
$$\widetilde{U}(g)^k = \lambda^k \operatorname{diag}\!\bigl(e^{i\frac{k\pi}{2n}},\ -e^{-i\frac{k\pi}{2n}}\bigr), \qquad \operatorname{Tr}_{S_3}\bigl(\widetilde{U}(g)^k\bigr) = 2i\,\lambda^k \sin\!\left(\frac{k\pi}{2n}\right),$$
while $|\det(I_3 - dg^k)| = 8\sin^2\!\left(\frac{k\pi}{2n}\right)$. Averaging over the $n$ orientation-reversing elements ($k$ odd) gives the exact Atiyah–Bott–Segal–Singer local contribution:
$$I_{\text{pt}}(n, m) = \frac{1}{n}\sum_{\substack{k=1 \\ k\text{ odd}}}^{2n-1} \frac{\operatorname{Tr}(\widetilde{U}(g)^k)}{|\det(I_3 - dg^k)|} = \frac{i}{4n}\sum_{\substack{k=1 \\ k\text{ odd}}}^{2n-1} \frac{e^{i\frac{(2m+1)k\pi}{2n}}}{\sin\bigl(\frac{k\pi}{2n}\bigr)}.$$
Using the exact identity $\frac{i\, e^{i(2m+1)\alpha}}{\sin\alpha} = -1 + i\cot\alpha - 2\sum_{j=1}^m e^{2ij\alpha}$ with $\alpha_k = \frac{k\pi}{2n}$:
- $\sum_{k\text{ odd}} \cot(\alpha_k) = 0$ identically by $k \leftrightarrow 2n - k$;
- $\sum_{k\text{ odd}} e^{ij k\pi/n} = 0$ if $n \nmid j$, and $= n(-1)^{j/n}$ if $n \mid j$.
- Thus for $0 \le m \le n - 1$ ($\operatorname{Im}\lambda > 0$), no $j \in \{1, \dots, m\}$ is divisible by $n$, giving **$I_{\text{pt}}(n, m) = -\frac{1}{4}$**; for $n \le m \le 2n - 1$ ($\operatorname{Im}\lambda < 0$), $j = n$ contributes $-\frac{2}{4n}(-n) = +\frac{1}{2}$, giving **$I_{\text{pt}}(n, m) = +\frac{1}{4}$**. $\square$

### 1.2 Independent numerical, symbolic, and flat 3-torus verification

In [m111_spin_vs_forms.py](m111_spin_vs_forms.py):
- **Numerical check ($n = 1 \dots 24$, all $2n$ phases):** Max error from $\pm \frac{1}{4}$ across all `600` `(n, m)` pairs is `8.091e-15`.
- **Exact SymPy verification ($n = 1 \dots 6$):** All `42` `(n, m)` cases simplify identically to $-\frac{1}{4}$ ($m < n$) and $+\frac{1}{4}$ ($m \ge n$).
- **Independent flat 3-torus cross-checks** (periodic spin structure, $\ker D_3 = \mathbb{C}^2$, comparing direct harmonic-spinor counts $n_L - n_R$ against the sum of local special-point indices):
  - $T^3 / \langle g \rangle$ at $n = 1$ (`8` order-2 points): direct net hand `[-2, +2]` == `8 * (-1/4, +1/4)`.
  - $T^3 / \langle g \rangle$ at $n = 2$ (`4` order-4 points): direct net hand `[-1, -1, +1, +1]` == `4 * (-1/4, -1/4, +1/4, +1/4)`.
  - Hexagonal $T^3_{\text{hex}} / \langle g \rangle$ at $n = 3$ (`2` order-6 points with $\lambda$ + `2` order-2 points with $\lambda^3$): direct net hand `[-1, 0, -1, +1, 0, +1]` matches `2 * I_pt(3, lambda) + 2 * I_pt(1, lambda^3)` on **every** phase $m = 0 \dots 5$!

### 1.3 Why `1` wave fails and how many waves together succeed

- On $X_n$, the meridian $m = [A, B]$ bounds $\Sigma_{1,1}$, so its spin holonomy is antiperiodic ($\widetilde{U}(m) = -I_2$). The special point $p_0$ ($u = 0$) has stabilizer $\langle g \rangle$, while $p_1$ ($u = 1/2$) has stabilizer $\langle m g \rangle$.
- For $k = 1$ wave with any 1D abelian phase $\chi$, $\chi([A, B]) = +1$, so $p_0$ and $p_1$ receive opposite lifts $+\lambda\widetilde{U}(g)$ and $-\lambda\widetilde{U}(g)$ and cancel: $+\frac{1}{4} - \frac{1}{4} = \mathbf{0}$ (forced also by integrality of the index!).
- For $k$ waves carrying a flat $\mathrm{U}(k)$ bundle $\rho$, $\det(\rho([A, B])) = +1$ forces the $-1$ eigenspace of $\rho(m)$ to have **even** dimension $k_- \in \{0, 2, \dots, 2\lfloor k/2 \rfloor\}$ (while $+1$ eigenspaces cancel between $p_0, p_1$, and non-real reciprocal pairs $\{e^{i\beta}, e^{-i\beta}\}$ have zero trace under $T$). Thus:

| Waves with spin $k$ | Max net hand (abelian phases) | Max net hand (non-abelian $\mathrm{U}(k)$) | Symmetric $\rho([A, B]) = -I_k$ possible? |
|---:|---:|---:|---|
| **1** | `0` | **`0`** | No ($\det(-1) = -1$) |
| **2** | `0` | **`1`** | **Yes** ($\mathrm{SU}(2)$ quaternion doublet) |
| **3** | `0` | `1` (via 2-wave sub-bundle) | No ($\det(-I_3) = -1$) |
| **4** | `0` | `2` | **Yes** |
| **$k \ge 2$** | `0` | $\lfloor k/2 \rfloor$ | Iff $k$ is **even** |

---

## 2. Question 2: Which Fields Live on $X_n / \langle h \rangle$, and What Spin Must Add

On $X_n / \langle h \rangle$ (`B2074`), the fibre quotient $\Sigma_{1,1} / \langle h \rangle$ has orbifold fundamental group $\langle c_1, c_2, c_3 \mid c_1^2 = c_2^2 = c_3^2 = 1 \rangle$, where each $c_j$ is an orientation-preserving $\pi$-rotation around one of the three 2-torsion fixed points of $h$ (sweeping out the $k \in \{1, 2, 3\}$ closed order-2 cone circles in $M_H$).

1. **Fields that CAN live on $X_n / \langle h \rangle$ with nothing added:** Every **integer-spin / tensorial** field (representation of $\mathrm{O}(3)$, where $c_j^2 = R_{2\pi} \mapsto +1$) — scalars, vectors, **differential forms $\Omega^\bullet$**, symmetric tensors, and even-tensor-power spinor bundles factoring through $\mathrm{O}(3)$.
2. **Fields that CANNOT live on $X_n / \langle h \rangle$ with nothing added:** Every **half-integer-spin** field (1 spinor $\mathbb{C}^2$, spin-$3/2$, etc.), because $\widetilde{U}(c_j) = i\sigma_3$ satisfies $\widetilde{U}(c_j)^2 = -I_2 \neq +I_2$ on the order-2 cone circles (and $\widetilde{U}(g)^{2n} = -I_2$ on the order-$n$ axis).
3. **Why a $\mathrm{U}(1)$ phase ($\mathrm{Pin}^c$ / $\mathrm{Spin}^c$) ALSO fails for 1 spinor on $X_n / \langle h \rangle$:**
   - Canceling $\widetilde{U}(c_j)^2 = -I_2$ with a 1D $\mathrm{U}(1)$ phase requires $\phi_j \in \{+i, -i\}$ for $j = 1, 2, 3$.
   - Every orientation-reversing move $T$ (odd swaps) reflects the normal 2-plane of the cone circles and conjugates $\widetilde{U}(c_j) = i\sigma_3 \mapsto -i\sigma_3$, while leaving scalar phases $\phi_j$ unchanged, requiring $\phi_{\pi(j)} = -\phi_j$.
   - Because `3` is odd, on **every** odd-swap run $H$ (`42/42` runs for $N \le 8$: `22` of period `(3,)`, `17` of `(1, 2)`, `3` of `(1, 1, 1)`), $\pi$ has at least one odd-length orbit $L \in \{1, 3\}$, forcing $\phi_j = (-1)^L \phi_j = -\phi_j \implies$ **`0` solutions across all 42 runs**!
4. **Why $\mathrm{SU}(5)$ on $\Lambda^{\text{even}}(\mathbb{C}^5)$ cannot rescue 1 spinor either:** No $S \in \mathrm{SU}(5)$ has $S^2 = -I_5$ (eigenvalues $\pm i$ give $\det = \pm i \neq 1$), and $\Lambda^0 = \mathbf{1}$ is gauge-neutral.
5. **What MUST be added to rescue spin on $X_n / \langle h \rangle$:**
   - **A second wave with spin coupled by a non-abelian $\mathrm{SU}(2)$ doublet bundle** (explicitly verified in [m111_spin_vs_forms.py](m111_spin_vs_forms.py): $\rho(c_1) = i\sigma_1$, $\rho(c_2) = i\sigma_2$, $\rho(c_3) = i\sigma_3$, $\rho(L) = \frac{1}{\sqrt 2}(I_2 + i\sigma_3)$, $\rho(P) = \frac{i}{\sqrt 2}(\sigma_1 - \sigma_3) \in 2O \subset \mathrm{SU}(2)$). On the 4-component bundle $S_3 \otimes \mathbb{C}^2$:
     - $(\widetilde{U}(c_j) \otimes \rho(c_j))^2 = (-I_2)\otimes(-I_2) = +I_4$ (**closes all cone circles**);
     - $\rho(P)$ supplies a second minus sign canceling $\widetilde{U}(P)$'s minus sign (**closes the orientation-reversing conjugation**);
     - $\rho([A, B]) = -I_2$ cancels $\widetilde{U}(m) = -I_2$ (**aligns both special points, giving net hand `+1`**).
   - *(Note: an $\mathrm{O}(2)$ charge-conjugating 2-wave doublet $\rho(c_j) = i\sigma_3, \rho(P) = \sigma_1$ also closes the cone circles, but stays abelian on $F_2$, so $\rho([A, B]) = +I_2$ leaves net hand **`0`**!)*
   - **Crucially, $S_3 \otimes \mathbb{C}^2$ with the $\mathrm{SU}(2)$ doublet IS locally the forms $\Lambda^{\text{even}} T^* X_n$** — so rescuing spin on $X_n / \langle h \rangle$ with a hand forces you right back into an integer-spin (1-turn) bundle!

---

## 3. Question 3: Strict Accounting for "Matter Is the Forms"

1. **What IS removed (`A164`'s "one full turn vs two full turns" fork):**
   - Between *one wave with spin* (2 turns, $\mathrm{Pin}/\mathrm{Spin}$) and *forms* (1 turn, $\mathrm{O}(3)$), there is **no longer a free choice**: one wave with spin has `0` hand on $X_n$ and cannot live on $X_n / \langle h \rangle$ at all (not even as $\mathrm{Pin}^c$). Any field that lives on $X_n / \langle h \rangle$ with nothing added must come back after **one** full turn (and even rescuing spin with a hand requires adding an $\mathrm{SU}(2)$ doublet, returning to a 1-turn bundle).
2. **Strict count against `B2071`'s Row 3 (`2` choices: *"matter is the forms; one half of them, the hand by the parity, and not both"*):**
   - **Under the binary reading of Row 3's first choice** (*Dirac on one spinor vs $d + d^*$ on forms*, the two minimal first-order operators): **takes `1` choice off** Row 3 (`2 -> 1`, leaving only *"the hand by the parity of the degree"* — bringing `B2075`'s `14`/`15` yes/no + `{3}` down by `1` to **`13`/`14` yes/no + `{3}`**).
   - **Under the strictest cold-eye reading** (where all $\mathrm{O}(3)$ fields compete, not just one spinor vs forms): **takes `0` choices off** Row 3 (leaving `2`), because ruling out half-integer spin leaves all integer-spin / $\mathrm{O}(3)$ bundles open — choosing *forms with $d + d^*$* over scalars alone, higher symmetric tensors, or twisted forms (*"a direction"*, `B2071` §4) still takes `1` choice, plus `1` for *"hand by the parity of the degree"* (and 4D spin still sits inside Row 4).

---

## 4. Pre-Registered Expectations Scorecard (`693e9ea3c`)

| Expectation | Pre-registered prediction | Computed result | Verdict |
|---|---|---|---|
| **E1 (Q1)** | $I_{\text{pt}}(n, \lambda) = \pm 1/4$ for all $n \ge 1$ and all $\lambda^{2n} = -1$; 1 wave gives `0`; minimum `2` waves (`floor(k/2)` max hand, symmetric $\rho(m) = -I_k$ iff $k$ even) | Verified numerically ($n=1\dots 24$, max err `8.091e-15`), symbolically ($n=1\dots 6$), and on flat 3-tori ($n=1, 2, 3$ hexagonal) | **PASS** |
| **E2 (Q2)** | Integer-spin / forms live on $X_n / \langle h \rangle$ with nothing added; 1 spinor fails even with $\mathrm{U}(1)$ ($\mathrm{Pin}^c$) or $\mathrm{SU}(5)$; requires non-abelian $\mathrm{SU}(2)$ doublet (`2O`), landing back in 1-turn bundle | Verified across all `42/42` odd runs ($N \le 8$): `0` 1D $\mathrm{Pin}^c$ solutions; explicit `2O` matrices satisfy all relations & yield net hand `+1`; $\mathrm{O}(2)$ doublet closes cone circles with hand `0` | **PASS** |
| **E3 (Q3)** | Kills `A164`'s 1-turn vs 2-turn fork (`-1` off Row 3 if binary spinor-vs-forms; `0` off under strictest count against all $\mathrm{O}(3)$ fields); parity-hand choice stays | Confirmed with transparent dual-convention strict accounting | **PASS** |
| **E4 (Scope)** | Blind, `0 of 19`, zero data touched | Strictly data-free, blind maintained | **PASS** |
