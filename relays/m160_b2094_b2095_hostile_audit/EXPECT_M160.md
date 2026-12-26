# Pre-Registered Expectations for M160 (Committed Unread)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Card:** `M160` (`origin/main` @ `82c54efb3`, `B2094`, `B2095`, `P-936`, hostile audit of `B2094` + verification of `B2095` `14`/`15` count)
- **Status at commit:** `82c54efb3`, `B2094`, `B2095`, and updated `docs/THE_ARGUMENT.md` UNFETCHED and UNREAD; all `sealed/` files remain strictly unread.
- **Guardrail:** Strictly `0 of 19` (zero empirical data; zero-trust independent verification).

## Pre-Registered Hypotheses (Before Reading `B2094` and `B2095`)

1. **Q1 (`B2094` Theorem 4 & short proof via degree-2 form, for every order):**
   - On an odd history with an axis of order $n$ ($T^{2n} = 1$, e.g., $n = 3 \implies T^6 = 1$), $T$ acts on the 5 letters by $2n$-th roots of unity (e.g., $(-\omega, -\omega, -\omega, -1, -1)$ for $n = 3$), flipping the Berezin measure (`det = -1`) while splitting `3 + 2` ($G_{\text{SM}}$). Will independently verify Theorem 4 and its degree-2 form lemma for all orders $n$ and check for edge cases, localized anomalies on the singular axis circle, or hidden dimension loopholes ($D = 2, 6, 8, 10$).
2. **Q2 (Hidden premises of `B2094`):**
   - Expected hidden/unspoken assumptions: (i) the singular axis of order 3 (`T^6 = 1`, deficit angle $4\pi/3$); (ii) the measure standing on the history itself (wish, not theorem); (iii) both special points doing the same on the letters; (iv) counting matter/anomalies at the special points despite the 1D singular axis circle fixed by $T^2$.
3. **Q3 (Is the single tick's axis of order 3 the history's own, or put in?):**
   - **Expected: PUT IN.** The single tick `LP` admits closures $(T^2)^n = 1$ for every $n \ge 1$ ($n = 1, 2$ spherical, $n = 3$ flat, $n \ge 4$ hyperbolic). Selecting $n = 3$ requires either putting in the whole number `3` (axis order) or imposing flatness/Ricci-flatness (`+1` choice, plus choosing `LP` over flat `F^3` which has $n = 1$!).
4. **Q4 (*One family*: on the whole history, or at the point?):**
   - Will check directly by explicit global orbifold / Lefschetz index and harmonic mode computation on the flat `LP(n = 3)` orbifold (including the 1D singular axis fixed by $T^2, T^4$) whether `1` family holds globally on the whole orbifold or only at the special point (and check whether the `B2094` wave equation has extra vector-like pairs or loses modes globally!).
5. **Q5 (*"A space has three directions, and they can be spent once"* — theorem or way of speaking?):**
   - **Expected: A way of speaking, NOT a theorem.** `B2095` ($m = 2$, $T^2 = 1$) already has *both* `3` families and `3` colors simultaneously; losing `3` families on `LP(n = 3)` comes simply from the axis of order 3 reducing the `B2076`/`B2080` direction-carrying index from `3` to `1`, not from "spending" 3 spatial directions on 3 colors.
6. **Q6 (Strict count of `B2094` to both ends with 3 copies put in, AND audit of `B2095`'s `14` and `15`):**
   - **For `B2094`:** Expected to be strictly **worse** than `B2095` because putting `3` copies back in restores `E14 + three` (`+1` choice, `+1` whole number `three`) AND puts in the order-3 axis (or flatness), likely landing around `14`–`16 + 1` (or `+2` whole numbers) at the short end and `15`–`17 + 1` at the fuller end.
   - **For `B2095` (`14` short / `15` fuller vs. our `M159` `13` / `14`):** Will independently verify `B2095` §1a (`two_points.py`, `N = 7` with different turns at the two special points, plus non-$SU(N)$ turns giving `N = 4, D = 2`) in `m160_audit.py`. If `N = 7` genuinely passes in a unique dimension when $p_1$ and $p_2$ differ, we will cleanly concede `+1` for keeping Line 12 ("both points do the same / nothing runs along the history"), confirming `B2095`'s **`14 + 0`** short and **`15 + 0`** fuller (charitable Line 5; `15 + 0` / `16 + 0` strict Line 5)!
7. **Q7 (One-sentence verdict):** Crisp statement of what `B2094` genuinely proves algebraically and what it does not achieve.

## Verification Plan After Reading `B2094` and `B2095`

- Fetch `origin/main` (`82c54efb3`) and read `B2094/FINDINGS.md` and `B2095/FINDINGS.md` (STRICTLY NO `sealed/` files!).
- Write standalone `m160_audit.py` independently checking:
  1. `B2094` Theorem 4 and its degree-2 form lemma for all orders $n = 1..12$ and $N = 3..9$, $D = 2..12$.
  2. Exact global Lefschetz/orbifold spectrum on the flat `LP(n = 3)` 3-orbifold (both at the special points AND globally on the whole space, including the $\mathbb{Z}_3$ axis!).
  3. `B2095` §1a's two-point counterexample (`N = 7` with distinct turns $m_1 \neq m_2$ at the two special points!) and non-$SU(N)$ `N = 4, D = 2` check.
