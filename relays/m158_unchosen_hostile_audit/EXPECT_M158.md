# Pre-Registered Expectations for M158 (Committed Unread)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Card:** `M158` (`origin/main` @ `9aebf9ae4`, `P-935`, hostile audit of `sm2`'s `relays/what_stands_unchosen_2026-12-26/RESULT.md` & `unchosen.py` on `cld/determined-meitner-tnwuj1` @ `c64c3e1df`)
- **Status at commit:** `cld/determined-meitner-tnwuj1` (`c64c3e1df`), `RESULT.md`, `unchosen.py`, and `9aebf9ae4` UNFETCHED and UNREAD; `main`'s seal (`SHA-256 b4bcf4166fc100b0d4ce9e4390f16a34b05901479f60a176fa279ba990e23187`) will remain STRICTLY UNREAD until our audit is committed and pushed.
- **Guardrail:** Strictly `0 of 19` (zero empirical data; zero-trust independent verification).

## Pre-Registered Hypotheses (Before Reading `RESULT.md` / `unchosen.py`)

1. **Mathematical Object Expected:**
   - Pure group cohomology $H^1(\Gamma; M)$ (1-cocycles/"steps" modulo 1-coboundaries/"trivial ones", valued in "labels" $M$) of the closed odd history group $\Gamma = \langle a, b, T \mid T a T^{-1} = W(a),\, T b T^{-1} = W(b),\, T^2 = 1 \rangle$ (with NO 3-manifold metric, NO spinors, NO exterior algebra of 5 letters).
2. **Expected Checks for Questions 1–5:**
   - **Q1 (Universal across every closed odd history, any length and any trace?):** Test exhaustively across odd histories of all traces (including `tr = 1` [`LP`], `tr = 3` [`L^3 P`], `tr = 4` [`F^3`], `tr = 5` [`L^5 P`], even/odd traces, reducible/parabolic runs, and hyperbolic runs up to high length) AND prove algebraically from the presentation of $\Gamma$ (or exhibit an explicit counterexample if e.g. `tr = 1`, `tr` odd, or $T^2 = 1$ vs. $\ell = [a,b]$ causes an exception!).
   - **Q2 (New beside `B2067`, or the same said again?):** Check whether `sm2`'s count is literally the twisted Betti number / $H^1(\Gamma; \chi)$ or $H_1(\Gamma)$ already proved in `B2067` (dressed in pure group-cohomology language without a manifold), or genuinely adds a new representation/invariant (e.g. non-abelian / adjoint / 3-step count).
   - **Q3 (Likeness to `B2085` and `B2080` on three ticks vs. other histories):** On flat `F^3` (three ticks), flat harmonic 1-forms / deformations (`B2080`/`B2085`) coincide with group 1-cocycles (flat connections / $H^1$); on **curved hyperbolic histories**, Mostow/Weil rigidity kills flat tangent deformations while `B2080`/`B2085` keep `3` non-flat harmonic modes (`1` conformal + `2` bendings), so the likeness is expected to **break** (or depend on trace/characters rather than staying universally `3`) on generic curved histories unless `sm2`'s construction is something purely algebraic/topological with dim `3` on `F^3` only (or another number on other histories)!
   - **Q4 (Hidden assumptions in each word: *label, stand, step, up to a trivial one, the turn done twice is nothing*):** Audit every single word strictly as a refusable mathematical choice (e.g., *label* = choice of coefficient module/representation/ring $\mathbb{C}$ vs $\mathbb{Z}$ vs $\mathbb{F}_2$; *step* = 1-cocycle / derivation of $\Gamma$ rather than 0- or 2-cocycle; *stand* = cocycle/invariance condition; *up to a trivial one* = quotienting by coboundaries $B^1$, i.e. cohomology $H^1$; *the turn done twice is nothing* = $T^2 = 1$, no axis!).
   - **Q5 (One-sentence verdict):** State crisply what `sm2`'s theorem genuinely establishes (purely algebraic/cohomological consequence of the group presentation) and what it does NOT establish (no 3D space, no chirality/4D spin, no $SU(5)$ charges, no universal `3` generations if it breaks off `F^3`, no masses/couplings).

## Verification Plan After Reading `RESULT.md` and `unchosen.py`

- Fetch ONLY `cld/determined-meitner-tnwuj1` (`c64c3e1df`) and read `RESULT.md` and `unchosen.py` (plus `B2067/FINDINGS.md` if needed for Q2 — NEVER open any `sealed/` file!).
- Write standalone `m158_audit.py` independently deriving and proving/disproving `sm2`'s claim from first principles across ALL odd-history presentations, traces, lengths, and edge cases (using exact rational/integer linear algebra and `sympy` / `numpy`), and verify every claim in Q1–Q5 to exact precision / `< 1e-12`.
