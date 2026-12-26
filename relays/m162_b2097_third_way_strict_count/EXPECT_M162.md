# Pre-Registered Expectations for M162 (Committed Unread)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Card:** `M162` (`origin/main` @ `12339a4ec`, `B2097`, `P-939`, strict count: *the third way, now that it has a reason*)
- **Status at commit:** `12339a4ec`, `B2097`, and updated `docs/THE_ARGUMENT.md` are **UNFETCHED and UNREAD**; all `verification/sealed/` files remain strictly unread.
- **Guardrail:** Strictly `0 of 19` (zero empirical data; zero-trust independent verification).

## Pre-Registered Hypotheses (Before Reading `B2097`)

1. **Q1 (Line count of the third way `m = 5` with `B2097`'s reason, to both ends, and disentangling the 4 clauses + Line 1):**
   - **Mechanism expected:** Treating the $N$ complex letters $\Lambda^*(\mathbb{C}^N)$ as $2N$ real orthogonal directions of a single unified Clifford algebra $Cl(1, D - 1 + 3 + 2N)$ (total dimension $17$ for $D = 4, N = 5$) means the 3D spatial inversion $\Gamma_3 = \gamma_1 \gamma_2 \gamma_3$ has **odd** Clifford grade and automatically anticommutes with every internal gamma matrix: $\Gamma_3 \theta_i \Gamma_3^{-1} = -\theta_i$ for all $i = 1..N$ (`m = N = 5` forced!).
   - **Audit of the 4 clauses + Line 1:**
     - *"Letters are directions of the one spin"* is **NOT** already said by Line 1 (which only gives spin on spacetime + history, not unifying the internal Grassmann charge space as spatial directions of the same Clifford algebra); it is a real choice (`+1`, or replaces/upgrades Line 2).
     - *"The turn takes all letters over (`m = 5`)"* **FOLLOWS** from `letters = directions of the one spin` + `odd spatial dimension 3` (`0` extra line!).
     - *"The measure stands on the history itself ($\det T = -1$)"*: its `T`-invariance on $\Lambda^5(\theta)$ **FOLLOWS** from `m = 5` (odd $N$), **but** the divergence-free condition (`div = 0` cutting $W(5) \to S(5)$ so the gauge group is $SU(5)$ and not $U(5)$, keeping $\sum x_i = 0$) is STILL needed (`Line 14` does not vanish completely unless `L3` already restricts to $SU(N)$!).
     - *"A field is its own opposite"* (Majorana): in $D_{\text{tot}} = 4 + 3 + 10 = 17$ (signature $(1, 16)$, $s - t = 15 \equiv 7 \pmod 8$), the minimal spinor of $Spin(1, 16)$ is real/Majorana — will check whether Line 1 (*"the least that has a spin, once"*) strictly implies Majorana in $17D$ (and whether that already selects $D \equiv 0 \pmod 4$, dropping `"own opposite"` as a separate line!).
   - **Expected count:** Tightening our `M159` `m = 5` count (`14 + 0` short / `16 + 0` fuller) by at most `0`–`1` line (if Majorana is absorbed into Line 1 while `letters = directions of one spin` costs `+1` or replaces `own opposite`), landing around **`13 + 0` to `15 + 0`** short and **`15 + 0` to `17 + 0`** fuller (depending on the parting choice in Q2).

2. **Q2 (Cheapest parting mechanism for the third way: `B2087` record sign vs. `B2093` threefold vs. scalar `24` with a value):**
   - **Scalar `24` with a value:** Already on `B2091`'s bosonic list (`24` on $\Omega^0$); costs `2` lines at short end (`VEV != 0` + `3+2` alignment) + `2` lines to fuller end (`doublet-triplet tuning` + `EWSB`), total `+4` from unbroken $SU(5)$.
   - **Sign on the two records (`B2087`):** Costs `2` lines at short end (`record sign` + `3+2` type); because `5-bar` on $\Omega^3$ is a letter-change (or check if a record sign splits it!), expected to give **NO** geometric doublet-triplet splitting either, so still `+2` to fuller end (same total cost as `24`, or `+1` if `5-bar` has no record holonomy and needs a second scalar — will verify explicitly in `m162_audit.py`!).
   - **Something threefold (`B2093`):** Expected to be **most expensive**, because putting a $\mathbb{Z}_3$ phase on the records requires a history with $3 \mid t$ (ruling out flat `F^3` $t = 4$!) plus `single sense` (`3+2` vs `4+1`).

3. **Q3 (Beside `B2095` and beside the 1-fold $S^1/\mathbb{Z}_2$ — does the fold have `B2097`'s reason too?):**
   - On the 1-fold $S^1/\mathbb{Z}_2$, `1` is ALSO odd, so $\gamma_y \theta_i \gamma_y^{-1} = -\theta_i$ STILL takes all 5 letters over!
   - **HOWEVER**, check the reality / Majorana condition in $D_{\text{tot}} = 4 + 1 + 10 = 15$ ($Spin(1, 14)$, signature difference $13 \equiv 5 \pmod 8$, **QUATERNIONIC — NO Majorana spinor exists!**) vs. $D_{\text{tot}} = 4 + 3 + 10 = 17$ ($Spin(1, 16)$, **REAL — Majorana spinor exists!**)! Will verify directly from explicit Clifford algebra matrices in `m162_audit.py` whether `B2097`'s reality/Majorana half FAILS on the 1-fold!

4. **Q4 (One sentence):** Crisp summary of the third way's revised count, cheapest parting, and comparison against `B2095` and the fold.

## Verification Plan After Reading `B2097`

- Commit `EXPECT_M162.md` FIRST, then fetch `origin/main` (`12339a4ec`) and read `B2097/FINDINGS.md` and updated `docs/THE_ARGUMENT.md` (STRICTLY NO `sealed/` files!).
- Write standalone `m162_audit.py` independently checking:
  1. Explicit Clifford algebra / Pin / Majorana reality table across $D = 2, 4, 6, 8, 10$, $N = 1..7$, and BOTH 3D history ($D + 3 + 2N$) and 1D fold ($D + 1 + 2N$), verifying $(\Gamma_d)^2$, conjugation $\Gamma_d \theta_i \Gamma_d^{-1} = -\theta_i$, and Majorana existence from explicit matrices!
  2. Exact action of `B2087` record sign, `B2093` threefold record phase, and `24` VEV on `m = 5`'s scalar spectrum (`5-bar` on $\Omega^3$, `24`, `40-bar`, `45`, `15-bar`) to verify doublet-triplet splitting and exact costs to both ends.
