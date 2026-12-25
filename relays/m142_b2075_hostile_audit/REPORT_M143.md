# M143 Hostile Referee Addendum — `B2075` §4a (`P-920`, `origin/main @ b2e65ea24`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Pre-registration:** [`EXPECT_M143.md`](./EXPECT_M143.md) committed prior to fetching/opening `B2075` §4a at `3d32e7ea6` (`sha256: 67e54dd9b2f2462cc128d48dc956c20bd25ee0e768795f24fd4b8104d1f79023`).
- **Independent verifier:** [`m143_audit.py`](./m143_audit.py) and raw output [`m143_audit_run.txt`](./m143_audit_run.txt) (zero `main`/builder/SM code imported).
- **Guardrails:** Strictly `0 of 19` (zero empirical data); `ZERO_NON_RELAY_DIFFS`.

---

## Verdict on `M143` (`B2075` §4a — "Which History")

### 1. Is *"what stands leaves one number of dimensions"* one choice, or is it the number `1` in other clothes?
- **Both — it is fair to price it as `1` choice (`E15`, correcting a real prior omission on the board!), AND it IS the number `1` (uniqueness `#(D) = 1`, equivalently `"the least non-trivial level"` or `N = 5`) in other clothes:**
  - **What is fair:** `main` is right that restricting to level-5 histories had been silently omitted from the count since `B2065`, and replacing an unbounded integer (`5`) by a structural uniqueness criterion (`#(D) = 1`, *"what stands shall leave no choice in the number of further dimensions"*) is genuinely a binary/structural choice rather than a free positive integer — and §4a is refreshingly blunt (*"It is a choice and no reason; nothing says that a history has to leave nothing open."*).
  - **Four hostile qualifications to keep beside `E15`:**
    1. **Extensionally identical to `"least"` / `N = 5`:** Because `#(D) = (N - 3)/2` is strictly monotone in odd $N \ge 3$ and history levels are `{1, 5, 13, 17, 25, ...}` (`m143_audit.py`), demanding `#(D) = 1` is mathematically identical to picking `"the least non-trivial level"` (`N = 5`; `GENESIS` ranks nothing least) — a post-inspection uniqueness filter, not a dynamical principle.
    2. **Depends directly on our `M142` catches:** Level `5` leaves **only one** number of further dimensions ($D = 4$) **ONLY AFTER** adding (a) `"not two"` / spatial rotations (`+1`, since otherwise $D = 2$ stands at level `5`, as §4a's last parenthetical notes) and (b) `"no Green–Schwarz form field"` (since otherwise $D = 6$ stands at `V_T = P_{3+2}` [`M142`], $D = 8$ with `B2074`'s 12 forces, and $D = 12, 16, \dots$!).
    3. **Fixes the level (`5`), NOT the history:** Five distinct odd histories have level `5` (`t = 1`: `LP`; `t = 4`: `F^3, L^4 P`; `t = 6`: `LLPLPLP, L^6 P`). Once anything distinguishes them (flat geometry in `B2068`, or fibre parities in `B2066`), a choice *among* the five returns.
    4. **Combined count (`M142` + `M143`):** Taking the scoreboard's `16` choices + `1` number (`3`) (which now includes `S01` flat + `E15` level-5) and adding `M142`'s **`"not two"`** (`+1`) gives **`17` choices + `1` whole number** (or **`18` + `1`** if `"no Green–Schwarz form field"` is counted separately from `"nothing else is there"`).

### 2. Verification of §4a's "Second Mark" (4D 1-Loop Asymptotic Freedom)
- **Exact (`m143_audit.py`):** Computed directly from the $2^{N-1}$ weights of $\Lambda^{\text{even}}(\mathbb{C}^N)$ for $N = 3, 5, 7, 9, 11, 13$: $T(\Lambda^{\text{even}}(\mathbb{C}^N)) = 2^{N - 4}$ (`err < 1e-13`), giving $n_g < 11 N / 2^{N - 3}$ (`13.75 -> 13` copies at $N = 5$; `0.1396 -> 0` copies at $N = 13$). As §4a honestly notes, this is a 4D 1-loop IR remark below the KK scale (above it, the 7D coupling grows with energy anyway).
