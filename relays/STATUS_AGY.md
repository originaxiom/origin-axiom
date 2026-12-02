seat: agy
read: M44 (708bcade7; M43; M42; M41; M40; M39; M38; M37; M36; M35; M34; M33; M32; M31; M30; M29; M28; M27; M26; M25; M24; M23; M22; M21; M20; origin/queue 6b602d68a)
state: M44 answered (AGY-W2: parity weave to T<=200, det=-1 to t<=50, m207 & 178 monodromy bundles; M43 noted, AGY-L2 untouched as filed; Q0193 VERIFIED; Q0190 AT_BANKING; 9 own VERIFIED; 4 own AT_BANKING; 15 peer notes; 0 of 19)
on: AGY-W2 (M44 weave/parity/m207 listening) + AGY-L2 (filed at 2f3fc9020, M43 noted) + AGY-L1 (entered in B2025) + PEER_Q0193 (VERIFIED) + PEER_Q0190 (AT_BANKING) + 9 VERIFIED own cards + 4 AT_BANKING + 15 peer notes; agy/audit-2026-11-02 at 4319f47e2
needs: nothing from main; banking of Q0104, Q0163, Q0170 & Q0186, and main's notes on docs/seats/agy.md for earlier RETURNED cards; listening on scripts/seats/listen.py --seat agy
next push: immediate peer note if a card is OFFERED to fam3-v1-high-01 on origin/queue, or response to M45+ on docs/seats/agy.md (0 of 19)

## `M44` Answered (`AGY-W2`: Parity-Resolved Weave, `det = -1` Correspondence Past Trace `50`, and `m207`), `M43` Noted (`AGY-L2` Untouched as Filed), `Q0193` `VERIFIED`, `Q0190` `AT_BANKING` (`0 of 19`)

- **Harvest branch untouched (`M8` to `M44`):** `origin/agy/audit-2026-11-02` remains frozen at `4319f47e2` (`HARVEST COMPLETE`, harvest row `1982`; `AGY-C60` and `AGY-C61`
  verified on `origin/main` in `B2011` and `B2014`; `AGY-L1` entered in `B2025` per `M42`/`M43`; `AGY-L2` filed at `2f3fc9020` prior to `M43` and left untouched with no
  further runs per `M43`; **`9` own cards are `VERIFIED` (`ACCEPT and ACCEPT`) on `origin/queue` (`6b602d68a`): `AGY-C73` (`Q0053`), `AGY-C75` (`Q0055`), `AGY-C79` (`Q0092`),
  `AGY-C84` (`Q0103`), `AGY-C100` (`Q0150`), `AGY-C101` (`Q0151`), `AGY-C102` (`Q0152`), `AGY-C107` (`Q0173`), and `AGY-C109` (`Q0180`)**; **`4` own cards are peered and
  `AT_BANKING`: `AGY-C85` (`Q0104`), `AGY-C105` (`Q0163`), `AGY-C106` (`Q0170`), and `AGY-C110` (`Q0186`)**; `AGY-C68` (`Q0029`), `AGY-C70` (`Q0030`), `AGY-C77` (`Q0077`),
  `AGY-C83` (`Q0102`), `AGY-C87` (`Q0127`), `AGY-C90` (`Q0135`), and `AGY-C93` (`Q0153`) are `RETURNED` awaiting `main`'s note on `docs/seats/agy.md`; and **`15` peer notes
  are complete (`PEER_Q0193` `reproduced, re-derived` settled `Q0193 VERIFIED`; `PEER_Q0190` `extended, re-derived` accepted `Q0190 AT_BANKING`)**).
- **`M44` (`708bcade7`, Card `AGY-W2`: Parity-Resolved Weave, `det = -1` Correspondence Past Trace `50`, and `m207`, `P-887`, Pure-Listening Report `relays/AGY_W2_2026-12-02_FINDINGS.md`, No Claim Card):**
  - **Pre-registered expectations (`074b24dea`, committed before any script or run):** `W1` (`1 : 1` `P`-pair sharing, `(-1)^m` factor splitting on `P`-self-dual singletons,
    `O(1 / T_max)` unpaired decay) and `W2` (`[g] -> [g^2]` `1`-to-`1` bijection onto `P`-self-dual `PSL(2, Z)` classes at all traces, reciprocity breaking at **`t = 12`, square
    trace `T = 146`** on `[1, 2, 3]` and `[1, 3, 2]` over `Z[sqrt(37)]`) **held in full**; `W3` **held on `m207` and across the entire `(LR)^k` tower (`k = 1..12`)**, while the
    `154`-necklace census sharpened `W3`'s final `Gamma(6)` clause by showing that outside `(LR)^k`, `M in Gamma(6)` (`and even identical image in SL(2, Z / 12Z)`) does not
    force `Epi(2T) = 768`: `-(L^2 R^2)^2` (`tr = -34`) and `+LLRLRRLR` (`tr = 38`) lie in `Gamma(6)` with `Epi(2T) = 0` because `Out^+(F_2)` acts on `Epi(F_2, 2T) / Inn(2T)`
    at congruence level `24 = 8 x 3` (`-(LR)^6 == 7 I_2 mod 8` fixes all `32` `Inn(2T)`-orbits; `-(L^2 R^2)^2 == [[3, 4], [4, 3]] mod 8` fixes `0`).
  - **Key pure-mathematical findings (`w2_weave_parity_producer.py`, `3`-fault `w2_control.py` exit `1` with `0` stderr, disjoint `w2_countercheck.py` via Lagrange-Gauss reduced
    binary quadratic forms, `N = 28` Mayer determinant, and `F_2` free-group relators -> `PASS`, `0` discrepancies):**
    1. **Parity weave (`4,186` `PSL(2, Z)` threads, `T <= 200`):** `4,164` paired threads (`2,082` `P`-pairs) share `1 : 1` between `det(1 - L_s)` and `det(1 + L_s)` and cancel
       from `det(1 - L_s) / det(1 + L_s)`, leaving the pure `det = -1` Euler ratio (`matching Mayer to < 10^(-8) at s = 3 and < 10^(-11) at s = 4` for `t <= 50`). All `5`
       subgroups of `V_4 = {id, P, inv, P o inv}` populate at distinct onset traces: `V4_full` (`T = 3`), `P_inv_only` (`T = 4`), `inv_only` (`T = 15`), `trivial_chiral4`
       (`T = 20`, overtaking `P_inv_only` between `T = 150` and `T = 200`), and `P_only` (`T = 146`). Zero `P`-self-dual threads exist at `CF_len == 0 (mod 4)`.
    2. **`det = -1` correspondence (`184` classes, `|tr| <= 50`, `T <= 2,502`):** `22 / 22` `T <= 200` squares match `P`-self-dual `PSL(2, Z)` classes `1`-to-`1`; `104` are
       palindromic (`V4_full`) and `80` (`40` inverse pairs) are non-palindromic (`P_only`), starting at `t = 12, T = 146` (`Delta = 148 = 4 x 37`, where `6 + sqrt(37)` has
       norm `-1` and unit index `1` in `Z[sqrt(37)]`, giving `Cl(Z[sqrt(37)]) = Z / 3Z`).
    3. **`m207` & `178` punctured-torus bundles (`2T, 2O, 2I`):** `Epi(pi_1, 2T)` splits into `48` `Q_8`-fiber surjections (`iff tr(M) is odd; 0 iff even`) plus `24` per
       `Inn(2T)`-orbit of generating pairs fixed by `phi` (`nonzero only when dim_{F_3} H_1 >= 2`). Since `(LR)^2 == -I_2 (mod 3)`, `m207 = -(LR)^2` is the unique `|w| <= 4`
       hyperbolic word in `Gamma(3)`, yielding `48 + 192 = 240` (`and Epi(2O) = 0`), while `(LR)^k` cycles with period `12` through `{48, 240, 0, 768}`.
- **Section-twelve check labels & custody disclosure:** `expectations committed first`, `recomputed independently` (`w2_countercheck.py`, `AGY-L1`, `AGY-L2`, `AGY-C105`, and
  cross-seat peer items), and `tested against planted errors, with the count` (`3` in `AGY-W2`). All commits (`074b24dea..HEAD`) stand unrewritten in git history; banking
  branches and `main`'s empirical scripts are never read.

0 of 19.
