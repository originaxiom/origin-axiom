# Card A2-L34 — Why the Leaves `k = 18 mod 27` Stay Dark at Every Level `3^m` (`M92`, `0 of 19`)

- **Seat:** `agy-002` (`fam3-v1-high-03`), branch `agy-002/verify`
- **Date:** `2026-12-02`
- **Answer:** **Exact all-level theorem proved for every `N = 3^m` (`m >= 3`), verified exhaustively on 100% of orbits on every leaf `k = 18 mod 27` at mod 27 (`6/6`), mod 81 (`18/18`), mod 243 (`54/54`), and mod 729 (`162/162` across all 27 dark leaves, `6,377,292` points), plus deterministic verification through `3^20`.**
- **Firewall:** Strictly data-free, object-terms only, **0 of 19**, **no Claim Card** (per `M92` and `M87` item 3), **zero edits outside `relays/`**.

---

## 1. Custody & Verification Artifacts

| Artifact | Path | Commit / SHA-256 (first 16 hex) |
|---|---|---|
| Pre-registered expectations (prior to all runs) | `relays/a2_l34_dark_leaves/EXPECT_A2_L34.md` | `8f050d608` / `25ff23c1e18e79e7` |
| Standalone verifier (`sage -python`, `libgap`) | `relays/a2_l34_dark_leaves/a2_l34_dark_leaves.py` | `32b746eb6cb6d3c6` |
| Raw JSON output & hash | `relays/a2_l34_dark_leaves/a2_l34_out.json` + `OUTPUT_SHA256.txt` | `a4708b0c823b1f72` |
| This report | `relays/a2_l34_dark_leaves/REPORT_A2_L34.md` | (this commit) |

---

## 2. The All-Level Theorem (Why `k = 18 mod 27` Stays Dark for Every `m >= 3`)

Let $N = 3^m$ ($m \ge 3$), with generators $C(x, y, z) = (y, z, x)$ and $\sigma(x, y, z) = (y, x, x y - z)$ of $\mathrm{PSL}_2(\mathbb{Z})$, and order-6 character $\rho(C) = \omega_3$, $\rho(\sigma) = -1$. Recall that clean halving `(a')` (`rho` factors through $G_O$ and $\psi = \rho|_S$ is trivial) holds **if and only if** the Schreier loop-weight group $K_O = \rho(\mathrm{Stab}_{\mathrm{PSL}_2(\mathbb{Z})}(p))$ is trivial (`|K_O| = 1`).

### Theorem 1 (Universal Zero-Coordinate Descent & Stabilizer Pinning on `k = 18 mod 27`)
For **every** integer $m \ge 3$, **every** leaf $k \equiv 18 \pmod{27}$ in $\mathbb{Z}/3^m\mathbb{Z}$, and **every** $\langle C, \sigma \rangle$-orbit $O$ on that leaf:
1. $O$ contains a point $p^* = (0, y^*, z^*) \pmod{3^m}$ with a coordinate equal to $0 \pmod{3^m}$.
2. The universal word $w := (C \circ \sigma)^4 \in \mathrm{PSL}_2(\mathbb{Z})$ fixes $p^*$ identically and satisfies $\rho(w) = (-\omega_3)^4 = \omega_3$ (order $3$).
3. Therefore $\omega_3 \in K_O$, i.e. **$3 \mid |K_O|$** on every orbit on $k \equiv 18 \pmod{27}$ at every level $3^m$ ($m \ge 3$). Whenever $\rho$ factors through $G_O$, **$3 \mid |\psi|$**, so **$\psi$ can never be trivial** and `(a')` never occurs. Combined with `fix_C = 0` (which bars `(a)`), **no orbit on any leaf $k \equiv 18 \pmod{27}$ ever halves at any level $3^m$ ($m \ge 3$).**

### Proof (Complete, Elementary, Constructive)
1. **Mod-3 / Mod-9 reduction:** Testing all $27$ triples in $\mathbb{F}_3^3$, $x^2 + y^2 + z^2 - x y z \equiv 0 \pmod 3$ has the unique solution $(0, 0, 0)$. Hence every point on a leaf $k \equiv 18 \pmod{27}$ writes uniquely as $(x, y, z) = (3a, 3b, 3c)$ with $a, b, c \in \mathbb{Z}/3^{m-1}\mathbb{Z}$, satisfying:
   $$a^2 + b^2 + c^2 - 3 a b c \equiv \frac{k}{9} \equiv 2 \pmod{3}.$$
   Since squares modulo $3$ are $\{0, 1\}$, **exactly one** of $(a, b, c)$ is divisible by $3$ and **the other two are units modulo $3$**. Applying $C^j$ ($j \in \{0, 1, 2\}$) moves the multiple of $3$ into the third slot, so $O$ contains a point $(a, b, c)$ with $3 \nmid a$, $3 \nmid b$, and $3 \mid c$.
2. **Action of the Vieta twist $T_a := C \circ \sigma$:** On $(a, b, c) \pmod{3^{m-1}}$,
   $$T_a(a, b, c) = C(b, a, 3ab - c) = (a, \; 3ab - c, \; b).$$
   Thus $T_a$ fixes $a$ and acts linearly on $(b, c)^T$ by $M_a = \begin{pmatrix} 3a & -1 \\ 1 & 0 \end{pmatrix} \in \mathrm{SL}_2(\mathbb{Z}/3^{m-1}\mathbb{Z})$. Computing $M_a^4$ explicitly:
   $$M_a^4 = \begin{pmatrix} 1 - 27a^2 + 81a^4 & 6a - 27a^3 \\ -6a + 27a^3 & 1 - 9a^2 \end{pmatrix} = I_2 + 3 A, \qquad A \equiv \begin{pmatrix} 0 & -a \\ a & 0 \end{pmatrix} \pmod{3}.$$
3. **3-adic lifting-the-exponent induction:** By induction on $r \ge 1$, assume $M_a^{4 \cdot 3^{r-1}} = I_2 + 3^r B_r$ with $B_r \equiv A \pmod 3$. Cubing gives
   $$M_a^{4 \cdot 3^r} = (I_2 + 3^r B_r)^3 = I_2 + 3^{r+1}\big(B_r + 3^r B_r^2 + 3^{2r-1} B_r^3\big) =: I_2 + 3^{r+1} B_{r+1},$$
   with $B_{r+1} \equiv B_r \equiv A \pmod 3$ since $r \ge 1$ and $2r - 1 \ge 1$.
4. **Constructive digit-by-digit descent to $c \equiv 0 \pmod{3^{m-1}}$:** At step $r \in \{1, \dots, m - 2\}$, suppose $3^r \mid c$ ($c = 3^r u$) while $3 \nmid a, 3 \nmid b$. For any $t \in \{0, 1, 2\}$, since $2r \ge r + 1$:
   $$\left(M_a^{4 \cdot 3^{r-1}}\right)^t \begin{pmatrix} b \\ c \end{pmatrix} \equiv \begin{pmatrix} b - t \cdot 3^r a c \\ c + t \cdot 3^r a b \end{pmatrix} \equiv \begin{pmatrix} b \\ 3^r(u + t a b) \end{pmatrix} \pmod{3^{r+1}}.$$
   Because **both $a$ and $b$ are units mod $3$**, $a b \not\equiv 0 \pmod 3$, so choosing $t \equiv -u (a b)^{-1} \pmod 3$ kills the $3^r$-digit of $c$ (`c' ≡ 0 mod 3^{r+1}`) while keeping $a$ fixed and $b' \equiv b \pmod{3^{r+1}}$ a unit. Repeating for $r = 1, \dots, m - 2$ (a single power $T_a^{4 K}$ with $0 \le K < 3^{m-2}$) yields $(a, b^*, 0) \in O$ modulo $3^{m-1}$, i.e. $(3a, 3b^*, 0) \in O$ modulo $3^m$.
5. **Stabilizer pinning:** Applying $C^2$ gives $p^* = (0, 3a, 3b^*) \in O$. Applying $C \circ \sigma$ to $(0, y^*, z^*)$ yields the exact 4-cycle
   $$(0, y^*, z^*) \xrightarrow{C \circ \sigma} (0, -z^*, y^*) \xrightarrow{C \circ \sigma} (0, -y^*, -z^*) \xrightarrow{C \circ \sigma} (0, z^*, -y^*) \xrightarrow{C \circ \sigma} (0, y^*, z^*).$$
   Thus $w = (C \circ \sigma)^4 \in \mathrm{Stab}_{\mathrm{PSL}_2(\mathbb{Z})}(p^*)$, and $\rho(w) = (\rho(C) \rho(\sigma))^4 = (-\omega_3)^4 = \omega_3 \ne 1$. $\square$

---

## 3. Complete Two-Regime Structure on Every Dark Leaf & Exact Contrast with `k = 9 mod 27`

### A. Exact Invariants Splitting Each Dark Leaf (`6` Orbits per Leaf at Every Level `m = 3, 4, 5, 6`)
On every leaf $k \equiv 18 \pmod{27}$ at level $N = 3^m$:
1. **Sub-leaf invariant (`3` sub-leaves per leaf):** Because $3 \mid (x, y, z)$, replacing $x \mapsto x + 3^m q$ shifts $x^2 + y^2 + z^2 - x y z$ by $3^m q (2x - yz) + 3^{2m} q^2 \equiv 0 \pmod{3^{m+1}}$. Hence $k_{m+1} := (x^2 + y^2 + z^2 - x y z) \bmod 3^{m+1}$ is a well-defined invariant splitting each mod-$3^m$ leaf into `3` sub-leaves.
2. **Unit-square invariant `J` (`2` regimes per sub-leaf):** For any point $(a, b, c)$ with $3 \nmid a, 3 \nmid b, 3 \mid c$, every move in $\langle C, \sigma \rangle$ either permutes the unit coordinates or maps $u \mapsto 3 c v - u \equiv -u \pmod 9$ (since $3 \mid c \implies 9 \mid 3 c v$), preserving $u^2 \bmod 9$. Thus the unordered pair
   $$J(a, b, c) := \{u^2 \bmod 9 : u \in \{a, b, c\},\; 3 \nmid u\} \subset \{1, 4, 7\}$$
   is an exact orbit invariant with sum $s_1 + s_2 \equiv k/9 \pmod 9$, splitting each sub-leaf into two regimes:
   - **Diagonal ($J = \{s, s\}$: `{1,1}` for `k=18 mod 81`, `{7,7}` for `k=45 mod 81`, `{4,4}` for `k=72 mod 81`):** Contains exact `2` fixed points of $\sigma$ (`(a_0, a_0, (3/2) a_0^2)` and `(-a_0, -a_0, (3/2) a_0^2)` by Hensel's lemma), pinning $\rho(\sigma) = -1$ **and** $\rho((C \circ \sigma)^4) = \omega_3$, forcing **`|K_O| = 6`** (`|psi| = 6`, `|S| = 2 · 3^{m-2}`, cyclic $C_{2 \cdot 3^{m-2}}$).
   - **Off-diagonal ($J = \{s_1, s_2\}$, $s_1 \ne s_2$: `{4,7}`, `{1,4}`, `{1,7}`):** Has `fix_sigma = 0` and admits an **explicit canonical $\mathbb{Z}/2\mathbb{Z}$-coloring** — the cyclic orientation of the three distinguished slots `(0-mod-3, s_1-mod-9, s_2-mod-9)`, which $C$ preserves identically and $\sigma$ flips identically! This forces $\rho_2(S) = 1$, while $w = (C \circ \sigma)^4$ pins $\rho_3(S) = \mu_3$, forcing **`|K_O| = 3`** (`|psi| = 3`). Even stronger: at $p^* = (0, 3a, 3b^*)$, $w = (C \circ \sigma)^4$ has exact order $3^{m-2}$ in $G_O$ and generates the **entire** point stabilizer:
     $$S(p^*) = \langle (C \circ \sigma)^4 \rangle \cong C_{3^{m-2}}$$
     (directly identifying the `S = C_9` Regime-II stabilizer found in `A2-L33` at mod 81!).

### B. Why `k = 9 mod 27` Escapes This Obstruction and Turns On `(a')` at Every Level `m >= 4`
On $k \equiv 9 \pmod{27}$, $a^2 + b^2 + c^2 \equiv 1 \pmod 3$, so **only one** coordinate is a unit ($3 \nmid a$) and **two** are multiples of $3$ ($3 \mid b, 3 \mid c$). In the descent formula $c' \equiv c + t \cdot 3^r a b \pmod{3^{r+1}}$, **$3 \mid a b$ kills the shift**! Specifically, orbits with equal 3-adic valuations $\{v_3(x), v_3(y), v_3(z)\} = \{1, r, r\}$ ($r \ge 2$, e.g. `(3, 3^r, 3^r)`) satisfy $v_3(xy) = r + 1 > r = v_3(z)$, preserving $\{1, r, r\}$ forever (`has_zero = False`, escaping zero coordinates completely):
- At level $m = r + 1$: $3 \cdot 3^{r-1} = 3^r \equiv 0 \pmod{3^{m-1}}$, so $M_a^4 \equiv I_2$ on $3^{r-1}\mathbb{Z}/3^r\mathbb{Z}$ **still fixes `(3, 3^r, 3^r)`**, pinning $|K_O| = 3$ (e.g. `(3, 9, 9)` at mod 27, `(3, 27, 27)` at mod 81, `(3, 81, 81)` at mod 243).
- At level $m = r + 2$ (`m >= 4`): $3 \cdot 3^{r-1} \not\equiv 0 \pmod{3^{m-1}}$, so $M_a^4$ moves `(3, 3^r, 3^r)` with order $3$, turning $(C \circ \sigma)^{12}$ ($\rho = 1$) into the stabilizer element and **switching `(a')` (`|K_O| = 1`) ON**!

---

## 4. Exhaustive Computational Verification (`0` Exceptions Across Every Tested Orbit & Level)

### A. Dark Leaves (`k = 18 mod 27`) — 100% Exhaustive Across Mod 27, 81, 243, and 729 (`0` Orbits Left Out)

| Level `N = 3^m` | Dark leaves | Total dark orbits | Diagonal orbits (`J = {s,s}`) | Off-diagonal orbits (`J = {s1,s2}`) | `rho` factors (GAP) | `w in Stab(p*)` (GAP) | `S(p*) == <w>` off-diag | Constructive descents verified | 2-color edges verified |
|---|---:|---:|---|---|---:|---:|---:|---:|---:|
| mod 27 (`3^3`) | `1` | `6` | `3 x` size `36`, `|G|=216`, `|S|=6`, `|psi|=6`, `fix_s=2` | `3 x` size `72`, `|G|=216`, `|S|=3`, `|psi|=3`, `fix_s=0` | `6 / 6` | `6 / 6` (`ordW=3`) | `3 / 3` | `324 / 324` pts | `432 / 432` |
| mod 81 (`3^4`) | `3` | `18` | `9 x` size `324`, `|G|=5832`, `|S|=18`, `|psi|=6`, `fix_s=2` | `9 x` size `648`, `|G|=5832`, `|S|=9`, `|psi|=3`, `fix_s=0` | `18 / 18` | `18 / 18` (`ordW=9`) | `9 / 9` | `8,748 / 8,748` pts | `11,664 / 11,664` |
| mod 243 (`3^5`) | `9` | `54` | `27 x` size `2916`, `|G|=157464`, `|S|=54`, `|psi|=6`, `fix_s=2` | `27 x` size `5832`, `|G|=157464`, `|S|=27`, `|psi|=3`, `fix_s=0` | `54 / 54` | `54 / 54` (`ordW=27`) | `27 / 27` | `236,196 / 236,196` pts | `314,928 / 314,928` |
| mod 729 (`3^6`) | `27` | `162` | `81 x` size `26244`, `|K_O|=6`, `fix_s=2`, `n_{x=0}=108` | `81 x` size `52488`, `|K_O|=3`, `fix_s=0`, `n_{x=0}=216` | — | — | — | `162 / 162` orbs (`6,377,292` pts) | — |
| `3^7..3^20` | — | — | — | — | — | — | — | `1,701 / 1,701` pts (`243` each at `m=7,8,9,10,12,15,20`) | — |

- Reduced-coordinate `(3a, 3b, 3c)` census was independently cross-checked bit-for-bit against direct full-$(\mathbb{Z}/N\mathbb{Z})^3$ enumeration at mod 27 (`118` orbits) and mod 81 (`489` orbits, `0` left out).

### B. Contrast on `k = 9 mod 27` (100% of Orbits, `0` Left Out)

| Level `N` | Total orbits on `k = 9 mod 27` | `|K_O| = 1` (`(a')`, `has_zero=False`) | `|K_O| = 3` (`has_zero=False`, next level's `(a')` seeds) | `|K_O| = 3` (`has_zero=True`) | `|K_O| = 6` (`has_zero=True`) | `fix_sigma > 0` |
|---|---:|---|---|---|---|---:|
| mod 27 | `9` | `0` | `3` (`v_3 = [1, 2, 2]`) | `3` (`[1, 2, 3]`) | `3` (`[1, 3, 3]`) | `0` |
| mod 81 | `63` | **`9`** (`v_3 = [1, 2, 2]`) | `9` (`v_3 = [1, 3, 3]`) | `36` (`27` mixed + `9` `[1, 3, 4]`) | `9` (`[1, 4, 4]`) | `0` |
| mod 243 | `297` | **`54`** (`27` `[1, 2, 2]` + `27` `[1, 3, 3]`) | `27` (`v_3 = [1, 4, 4]`) | `189` (`162` mixed + `27` `[1, 4, 5]`) | `27` (`[1, 5, 5]`) | `0` |

### C. Complete Table of `|K_O|` by Leaf `k mod 27` (All Orbit Sizes, Zero Left Out)

For `k = 0, 9, 18 mod 27` across mod 27, 81, and 243 (all sizes, zero left out), plus all remaining non-empty residues mod 27 at mod 27 (`118` orbits) and mod 81 (`489` orbits):

| `k mod 27` | mod 27 (`tot: K1/K2/K3/K6`) | mod 81 (`tot: K1/K2/K3/K6`) | mod 243 (`3\|k`, `tot: K1/K2/K3/K6`) |
|---:|---|---|---|
| **`0`** | `7: 1 / 0 / 3 / 3` | `48: 3 / 0 / 36 / 9` | `414: 36 / 0 / 351 / 27` |
| **`9`** | `9: 0 / 0 / 6 / 3` | `63: 9 / 0 / 45 / 9` | `297: 54 / 0 / 216 / 27` |
| **`18`** | **`6: 0 / 0 / 3 / 3`** | **`18: 0 / 0 / 9 / 9`** | **`54: 0 / 0 / 27 / 27`** |
| `4` | `41: 0 / 20 / 0 / 21` | `170: 0 / 104 / 0 / 66` | — |
| `13` | `9: 0 / 6 / 0 / 3` | `30: 0 / 18 / 0 / 12` | — |
| `22` | `15: 0 / 12 / 0 / 3` | `48: 0 / 36 / 0 / 12` | — |
| `1, 7, 10, 16, 19, 25` (each) | `3: 0 / 0 / 0 / 3` | `12: 0 / 0 / 0 / 12` | — |
| `2` | `3: 0 / 0 / 0 / 3` | `10: 0 / 0 / 0 / 10` | — |
| `5, 8, 14, 17, 23, 26` (each) | `1: 0 / 0 / 0 / 1` | `3: 0 / 0 / 0 / 3` | — |
| `11, 20` (each) | `2: 0 / 0 / 0 / 2` | `6: 0 / 0 / 0 / 6` | — |
| `3, 6, 12, 15, 21, 24` | empty (`0`) | empty (`0`) | empty (`0`) |

---

## 5. Pre-Registered Expectations Check (`EXPECT_A2_L34.md`)

- **P1 (`0` orbits with `|K_O| = 1` on `k = 18 mod 27` at mod 27, 81, 243):** **HELD** (`0/6`, `0/18`, `0/54`, and `0/162` at mod 729).
- **P2 (Mechanism coverage H1 vs H2):** **H1 HELD EVEN STRONGER THAN EXPECTED** — Mechanism **M1 alone** (zero coordinate + $w = (C \circ \sigma)^4 \in \mathrm{Stab}(p^*)$ pinning $\rho(w) = \omega_3$) holds on **100% of every dark-leaf orbit at every level $3^m$ ($m \ge 3$)**, proved constructively via the 3-adic lifting-the-exponent descent of $M_a^4 = I_2 + 3 A$. Mechanism **M2** (`fix_sigma = 2`) holds on the exact diagonal half ($J = \{s, s\}$, `|psi| = 6`), while the off-diagonal half ($J = \{s_1, s_2\}$, `|psi| = 3`) has `fix_sigma = 0`, an explicit canonical 2-coloring, and $S(p^*) = \langle (C \circ \sigma)^4 \rangle \cong C_{3^{m-2}}$.
- **P3 (Contrast table by leaf mod 27):** Delivered in Section 4C above.

0 of 19.
