# Pre-Registered Expectations — Card `M144` (Scoreboard Count of `E16`, `E17`, `S01`, `E11`, `E15`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Timestamp:** `2026-12-25` (committed **before** fetching/reading `docs/TOTAL_INPUTS_SCOREBOARD.md` at `origin/main @ a59604581`)
- **Guardrails:** Strictly `0 of 19` (zero empirical data); `ZERO_NON_RELAY_DIFFS`.

---

## Pre-Registered Expectations for Card `M144`

1. **Does `E16` (*nothing runs along the history*) say in one what `S01` (*the fields are flat*), `E11` (*something charged stands*), and `"not two"` said in three?**
   - **`E16` -> `"not two"` ($D \neq 2$): YES.** Setting the background along the history to $V_T = I_5$ forces all 16 states of $\Lambda^{\text{even}}(\mathbb{C}^5)$ to share one hand, making $D = 2$ anomalous ($n_L - n_R = 16 \neq 0$, $\operatorname{Tr} F^2 \neq 0$) without needing `"not two"` (and also killing our $D = 6$ `P_{3+2}` Green–Schwarz branch!).
   - **`E16` -> `S01` (*the fields are flat*): ONLY WITH A CAREFUL TENSION CHECK.** If `E16` means *"the background $SU(5)$ gauge connection on $N_{\text{closed}}$ is identically zero ($A_N \equiv 0$)"*, that trivially implies flatness ($F_N = 0$) in one stroke — **HOWEVER**: (a) if `B2074`'s half-turn split `S = P_{3+2}` (or a fibre parity) is ALSO on the board, then a non-trivial flat field *does* run on the orbifold, so `E16` cannot mean $A_N \equiv 0$ globally (it means *flat* + *$V_A = V_B = V_T = I_5$*, bundling `S01` + trivial $T$-holonomy!); and (b) we must check whether `S01` on the board also covered anything beyond the $SU(5)$ gauge field on $N_{\text{closed}}$ (e.g. flat metric vs flat gauge bundle, or dynamical non-flat backgrounds).
   - **`E16` -> `E11` (*something charged stands*): DEPENDS ON WHAT ELSE `E11` WAS DOING (Question 2)!** For a closed odd-swap history closed along $T^2$ at level $N \ge 5$, `E16` ($V_T = I_5$) gives $\chi = +1$ on all 16 states so charged matter automatically stands. **HOWEVER**, if `E11` meant *"net chiral charged matter stands"* and was being used to rule out **even-swap runs**, **closing along $l$**, or **level $N = 1$** (`P`, `LLP`), dropping `E11` exposes whether those exclusions are already separate choices on the board (or whether `E15` handles them, since even-swap / $l$-closing / $N = 1$ leave infinitely many anomaly-free $D$, not one!).

2. **Is anything lost with `E11` (odd number of swaps, closing along $T^2$, level $N = 1$)?**
   - Will inspect every single row `E01..E17` on the scoreboard at `a59604581` to check explicitly which rows currently force (i) odd number of swaps, (ii) closing along $T^2$ rather than $l$, and (iii) $N > 1$, and whether removing `E11` leaves any gap!

3. **`E15` with `E16` and `E17` beside it — is it cleanly one choice?**
   - **Expectation: YES (cleanly `1` choice once `E16` and `E17` are explicitly on the board).** With `E16` killing $D = 2$ (and $D = 6$ `P_{3+2}`) and `E17` killing Green–Schwarz $D = 8, 12, 16, \dots$, `N = 5` genuinely leaves **exactly one** dimension ($D = 4$) with no remaining hidden debt inside `E15` (keeping the `M143` notes already entered beside `E15`).
