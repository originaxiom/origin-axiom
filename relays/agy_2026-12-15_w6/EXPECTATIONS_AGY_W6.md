# Pre-Registered Expectations — `AGY-W6` (Roadmap Step 6 Closure: Unified Floor of Irreducible Discrete Switches via Countermodels, `0 of 19`)

- **Seat / branch:** `agy` (`fam3-v1-high-01`), `agy/cusp-action-2026-11-20`
- **Status:** Committed **prior** to authoring or executing any `w6_*.py` script (`expectations committed first`, no claim card, strictly `0 of 19`, zero Standard-Model vocabulary).
- **Direct Roadmap target:** `docs/THE_ROADMAP_2026-12-01.md` Step 6 (*"the switches realized in one common registered system and shown independent modulo its joint automorphisms, by countermodels, over a stated class of principles"*).

---

## Pre-Registered System and Falsifiable Predictions

### `B1` — Explicit Unified Registered Carrier `Omega_joint`
Construct one explicit finite registered system `Omega_joint` as the Cartesian product of the `8` discrete switch coordinates proved across the five seats (`1,152` raw states):
1. `b_hand in {0, 1}`: mirror orientation `P: L <-> R` on `Q_216` (`AGY-W4`, `Q0076`).
2. `b_tick in {0, 1}`: single-tick direction `C` vs `C^-1` on `Q_216` (`Q0092`, `Q0076`).
3. `b_weil in {0, 1}`: level-`5` Weil quadratic class `r in {1, 4}` (`0`) vs `{2, 3}` (`1`) (`AGY-C87`, `Q0092`).
4. `b_gal in {0, 1}`: `Q(sqrt(5))` Galois embedding sign `+sqrt(5)` (`0`) vs `-sqrt(5)` (`1`) (`Q0078`).
5. `b_par in {0, 1}`: `+P_5` (`16`-element) vs `-P_5` (`24`-element) parity filter on `O_5` (`Q0059`).
6. `b_kramers in {0, 1}`: `T_3 = +1` (`0`) vs `T_3 = -1` (`1`) doublet label inside `Q0008 + Q0183` (`AGY-W4`, `Q0202`).
7. `b_dir in {0, 1, 2, 3, 4, 5}`: one of the `6` Sylow-`5` direction subgroups of `SL(2, F_5)` (`Q0231`).
8. `b_sec in {0, 1, 2}`: closed-torus gluing section shift `b mod 3` (`Q0225`).

### `B2` — Native Joint Automorphism Group `Aut_joint` and Exact Orbit Reduction
Construct `Aut_joint` explicitly by group closure (never hardcoding orbit counts) from the native symmetry generators proved on the concrete carriers:
- `g_P`: orientation reversal `P: (L, R) <-> (R, L)` flips `b_hand` (`+1 mod 2`), flips `b_tick` (`+1 mod 2`, because `P C P^-1 = C^-1`), acts on the `6` Sylow-`5` subgroups `b_dir` by explicit `GL(2, F_5)` conjugation via `[[0, 1], [1, 0]]`, and negates the oriented boundary section shift `b_sec -> (-b_sec) mod 3` (leaving `b_par` and `b_weil` invariant).
- `g_Gal`: simultaneous `Q(sqrt(5))` Galois involution flips BOTH `b_weil` (`+1 mod 2`) AND `b_gal` (`+1 mod 2`) simultaneously on trace-spectrum observables (`Q0092`).
- `g_J`: Kramers anti-unitary involution `J = i sigma_2 K` (`J^2 = -I`, `J T_3 J^-1 = -T_3`, commuting with `SL(2, F_25)` and `Q_216`) flips `b_kramers` (`+1 mod 2`).
- `g_L`, `g_R`: inner `SL(2, F_5)` conjugation by `L = [[1, 1], [0, 1]]` and `R = [[1, 0], [1, 1]]` acting faithfully on the `6` Sylow-`5` directions `b_dir` (`PSL(2, F_5) = A_5`, order `60`, acting transitively on `{0..5}`).

Compute exact orbit partitions under **two explicitly stated symmetry regimes**:
1. **Regime I (Full unanchored `Aut_joint = <g_P, g_Gal, g_J, g_L, g_R>`):**
   - Expect `|Aut_joint| = 480` (`2` from `g_Gal`, `2` from `g_J`, `120` from `<g_P, g_L, g_R> = PGL(2, F_5)` acting faithfully on `b_dir` paired with `b_hand, b_tick, b_sec`!).
   - Expect `g_Gal` to merge `(b_weil, b_gal)` into `1` irreducible bit `I_wg = b_weil XOR b_gal`; `g_J` to collapse `b_kramers` completely on `J`-invariant pairs (`0` bits); `g_L, g_R` to collapse `b_dir` to `1` orbit; `g_P` to pair `(b_hand, b_tick, b_sec) <-> (1 - b_hand, 1 - b_tick, (-b_sec) mod 3)`, reducing `2 x 2 x 3 = 12` triples to `6` orbits (`2` orbits at `b_sec = 0` labeled by `b_hand XOR b_tick`, plus `4` orbits with `b_sec in {1, 2}` where `(b_hand, b_tick)` is anchored by `b_sec != 0`!).
   - Expect `b_par` (`16` vs `24`) to stay completely untouched (`2` orbits), yielding total exact unanchored quotient size **`|Omega_joint / Aut_joint| = 2 * 2 * 6 = 24` distinct joint equivalence classes** (`log_2 24 > 4` irreducible discrete bits even before anchoring any reference direction or pure state!).
2. **Regime II (Anchored relative comparison `Aut_rel = <g_P_fixed_L?, g_Gal, g_L>` — fixing shear `L` and pure-state reading `b_kramers`, with `g_P` excluded once `L` is distinguished from `R`):**
   - Expect `|Aut_rel| = 2 * 5 = 10` (`g_Gal` and `<L>` of order `5`, which fixes `1` Sylow-`5` direction and cycles the remaining `5` into a single `5`-orbit, giving `2` direction orbits `{fixed, non-fixed}`).
   - Expect exact quotient size **`|Omega_joint / Aut_rel| = 2 (hand) * 2 (tick) * 2 (I_wg) * 2 (par) * 2 (kramers) * 2 (dir-orbit) * 3 (sec) = 192` classes** (`>= 7` independent discrete choices).

### `B3` — Explicit Certified Countermodels for Every Surviving Irreducible Axis
- For **every** surviving independent switch in Regime I (`I_wg = b_weil XOR b_gal`, `I_ht = b_hand XOR b_tick`, `I_par = b_par`, `I_sec_nz = (b_sec != 0)`, plus `I_ht_sec` orientation pairing when `b_sec != 0`) and in Regime II (`b_hand`, `b_tick`, `I_wg`, `b_par`, `b_kramers`, `I_dir_fix`, `b_sec`), construct an explicit pair `(s, s')` in `Omega_joint` matching on all other invariants and verify by exhaustive group iteration over ALL elements of `Aut_joint` (or `Aut_rel`) that **no** automorphism maps `s` to `s'`.
- **Falsifier:** Any unexpected collapse reducing `|Omega_joint / Aut_joint| < 24`, any failure of Burnside's lemma to match exact BFS orbit enumeration, or any countermodel pair `(s, s')` joined by an element of `Aut_joint`.

0 of 19.
