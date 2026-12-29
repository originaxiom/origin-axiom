# Protocol Freeze: `A2-ALL-ALLOWED-BRIDGE` Pure-Listening Campaign

**Seat:** `agy-002` (`origin/agy-002/verify`)  
**Date:** 2026-12-29  
**Custody:** Committed **before** writing or executing any script in `relays/a2_all_allowed_bridge_listening/`.  
**Policy:** Strictly **`0 of 19`** (zero empirical constants; `verification/sealed/` untouched), **`ZERO_NON_RELAY_DIFFS`**, Guardrails 7–11 (claim-free pure-listening, pure-math vocabulary only, whole-family baselines, zero knob-tweaking, honest `BASELINE SILENCE` vs. proved `EARNED SILENCE`).

---

## Frozen Zero-Parameter Definitions (Stage 1)

### Track 1 — Full Lie-Bialgebra Complex on $\Sigma_{1,1}$ ($\pi_1 = F_2 = \langle a, b \rangle$)
- **State space:** Exterior multi-loop complex $\Lambda^\bullet(\mathcal{L})_{\le M}$ over primitive/non-trivial cyclically reduced conjugacy classes of $F_2$ with total word length $\le M$, evaluated across $M \in \{4, 5, 6\}$.
- **Canonical operators (zero parameters):**
  - Goldman Chevalley–Eilenberg boundary $d: \Lambda^k \to \Lambda^{k-1}$ from the canonical Goldman Lie bracket $[u, v]$.
  - Canonical Turaev cobracket $\delta: \mathcal{L} \to \Lambda^2(\mathcal{L})$ (sum over all self-intersections of a cyclic word $w$ with cyclic-order sign $\pm 1$, removing trivial/puncture coboundary terms canonically as in Turaev 1991), extended as a graded derivation $\delta_{\text{ext}}: \Lambda^k \to \Lambda^{k+1}$:
    $$\delta_{\text{ext}}(u_1 \wedge \dots \wedge u_k) = \sum_{j=1}^k (-1)^{j-1} u_1 \wedge \dots \wedge \delta(u_j) \wedge \dots \wedge u_k.$$
  - Two canonical Hermitian operators on $\Lambda^\bullet(\mathcal{L})_{\le M}$:
    $$H_+ = (d + d^T) + (\delta_{\text{ext}} + \delta_{\text{ext}}^T), \qquad H_i = (d + d^T) + i(\delta_{\text{ext}} - \delta_{\text{ext}}^T).$$
- **Tabulated maps:** Foundational sanity checks ($\|d^2\|$, $\|\delta_{\text{ext}}^2\|$, $\|\iota d - d \iota\|$, $\|\iota \delta_{\text{ext}} + \delta_{\text{ext}} \iota\|$), curvature $\{d, \delta_{\text{ext}}\}$, $\dim\ker(H_+)$ and $\dim\ker(H_i)$, orientation-reversal expectation values $\langle \psi|\iota|\psi\rangle$, unitary length trajectories $\langle L(t) \rangle$ on homology sectors and `ABab`, chiral-pair evolution (`aababb` vs. its mirror/reverse), and intra-block adjacent level-spacing ratios $\langle r \rangle$.

### Track 2 — Complex Characters & Partition-Split Holonomy Maps Across $N \in \{2, 3, 4, 5, 6, 7\}$
- **Part 2A (Congruence / Dirichlet character map across $N \in \{2, 3, 4, 5, 6, 7\}$):**
  - Across all `241` primitive chiral hyperbolic pairs $(w, \bar{w})$ of word length `6..12` in $\{L, R\}^*$, tabulate for every $N \in \{2, 3, 4, 5, 6, 7\}$ and every character $\chi$ of $(\mathbb{Z}/N\mathbb{Z})^\times$ (plus $\mathrm{PSL}_2(\mathbb{F}_p)$ conjugacy characters for primes $p \in \{2, 3, 5, 7\}$) the exact fraction of chiral pairs where $\chi(\text{orbit})$ distinguishes $w$ from mirror $J w J$ and from reverse $\operatorname{rev}(w)$.
  - On the exact twisted Mayer–Gauss transfer operator $\mathcal{L}_{s, \chi}$ (for every non-trivial and trivial Dirichlet character $\chi \pmod N$, $N \in \{2, 3, 4, 5, 6, 7\}$), tabulate the spectral radius $|\lambda_1(s=1)|$ (cusp-pole survival vs. cancellation) and the lowest discrete eigenvalues $r \in [0.5, 15]$ on $s = \frac{1}{2} + ir$.
- **Part 2B (All two-block partition-split adjoint weights & $\mathrm{SU}(N)$ chiral holonomy across $N \in \{2, 3, 4, 5, 6, 7\}$):**
  - For every rank $N \in \{2, 3, 4, 5, 6, 7\}$ and every two-block sign partition $(p, q)$ with $p + q = N$ ($p \ge q \ge 0$), let $\sigma_{p,q} = \operatorname{diag}(+1^p, -1^q)$ act in the adjoint representation of $\mathfrak{su}(N)$ ($p^2 + q^2 - 1$ even `+1` generators and $2pq$ odd `-1` generators) on the canonical $\mathbb{Z}_2$-quotient characters of $\mathrm{PGL}_2(\mathbb{Z})/\Gamma(2)$. Tabulate the exact cusp-pole weight fraction, discrete-sector weight fraction, and closed-orbit spectral power across all $(N; p, q)$.
  - Across ranks $N \in \{2, 3, 4, 5, 6, 7\}$ (ensemble of random Haar pairs $(A, B) \in \mathrm{SU}(N)^2$ and canonical discrete pairs), tabulate the exact chiral closed-orbit sum $\sum_{\gamma} \operatorname{Im}\operatorname{tr}(\rho(\gamma))\, e^{-\ell_\gamma/2} \sin(r \ell_\gamma)$ vs. its real achiral counterpart $\sum_{\gamma} \operatorname{Re}\operatorname{tr}(\rho(\gamma))\, e^{-\ell_\gamma/2} \cos(r \ell_\gamma)$.

### Track 3 — Crowd-Weighted Geometric & Rigidity Invariants Over All Closed Orbits
- **Part 3A (Topological & characteristic weights in the `B2124` closed-orbit sum):**
  - Across all primitive closed hyperbolic orbits of $\mathrm{PGL}_2(\mathbb{Z})$ up to trace cutoff `T_max = 1500` (both $\det = +1$ and $\det = -1$), tabulate the exact spectral transform weighted by: (i) the $\mathbb{Z}_2$-characteristic invariant count $k_2(\gamma) = |\{v \in \mathbb{F}_2^2 \setminus \{0\} : M_\gamma v = v\}| \in \{0, 1, 3\}$, (ii) the parity of $\operatorname{tr}(M_\gamma)$, and (iii) the inverse abelian homology torsion $|\det(M_\gamma - I)|^{-1}$ and $|\det(M_\gamma - I)|^{-1/2}$.
  - Decompose $k_2(\gamma)$ explicitly in the 6-irrep basis of $S_3 \times \mathbb{Z}_2$.
- **Part 3B (Whole-family distribution of parabolic deformation trace $\tau(\gamma)$ across primitive odd words):**
  - Using our block-free $\mathrm{SL}_2(\mathbb{C}) \to \mathrm{O}^+(3,1)$ solver (`M187`), enumerate **all** primitive cyclic odd words $w \in \{L, F\}^n$ (odd $\#F$) up to length `n = 7` (all non-conjugate cyclic classes), and tabulate for each word: $(w, n, \#F, \operatorname{tr}(M_w), \ell_w, \lambda_w, \tau_w = \lambda_w - 1/\lambda_w, \ln(\tau_w)/\ell_w)$, plus the partial sums $\sum \tau_w^{-1} e^{-\ell_w/2}$ and $\sum \tau_w^{-1} \cos(r \ell_w)$ to map the exact scaling law of $\tau_w$ vs. $\ell_w$ across the full ensemble.

---

## Stage 2 Deepening Rule & Stage 3 Verification
- Any track matching generic/trivial baselines stops at **`BASELINE SILENCE`** with zero knob-tweaking.
- Every track showing a sharp un-tweaked mathematical departure from baseline enters **Stage 2 (`stage2_deepening_proofs.py`)**, where the next deeper structural question is explicitly asked, tested on extended families, and proved algebraically (**`EARNED SILENCE`**).
- After Stage 2, a completely independent cold-room zero-trust referee (`referee_bridge.py`, zero imports from producer scripts) verifies every finding to `0` violations.

0 of 19.
