# Card M160 (`P-987`, Hostile) — Pre-Registered Expectations: What Does the Strong Force Leave?

- **Seat:** `agy-exp` (`fam3-v1-high-02`), branch `agy/self-consistent-loop-2026-11-11`
- **Target audited (hostile, Front 2 of `docs/THE_PLAN.md` §5):** `P-987` (`agy-002`, `row 2582`, `relays/stage3_p982_p983_strong_audit/REPORT_STAGE3_P982_P983.md` @ `510dbc9f0`; cross-checked against `origin/main` `B2129/verification/two_checks.py` @ `4a9905421`).
- **Literature read in full BEFORE pre-registration:**
  - Y. Bai and D. Stolarski, *Phases of Confining SU(5) Chiral Gauge Theory with Three Generations*, *JHEP* **03** (2022) 113, `arXiv:2111.11214v1` (all 24 pages read).
  - C. Csáki, H. Murayama, and O. Telem, *Some Exact Results in Chiral Gauge Theories*, *Phys. Rev. D* **104**, 065018 (2021), `arXiv:2104.10171v2` (all 8 pages read).
  - S. S. Razamat and D. Tong, *Gapped Chiral Fermions*, `arXiv:2009.05037v3`; D. Tong, *Comments on Symmetric Mass Generation in 2d and 4d*, `arXiv:2104.03997v3`.
- **Scope & Guardrails:** Exact group-theoretic representation branching, 't Hooft anomaly matching, MAC Casimir tables, global symmetry/instanton selection rules, and exact comparison against the plain 4D $\mathrm{SU}(5)$ theory. Zero measured numbers; `0 of 19`.
- **Timestamp:** Pre-registered, committed, and pushed BEFORE writing or running any `M160` code.

---

## 1. The Claim Under Hostile Attack (`P-987`)

`agy-002` (`row 2582`) claims that among the partings of 5 letters (`5+0`, `4+1`, `3+2`), **only `3+2`** ($\mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm{U}(1)_Y$) leaves an unbroken long-range $\mathrm{U}(1)$ force and light charged matter once the strong force confines/condenses via Most Attractive Channel (MAC) tumbling, while `4+1` breaks $\mathrm{U}(1)_Q \to \mathbb{Z}_4$ and gaps/sterilizes all matter and `5+0` confines completely leaving everything gapped/sterile.

`docs/THE_PLAN.md` §5 specifies two explicit termination conditions for Front 2 (`P-987`):
1. *"a phase of another parting that keeps a long force"*, OR
2. *"the same rule for the plain theory"*.

---

## 2. Pre-Registered Predictions on All Three Questions of `M160`

### Question (1) — `4+1` ($\mathrm{SU}(4) \times \mathrm{U}(1)_Q$ with $N_f = 3$ families): *Is there a phase with the charge unbroken? Three bound together have charge $-4$, matching the free state's sums. Does it have to pair with that state, and is then anything left that shines?*
- **Prediction 1A (Exact $\mathrm{U}(1)_Q$-Unbroken Confining Phase Exists and Matches ALL Anomalies):**
  - Under $\mathrm{SU}(4) \times \mathrm{U}(1)_Q$ ($Q = \operatorname{diag}(+1, +1, +1, +1, -4)$), each family decomposes as $\mathbf{6}_{+2} \oplus \mathbf{4}_{-3} \oplus \bar{\mathbf{4}}_{-1} \oplus \mathbf{1}_{+4}$ (plus the $\mathrm{SU}(5)$-singlet $\mathbf{1}_0$).
  - The $\mathrm{SU}(4)$-charged sector $S = \mathbf{6}_{+2} \oplus \mathbf{4}_{-3} \oplus \bar{\mathbf{4}}_{-1}$ has one-loop beta function $b_0(\mathrm{SU}(4)) = +32/3 > 0$ (asymptotically free) and possesses TWO independent $\mathrm{SU}(4)$-anomaly-free Abelian symmetries: the gauged $\mathrm{U}(1)_Q$ (`(+2, -3, -1)`) and a global baryon-like symmetry $\mathrm{U}(1)_B$ (`(0, +1, -1)`), with per-family UV anomalies $\operatorname{Tr}_S(Q) = -4$, $\operatorname{Tr}_S(Q^3) = -64$, $\operatorname{Tr}_S(B) = 0$, $\operatorname{Tr}_S(B^3) = 0$, $\operatorname{Tr}_S(Q^2 B) = +32$, $\operatorname{Tr}_S(Q B^2) = -16$.
  - **Exact 3-fermion composite matching:** The two $\mathrm{SU}(4)$-singlet composite baryons $\mathcal{B} = \mathbf{6}\,\mathbf{4}\,\mathbf{4}$ (`Q = -4, B = +2`) and $\mathcal{B}' = \mathbf{6}\,\bar{\mathbf{4}}\,\bar{\mathbf{4}}$ (`Q = 0, B = -2`) saturate **100% of all 6 mixed $\mathrm{U}(1)_Q \times \mathrm{U}(1)_B$ 't Hooft anomalies** (for $N_f = 1$, and as $\mathrm{SO}(3)_V$ triplets $(\mathbf{3})_{-4, +2} \oplus (\mathbf{3})_{0, -2}$ for $N_f = 3$, also matching $\mathrm{SO}(3)_V^2 Q$, $\mathrm{SO}(3)_V^2 B$, and Witten $\pi_4$). We will also check whether an unbroken-$\mathrm{SU}(3)^3$ composite solution exists for $N_f = 3$.
  - Furthermore, because $N_f = 3$ is **odd**, the 3 real $\mathbf{6}$ Weyl fermions give a real Pfaffian $(\operatorname{Pf}\not{D})^3$ whose sign is **not** positive-definite, so Vafa–Witten / Weingarten positivity does **not** rigorously force $\mathbf{6}\mathbf{6}$ condensation (unlike QCD in `3+2`, where all quarks are Dirac pairs!). MAC ($\Delta C_2(\mathbf{6}\mathbf{6}\to\mathbf{1}) = 5.0$) is strictly a rule of thumb, not a theorem (as Csáki–Murayama–Telem `2104.10171` proved on $\mathrm{SU}(N)$).
- **Prediction 1B ($\mathcal{B}$ Does NOT — and in Pure Gauge Theory CANNOT — Pair with $\psi_0 = \mathbf{1}_{+4}$, So `4+1` SHINES!):**
  - The pairing $\psi_0 \mathcal{B} = \mathbf{1}_{+4}(\mathbf{6}_{+2}\mathbf{4}_{-3}\mathbf{4}_{-3})$ carries **nonzero global baryon charge $B(\psi_0 \mathcal{B}) = 0 + 2 = +2 \neq 0$** (strictly forbidden by the exact anomaly-free global symmetry $\mathrm{U}(1)_B$!), has $\Delta F = +4$ (whereas integrating out heavy $\mathrm{SU}(5)/(\mathrm{SU}(4)\times\mathrm{U}(1))$ gauge bosons $X \sim \mathbf{4}_{+5}$ generates only $\psi^\dagger \psi^\dagger \psi \psi$ with $\Delta F = 0$), and $\psi_0$ has **zero** $\mathrm{SU}(4)$ coupling and **zero** $\mathrm{SU}(4)$-instanton legs (the 1-instanton 't Hooft vertex of $\mathrm{SU}(4)$ has $3 \times (2 + 1 + 1) = 12$ legs: $\mathbf{6}^6 \mathbf{4}^3 \bar{\mathbf{4}}^3$, touching zero $\psi_0$'s!).
  - **Verdict on Q1:** In the $\mathrm{U}(1)_Q$-unbroken confining phase of `4+1`, **both** $\psi_0$ (`Q = +4, B = 0`) **and** $\mathcal{B}$ (`Q = -4, B = +2`) stay **strictly massless** and charged under the unbroken long-range $\mathrm{U}(1)_Q$ photon (`3` massless Dirac-like charge-$\pm 4$ pairs). Even in `agy-002`'s MAC phase, `agy-002`'s claim that $\mathbf{1}_{+4}$ pairs up via $\langle \mathbf{4}\bar{\mathbf{4}}\rangle$ is algebraically false in pure gauge theory (it stays a massless decoupled fermion!). **Thus Front 2 Termination Condition 1 fires on Q1.**

### Question (2) — No Parting (`5+0`, Confining $\mathrm{SU}(5)$ with $N_f = 3$ Families): *What do the known papers allow for three families?*
- **Prediction 2 (Refutation of `agy-002`'s "all gapped / sterile" claim; honest caveat on unbroken gauge $\mathrm{U}(1)$):**
  - We verify all UV and IR anomaly-matching equations of **Bai & Stolarski (`arXiv:2111.11214`)** and **Csáki–Murayama–Telem (`arXiv:2104.10171`)** independently from scratch:
    1. `MAC-I / SUSY-I` (unbroken global $\mathrm{SO}(3)_V \times \mathrm{U}(1)_B$): leaves **massless composite fermion triplet $(\mathbf{3})_{-5} \sim A F F$ + 13 Goldstone bosons** — NOT "all gapped/sterile"!
    2. `MAC-II` (unbroken $\mathrm{U}(1)_V \times \mathrm{U}(1)_B$): leaves **3 massless composite fermions $(\pm 1, -5) \oplus (0, -5)$ + 15 Goldstone bosons**.
    3. Unbroken $\mathrm{SU}(3)_A \times \mathrm{SU}(3)_F \times \mathrm{U}(1)_B$ (Bai–Stolarski Tables 2 & 3): infinitely many exact anomaly-matching massless composite fermion spectra (we independently verify all 6 anomaly equations on Tables 2 and 3!).
    4. `AMSB` (Bai–Stolarski §3.3.3 & Appendix B–C): exact positive-definite potential at small $m_{3/2} \ll \Lambda$ with zero SSB, plus exact proof that every gauge-invariant pure-fermion $\mathrm{SU}(5)$ composite has **odd** $Q_B$ (proving a mandatory phase transition between small and large $m_{3/2}$!).
  - **Honest verdict on "shining" in `5+0`:** None of these known phases of pure 3-generation $\mathrm{SU}(5)$ preserves an unbroken *gauge* $\mathrm{U}(1)$ photon (the unbroken $\mathrm{U}(1)_B$ is global, and the MAC $\mathbf{10}\times\mathbf{10}\to\bar{\mathbf{5}}$ breaks $\mathrm{SU}(5) \to \mathrm{SU}(4)$ rather than to an Abelianized or `3+2` gauge subgroup). Thus `5+0` is a rich massless-baryon/Goldstone world (not gapped/sterile), though no known phase of `5+0` keeps a long-range gauge photon.

### Question (3) — Plain-Theory Equivalence: *Does the same reason hold in the plain theory, word for word?*
- **Prediction 3 (100% Decisive Termination — Front 2 Condition 2 Fires Immediately!):**
  - Every single algebraic input of `P-987` (`agy-002` Stage 3 and `B2129` `two_checks.py`) — gauge group $\mathrm{SU}(5) \to S(U(p)\times U(q))$, chiral matter $3 \times (\mathbf{10}\oplus\bar{\mathbf{5}})$, one-loop beta functions $b_0$, MAC Casimir drops $\Delta C_2$, and bilinear charge conservation — is **100% flat-space 4D Georgi–Glashow $\mathrm{SU}(5)$ field theory**, using **zero** curved-history, modular-surface, or direction-label inputs.
  - Therefore, the argument holds **word-for-word identically in the plain theory** — whatever line it removes from the argument, it removes identically from the plain theory!

---

## 3. Falsification Criteria

1. If our independent computation finds ANY mismatch in the 6 mixed $\mathrm{U}(1)_Q \times \mathrm{U}(1)_B$ (or $\mathrm{SO}(3)_V$) anomaly equations for $\{\mathcal{B} = \mathbf{6}\mathbf{4}\mathbf{4},\, \mathcal{B}' = \mathbf{6}\bar{\mathbf{4}}\bar{\mathbf{4}}\}$ in `4+1`, or discovers a gauge-invariant perturbative/instanton operator that pairs $\psi_0$ with $\mathcal{B}$ without breaking $\mathrm{U}(1)_B$, Prediction 1 is **refuted**.
2. If our independent check of Bai–Stolarski Tables 2–3, `MAC-I`, `MAC-II`, and the odd-$Q_B$ theorem fails on any anomaly equation, we report the exact discrepancy.
3. If any step of `agy-002`'s `P-987` MAC argument genuinely requires a curved-history or direction-label input absent from the plain 4D $\mathrm{SU}(5)$ theory, Prediction 3 is **refuted**.
