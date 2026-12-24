# M122 Hostile Referee Report — `B2063` (`P-901`) (`origin/main @ 2da68a5dd`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Pre-registration:** [`EXPECT_M122.md`](./EXPECT_M122.md) committed prior to fetching/opening `B2063` at `8a4e6df55` (`sha256: ccd6be8b4a8932b2c430bf1ebfc946cec7db9eaf65f9bef43db3a8e14ba4ff63`).
- **Independent verifier:** [`m122_audit.py`](./m122_audit.py) and raw output [`m122_audit_run.txt`](./m122_audit_run.txt) (zero `main` code or data imported).
- **Guardrails:** Strictly `0 of 19` (zero empirical data); `ZERO_NON_RELAY_DIFFS`.

---

## Executive Verdict (All Six Items of `M122`, Sparing the Counting)

### 1. "No extra sign" & the square of the swap on the whole field
- **Convention check:** On a spinor bundle $S \otimes E$ over a non-orientable 3-manifold, individual signs are **convention-dependent** — changing `Pin+` ($T_{\text{spin}}^2 = +1$) to `Pin-` ($T_{\text{spin}}^2 = -1$) multiplies $T_{\text{spin}}$ by $i$ and can be absorbed into $T_{\text{int}} \mapsto -i T_{\text{int}}$, leaving the physical total operator $T_{\text{tot}} = T_{\text{spin}} \otimes T_{\text{int}}$ unchanged. `B2063` handles this properly by stating the condition **on the whole field, spin included** (*"With Pin+, on the whole field, spin included"*): what is convention-independent is **$T_{\text{tot}}(P)^2 = +1$** (verified: `(+1)(i^2)(M^2)(u(P)^2) = (+1)(-1)(+1)(-1) = +1`, err `3.16e-16`), which is equivalent to `Pin+` with $T_{\text{int}}(P) = i M u(P)$ OR `Pin-` with $T_{\text{int}}(P) = M u(P)$.
- **Honest premise, and how many?** It is an honest premise (clearly distinguished in "Not claimed" from other lifts), and it bundles **two** binary choices (as §1's parenthetical note acknowledges):
  1. $T_{\text{tot}}(P)^2 = +1$ (vs $-1$, which gives phases `0, 1/2` and zero hand everywhere);
  2. Keeping the adds' relation $(L R^{-1} L)^2 = -I$ without an extra sign (i.e. a true representation of $\mathrm{GL}(2,\mathbb{Z})$, verified `err 1.10e-15`).

### 2. "The two halves" (§3) — is "one half and not both" really gone, or has it changed its work again?
- **Partially gone, partially changed its work (two catches):**
  - **What IS genuinely new:** With $\mathcal{C}_7 \Psi = \Psi$ imposed, antilinearity of $\mathcal{C}_7$ flips $i \mapsto -i$, so $T_{\text{int}}(P) = i M u(P)$ **forces** $M$ to anticommute with $\star_5$ (`||star5 conj(i M) star5^-1 - (i M)|| = 0.00e+00`) — genuinely splitting the 32-dim $\Lambda^*(\mathbb{C}^5)$ into two opposite-$M$ conjugate halves (`16` with $+1$, `16bar` with $-1$).
  - **Catch A (`M116` still does the 2-to-1 work):** Without the 7D symplectic-Majorana condition $\mathcal{C}_7 \Psi = \Psi$ (which `B2063` already counts in "What is put in"), `16` ($M = +1$, phase $+1/4 \implies \mathbf{16}_L$) and `16bar` ($M = -1$, phase $-1/4 \implies \overline{\mathbf{16}}_R = \mathbf{16}_L^c$) STILL give **two** generations of the same hand, not one!
  - **Catch B (`SU(5)` vs `Spin(10)`):** As §3 itself notes, `M` is uniquely fixed (up to overall sign) **only if `Spin(10)` is gauged**. Under `SU(5)` alone, `M` has three independent signs on $(\mathbf{1}, \overline{\mathbf{5}}, \mathbf{10})$ (two tied by 4D anomalies, and the singlet $\mathbf{1}$ completely free) — so `Spin(10)` is what fixes the halves cleanly, at a direct price in §5 (see Item 6).

### 3. "What the moves do to the gauge index: nothing"
- **Stated plainly:** Yes — both in "What is put in" (*"The moves do nothing to it: it is an index and not the records' own space"*) and in "What it costs" (*"The reason for five"*).
- **What is lost if the `5` IS the records' own space (level-5 Weil representation):** Everything in `B2063`. If the moves act on `5` via $\mathbb{F}_5$, then `P` acts non-trivially on the `3` and `2` of `5`, destroying the uniform phase `1/4` across `Q, u, d, e, L` and returning immediately to `B2056` (where only the weak doublets get a hand at `1/4` and the singlets sit on the wall). Conversely, keeping `B2063` detaches the gauge group (`SU(5)` or `Spin(10)`) completely from the records — any complex representation of any gauge group would work identically.

### 4. The cusp — with all states gapped there, what from `M118` or `M121` is still open?
- **Solved:** The gapless-$\nu$ wall obstruction of `M116`–`M118` is **genuinely resolved** — all 16 states (including $\nu$) have phase $\pm 1/4$ ($e^{\pm i\pi/2} = \pm i \neq \pm 1$), so all 16 states are gapped along the cusp and the 7D $\eta$-invariant is no longer obstructed by a continuous spectrum down to $E = 0$.
- **Still open (and mostly acknowledged by `B2063`):**
  1. **`P-902` (cusp anomaly inflow / open cusp):** Explicitly listed in "What is put in" and "Not claimed" (*"Anything if the cusp is closed (P-902)"*). Even with all 16 states gapped, the non-zero bulk 4D chiral index still balances against the cusp boundary; closing the cusp kills the index to `0`.
  2. **`M118`'s `3 + 2` split choice:** Explicitly listed in "What is put in" (*"that it has the type 3 + 2 (M118)"*), still unchosen dynamically over `4 + 1` and `5 + 0`.
  3. **7D $\mathrm{Pin}^+$ / $\mathbb{Z}_4$ anomaly (minor note):** `B2063` cites Garcia-Etxebarria & Montero (2018) from memory for `16` Weyl fields cancelling the $\mathbb{Z}_4$ anomaly; in 7D on $\Lambda^*(\mathbb{C}^5) = \mathbf{16} \oplus \overline{\mathbf{16}}$ (`32` Dirac-equivalent = `0 mod 32`), all bulk 7D parity anomalies cancel just as verified in `M118`.

### 5. The split on `L L P` — independent verification
- **VERIFIED EXACTLY (`0.00e+00`) under our own construction (`m122_audit.py` `[3.1]`):**
  - $L^2 P = \bigl(\begin{smallmatrix}2&1\\1&0\end{smallmatrix}\bigr) \equiv \bigl(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\bigr) \pmod 2$, which swaps $\chi_a \leftrightarrow \chi_b$ and fixes **only** $\chi_{ab}$.
  - In our exact $2O \subset SU(2)$ lift, $u(L^2 P) = \operatorname{diag}(e^{-3i\pi/4}, e^{+3i\pi/4})$ is a $90^\circ$ rotation about the $z$-axis ($q_{ab} = -i\sigma_3$), satisfying **`||[u(LLP), q_ab]|| = 0.00e+00`** (while `||[u(LLP), q_a]|| = ||[u(LLP), q_b]|| = 2.00`).
  - Both untwisted $(u, d, e, \nu)$ and $\chi_{ab}$-twisted $(Q, L)$ have the **exact same** eigen-angles `[5/8, 7/8]` for $i u(L^2 P)$ and the **exact same** net hand `S = -2` (one generation of one hand).
  - Our 7D reality condition $\mathcal{C}_7$ also survives intact on `L L P` (`||star5 conj(P_SM) star5^-1 - P_SM|| = 0.00e+00`, `||q_ab^T J_2 q_ab - J_2|| = 0.00e+00`, `||star5 conj(i M) star5^-1 - (i M)|| = 0.00e+00`).

### 6. "It costs the three": fairly said?
- **Fair, and `B2063` candidly lists both major costs** under "What it costs": (i) `B2061`'s three (`P-904`), and (ii) the reason for level `5` (`P-903`).
- **One extra internal tension worth naming explicitly:** Between §3 and §5, `B2063` faces a sharp gauge-group trade-off:
  - Gauging **`Spin(10)`** uniquely fixes `M` in §3 (no free signs on `1, 5bar, 10`), **but** the fibre parity $P_{\text{SM}}$ in §5 only breaks `Spin(10)` to **Pati–Salam** $SU(4) \times SU(2) \times SU(2)$ (verified centralizer dim `21 / 45`), not the Standard Model.
  - Gauging **`SU(5)`** gives the Standard Model in §5, **but** loses §3's uniqueness of `M` (leaving the singlet $\mathbf{1}$ sign free and relying on anomalies to tie $\overline{\mathbf{5}}$ and $\mathbf{10}$).
