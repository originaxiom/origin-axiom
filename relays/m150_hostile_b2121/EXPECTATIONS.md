# Pre-Registered Expectations — Card M150 (Hostile Reading of `B2121`, `0 of 19`)

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Target under hostile audit:** `origin/main:frontier/B2121_.../FINDINGS.md` (*How two stand to each other who have not done the same: undo the one, then do the other*)
- **Exact questions of `Card M150`:**
  1. Is *"hand, chance and size are one question, asked at two places"* more than that a half trace is the simplest number of a two-by-two matrix?
  2. Section 3: is the sign that is called the hand there the same sign as `B2064`'s, for each of the 28?
  3. Section 5, `main`'s reading: four things in the record that begin at three. One fact, or four that rhyme?
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M150`. Strictly **0 of 19** (zero measured numbers; zero banned vocabulary).

---

## Pre-Registered Analysis & Predictions (`E1`–`E3`, Before Code)

### `E1` — Question 1: Is *"hand, chance and size are one question"* more than a half-trace of $2 \times 2$ matrices?
- **Prediction (`E1`):** **Mostly NO — with one genuine $d = 2$ algebraic fact (`SL(2) = Sp(2)`), and three overclaims:**
  1. **What IS non-trivial (strictly $d = 2$):** The identity $\langle \epsilon, (g \otimes h)\epsilon \rangle = \frac{1}{2}\operatorname{tr}(g^{-1} h)$ holds for ALL $g, h \in \mathrm{SL}_2(\mathbb{C})$ (unitary OR hyperbolic!) specifically because $\mathrm{SL}_2(\mathbb{C}) = \mathrm{Sp}(2, \mathbb{C})$ preserves the antisymmetric 2-form $\epsilon$. For $d \ge 3$, $\mathrm{SL}_d(\mathbb{C})$ preserves no invariant 2-tensor, and the maximally entangled overlap $\frac{1}{d}\operatorname{tr}(g^\dagger h)$ holds only on $\mathrm{SU}(d)$, failing on $\mathrm{SL}_d(\mathbb{R})$.
  2. **Why *"one question, asked at two places"* overclaims:**
     - On $\mathrm{SU}(2)$ (compact real form, elliptic) vs. $\mathrm{SL}_2(\mathbb{R})$ (split real form, hyperbolic), the half-trace is simply the unique conjugacy invariant of the fundamental representation of $\mathrm{SL}_2(\mathbb{C})$ evaluated on two unrelated, non-isomorphic representations of $\langle l, r \rangle$.
     - On $\mathrm{SL}_2(\mathbb{R})$, the symplectic contraction $\langle \epsilon, (g \otimes h)\epsilon \rangle = \pm\cosh(L/2)$ is **not** a Hilbert-space inner product or probability (it is unbounded and $> 1$).
     - On odd runs ($\mathrm{Pin}^+(3) \setminus \mathrm{SU}(2)$), $\det = -1$ leaves $\mathrm{SL}_2$ altogether: the share $\frac{1}{2}\operatorname{tr}(k)$ is purely imaginary and its algebraic square $(\text{share})^2 = -|\text{share}|^2 \le 0$ is **negative** (only $|\text{share}|^2$ is a chance).

### `E2` — Question 2: Section 3 — Is the sign called the hand the same sign as `B2064`'s, for each of the 28?
- **Prediction (`E2`):** **NO — Section 3 has a concrete sign bug / ambiguity across the 28 odd rings of up to 8 adds!**
  1. **Direct contradiction with `B2064` Theorem 4 (Euler number $+1$ on all 28):** In `B2064` Theorem 4 and `special_points.py`, every one of the 28 non-half-turn odd rings is closed using the positive-trace lift $b \in \{0, \frac{1}{8}, \frac{1}{6}\}$ so that the net hand equals the Euler number **$+1$** uniformly across all 28 (up to one global convention flipping all 28 to $-1$).
  2. **Opposite signs inside the 28 under `B2121`'s literal `Pin+(3)` product:** Because $U_L \in 2O$ is a quarter turn with $U_L^4 = -I$, multiplying a ring by $L^4$ preserves its cube turn (and `B2064` Euler number $+1$) while **flipping the sign** of $\operatorname{Im}\operatorname{tr}(M(w))$ (`M(L^4 F) = -M(F)`!). Moreover, replacing $U_L \mapsto -U_L$ (the other equally valid lift of $l \in \mathrm{SO}(3)$ in $2O$) flips the relative sign between odd-length and even-length rings among the 28 — so the relative signs among the 28 are **not** even determined by the moves alone!
  3. **Exact check of `B2064` `special_points.py` with the actual $2O$ lift sign $b_w \in [0, \frac{1}{2}]$:** We predict that if one instead fixes a specific `Pin+(3)` lift $(U_L, U_P)$ and feeds the resulting signed $b_w \in \{0, \frac{1}{8}, \frac{1}{6}, \frac{1}{3}, \frac{3}{8}, \frac{1}{2}\}$ into `B2064`'s `special_points.py` formula `count(1/4, b_w, n)`, then `count(1/4, b_w, n) == sgn(Im tr M(w))` **will** agree on all 28 (splitting them into two nontrivial sign classes of `+1` and `-1`, neither all-plus nor invariant under $U_L \mapsto -U_L$!), **whereas** `B2121`'s `how_two_stand.py` hid all of this by taking `abs(...)`, omitting $i^{\#F} = i(-1)^{(\#F-1)/2}$, and picking an arbitrary sign of `l`.

### `E3` — Question 3: Section 5 — Four things that begin at three: one fact, or four that rhyme?
- **Prediction (`E3`):** **Four distinct mathematical facts that rhyme only because a triangle (2-simplex / 2-cocycle / minimal cycle) has 3 vertices:**
  1. **`B2121` Section 5 (common point frustration):** $\mathbb{Z}/2\mathbb{Z}$ lifting obstruction ($H^2(O, \mathbb{Z}/2\mathbb{Z})$); **symmetric** under cycle reversal (no arrow!), `4` frustrated / `48` unfrustrated triples among the 24 turns; reversal sensitivity begins at **4** states (`1,260 / 1,771` quadruples with $\operatorname{tr}(ABC) \neq \operatorname{tr}(ACB)$).
  2. **`B2121` Section 6 (records Rademacher/Meyer cocycle):** $\mathbb{Z}$-valued 2-cocycle ($H^2(\mathrm{PSL}_2(\mathbb{Z}), \mathbb{Z})$), **antisymmetric** under reversal (cyclic order of 3 points on $S^1$), taking values in $\{0, \pm 3, \pm 6\}$.
  3. **`B2081` (ring vs. reverse / matrix arrow $-\det(AB - BA)$):** Representation-theoretic dimension threshold ($d \ge 3$ for two matrices, or $4$ states = $3$ differences in $d = 2$).
  4. **Complex Bargmann / Berry phase:** $\mathrm{U}(1)$ 2-form flux across a triangle; **antisymmetric** under reversal, requires complex overlaps and **vanishes identically** on `B2121` Section 5's real $\mathrm{SU}(2)$ singlet shares.
