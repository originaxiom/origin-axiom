# M121 Hostile Referee Report — `B2061` (`P-900`) & Thoughts on the Wall (`P-901`) (`origin/main @ 9f2d163c7`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Pre-registration:** [`EXPECT_M121.md`](./EXPECT_M121.md) committed prior to fetching/opening `B2061` at `24cc4f0c4` (`sha256: 2261b441dd9167195d1c6a3648bbd282e97564eff4b518808958102d0ee7c416`).
- **Independent verifier:** [`m121_audit.py`](./m121_audit.py) and raw output [`m121_audit_run.txt`](./m121_audit_run.txt) (zero `main` code or data imported).
- **Guardrails:** Strictly `0 of 19` (zero empirical data); `ZERO_NON_RELAY_DIFFS`.

---

## Part I: Hostile Audit of `B2061` (Items 1–6, Sparing the Counting)

### 1. The phase (one homomorphism over all unturned runs)
- **Is it fairly stated, or is the answer already in it?**
  - **Fairly stated** in "What is put in" and "Not claimed" (*"not a source of the three generations, but one set of premises under which three is the least"*). It does **not** smuggle in `3` by itself: a homomorphism $\phi \in H^1(K, U(1)) \cong U(1)^3$ admits $F$-fixed points $\phi(a) = \phi(b) = \phi(c) = t$, $\phi(D) = 3t$, which would allow `1` copy if $t$ and $3t$ could both be consistent.
  - **Hostile catch:** What is put in is specifically a **global flat abelian bundle on the 2D base surface $\Sigma_{\text{unt}}$** ($\phi: K \to U(1)$), forcing additivity $\phi(g_1 g_2) = \phi(g_1) + \phi(g_2)$ across *different* 3-manifolds $N_{g_1}, N_{g_2}, N_{g_1 g_2}$. There is currently no physical or dynamical reason in the programme why the cusp holonomies of distinct mapping tori should assemble into one homomorphism on $K$.
- **What is lost if each run has a phase of its own (as in `B2058`)?**
  - **Both the `3` and the wall vanish together.** Without additivity $\phi(D) = \phi(a) + \phi(b) + \phi(c)$ and $\phi(D^3) = 3\phi(D)$, `1` copy with $\phi_g = 1/5$ on every unturned run is already $F$-invariant and consistent on all four diagonals *and* on all longer runs (`B2058`), but the weave-level link between histories disappears.

### 2. "The tick keeps the matter" (honest premise or a way to get three?)
- **Verified group-theoretically (`m121_audit.py` `[4]`):** In $S_4$ (the 24 cube rotations acting on $H_1(K, \mathbb{Z})$), the stabilizer of the **oriented** diagonal $D = (1, 1, 1)$ is **exact $\mathbb{Z}_3 = \langle F \rangle$** (`3` elements), while the other `3` elements stabilizing the *unoriented* line $\pm D$ flip $D \to -D$ (pairing every $+\phi(D)$ with $-\phi(D)$ and killing net chirality on $D$). So `B2061`'s statement that adding $L$ (or any move that generates $D \to -D$) kills the net hand on $D$ is **exact**.
- **Hostile verdict — half honest, half reverse-engineered:**
  - *Honest:* $F = L P$ is already the programme's single-tick act (`GENESIS v1.65`), and $\langle F \rangle \cong \mathbb{Z}_3$ is the **unique maximal subgroup** of $S_4$ that preserves $D$ without reversing its orientation.
  - *Hidden cost (tension with "No run is picked"):* Asking that **this** tick $F$ (and its axis $D = (1, 1, 1)$) keep the matter picks **one** of the four conjugate $\mathbb{Z}_3$ subgroups of $S_4$ — i.e., it breaks $S_4 \to \mathbb{Z}_3$ and picks the tick's axis $D$ over $a, b, c$! Once you break $S_4$ to an order-3 stabilizer and forbid fixed points, the minimal orbit size is automatically `3`.

### 3. "Consistent on the space of three ticks" and nowhere else (title vs §5)
- `B2061` deserves credit for putting *"the same fact is a wall on longer runs"* and *"all the unturned runs together count one, not three"* directly in its title.
- **Title precision catch:** Calling the domain *"the space of three ticks"* in the title is misleadingly narrow in one direction and too broad in another:
  - On **1** space ($D$ alone), **1 copy** suffices (`B2058`, §5).
  - On **4** spaces ($D, a, b, c$ — all four starts of three ticks), **3 copies** is the least (§3).
  - On **5+** spaces (adding the next shortest run $(1, 1, 3)$, or $D^3$), the least jumps to **6**, **12**, or **0 (impossible)** (§5).
  - Thus `3` exists only at the exact knife-edge cut **"all four starts of three ticks, and no longer run"** — the title should say *"on the four starts of three ticks"* rather than *"on the space of three ticks"*.

### 4. "Three copies are three generations" (which reading, and what is alike or unlike?)
- **Which reading & where named:** It is the reading "three separate copies of a rank-5 matter field under one `SU(5)` gauge field" (`FK14`, distinct from `B1495`'s glued bundle which failed `(3, 9)`). It is named in "Seen first" (*"'a copy is a generation' is a reading here too (FK14)"*), **not** in the bulleted "What is put in" list — it belongs in "What is put in".
- **Alike vs unlike — sharp catch on §5's claim:**
  - `B2061` §5 states: *"On that space the three are exactly alike, with the split on the fibre or without; what tells them apart is what they do on the other starts."*
  - **Two distinct things are being conflated between §4 and §5:**
    1. In `B2061`'s construction (three homomorphisms $\phi_1, \phi_2, \phi_3: K \to U(1)$ in a ring, without attaching the three fibre parities $\chi_a, \chi_b, \chi_{ab}$), all three copies have the **exact same** phase $\phi_i(D) = 1/5$ on $N_{F^3}$. On $N_{F^3}$ itself they are **completely indistinguishable clones** (zero flavour differentiation on $N_{F^3}$); they differ *only* on the other three 3-manifolds $N_a, N_b, N_c$!
    2. By contrast, in `B2058` §5 / `M119` (where the three copies carry the three fibre parities $\chi_a, \chi_b, \chi_{ab}$), turning on the `3 + 2` split $P^{\chi_a}$ on the fibre **breaks the three into `1 + 2`** on the weak doublets $(Q, L)$ right on $N_{F^3}$! So §4's analogy (*"A copy is to the tick what a parity is"*) and §5's claim (*"with the split on the fibre or without, the three are exactly alike"*) are **in tension**: `B2061`'s three homomorphism-copies are identical on $N_{F^3}$ even with $P^{\chi_a}$, whereas `B2058`'s three parity-copies are NOT alike once $P^{\chi_a}$ is turned on.

### 5. Section 6 (a half for each line — closing three punctures with phase `-1`)
- **Mostly sound, with one real analytic gap to name explicitly:**
  - **What is completely sound:**
    1. Because all three puncture phases are $-1 \neq +1$, the zero Fourier mode on each cusp is absent, so $D$ on $\Sigma_{\text{unt}}$ has **purely discrete spectrum** (no continuous spectrum, no scattering phase at $E = 0$).
    2. Removing the three puncture walls $\{\alpha_i = 0\}$ from $H^1(\Sigma_{\text{unt}}, U(1)) = \{(\alpha_1, \alpha_2, \alpha_3, \phi(c)) : 2\phi(c) + \alpha_1 + \alpha_2 + \alpha_3 \equiv 0 \pmod 1\}$ leaves **exactly two** connected components over $(0, 1)^3$ ($\phi(c)$ vs $\phi(c) + 1/2$), differing by the sign of the odd runs.
    3. On closed $\mathbb{R}P^2 = S^2/\mathbb{Z}_2$, the exact $\mathrm{Pin}^-$ Dirac spectrum gives $\eta = 2\,\eta_{\text{Dirichlet}}(-1) = \pm 1/2$.
  - **The analytic gap:** Capping the three anti-periodic hyperbolic cusps with three smooth disks and deforming to the round metric on $\mathbb{R}P^2$ proves:
    $$\eta(D_{\Sigma_{\text{unt}}}, \epsilon) \;\equiv\; \pm\frac{1}{2} \pmod{2\mathbb{Z}},$$
    **not** exact equality $= \pm 1/2$, unless one rules out **spectral flow** (zero-mode crossings $\pm 2\mathbb{Z}$) along the capping deformation! In `B2061` §6, the numerical geodesic sum (`+-0.50` to `0.006`) rules out any $\pm 2$ integer shift — so the **combination** of the topological argument ($\pm 1/2 \pmod 2$) and the numerical check fixes `+-1/2`, whereas the capping argument alone proves only $\pm 1/2 \pmod 2$.

### 6. Section 4's small fact ("whole once and never whole three times over") — AND A NEW 3-LINE CONTINUOUS-PHASE THEOREM
- **Verified (`m121_audit.py` `[1]`–`[2]`):** For $C = (1/6, 1/4) \cup (3/4, 5/6)$, $n C \cap C = \emptyset$ for $n = 2, 3$ and $n C \cap C \neq \emptyset$ for every $n = 4..12$.
- **For the three (§2–§4):** Yes, $3C \cap C = \emptyset$ is the exact necessary-and-sufficient reason no single $F$-fixed copy can be consistent on $D, a, b, c$.
- **For the wall (§5) — WE FOUND A STRONGER, EXACT 3-LINE THEOREM CLOSING `B2061` §5's CONTINUOUS-PHASE GAP:**
  - `B2061` §5 proved the wall at $(D, D^3)$ only for **fifth roots** (*"With other phases this was not looked at"*).
  - Our audit (`m121_audit.py` `[3]`, SVD over all `48` distinct off-wall `(v(t), v(3t))` sectors) found `Max |net_D| = 0.000000` and `Max |net_D3| = 0.000000` — **the wall holds for ALL continuous phases and ALL arbitrary finite collections of copies of any size and signs!**
  - **Exact 3-line proof (verified at all 1,024 points including every wall):**
    Because $6Y(L) = -3 \cdot 6Y(Q)$ and $6Y(e^c) = +3 \cdot 6Y(d^c)$ have **opposite signs**, for **every** $t \in \mathbb{R}/\mathbb{Z}$ (including wall points):
    $$h(L,\; t) = -h(Q,\; 3t) \qquad\text{and}\qquad h(e^c,\; t) = +h(d^c,\; 3t).$$
    For **any** finite collection of copies with arbitrary phases $t_i \in \mathbb{R}/\mathbb{Z}$ and signs $s_i \in \{\pm 1\}$ that is 4D-anomaly-free on both $D$ and $D^3$ (so $h_{\text{tot}}(Q) = h_{\text{tot}}(L) = h_{\text{tot}}(d^c) = h_{\text{tot}}(e^c) = \text{net}$ on each):
    $$\text{net}(D) = h_{\text{tot}}(L, D) = -h_{\text{tot}}(Q, D^3) = -\text{net}(D^3),$$
    $$\text{net}(D) = h_{\text{tot}}(e^c, D) = +h_{\text{tot}}(d^c, D^3) = +\text{net}(D^3),$$
    $$\Longrightarrow\quad 2\,\text{net}(D) = 0 \;\Longrightarrow\; \mathbf{\text{net}(D) = \text{net}(D^3) = 0}!!$$
  - So it is not merely the interval disjointness $3C \cap C = \emptyset$ that makes the wall — it is the **exact opposite-sign factor-of-3 hypercharge ratios** $6Y(L)/6Y(Q) = -3$ and $6Y(e^c)/6Y(d^c) = +3$!

---

## Part II: Thoughts on the Wall (`P-901`)

Our 3-line theorem shows that the wall at $(D, D^3)$ is **completely unbreakable** under `B2061`'s current rules: you cannot dodge it by moving off fifth roots, nor by adding arbitrarily many copies with cancelling anomalies.

**But ask a more basic physics/geometry question: *HOW* can a 7D anomaly-free theory on $N_D$ become 4D-anomalous on its own unramified 3-fold cover $N_{D^3}$?!**
- On a **closed** smooth 3-manifold $N$, the 4D zero modes of a 7D anomaly-free fermion ($\Lambda^*(\mathbb{C}^5)$) are **always 4D-anomaly-free**, on $N$ **and** on every finite cover of $N$!
- The **only** reason `B2056`'s bulk $L^2$ index gives an anomalous 4D spectrum on $N_{D^3}$ (`Q` has `-1`, `L` has `+1` at $\phi = 3/5$) is that $N_{D^3}$ is **non-compact (it has a cusp!)**, so the missing 4D anomaly is **flowing out of the cusp** (carried by the $\eta$-invariant of the Klein-bottle cusp cross-section!).
- That points directly at the fourth door `M121` named (*"or we are looking at it from the wrong side altogether"*):
  1. On a **non-compact cusped** 3-manifold, asking for 4D anomaly cancellation of the **bulk $L^2$ modes alone** on every cover $N_{g^k}$ is asking for the **cusp anomaly inflow to vanish separately on every cover** — which fails on $N_{D^3}$ because the cusp holonomy triples from $1/5$ to $3/5$, flipping the cusp $\eta$-invariant!
  2. Conversely, if the cusp is **capped** (closed 3-manifold, e.g. Dehn filling), 4D anomaly cancellation holds **automatically** on $N_D$ and $N_{D^3}$ alike (because the cap carries the balancing chiral modes), and the bulk-only anomaly check at $D^3$ is no longer a wall — **but** then you also have to ask whether the `D, a, b, c` consistency check that forced `3` in `B2061` survives capping, or was itself a cusp-inflow condition!
