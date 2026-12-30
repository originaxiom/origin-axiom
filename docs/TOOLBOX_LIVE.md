# THE LIVE TOOLBOX (the split's live half — R1-1 discharged 2026-08-13)

**The protocol's rule ("read the toolset before any important probe") points
HERE.** The historical body is frozen at `docs/TOOLBOX.md`. This page stays
small on purpose — the currency gate watches it, and a one-pager can stay
current where a 600-arc enumeration provably could not (four reviews of
escalation are the proof).

## The bench's standing instruments (2026-12-26; the list of 2026-08-13 is in this file's history)

- **The gates** (`python3 scripts/gates/gates.py`): all green before a push. The table `GATES` at the end of the file names them; `gates.py review-due` prints how far the next review is.
- **The landing list** (`python3 scripts/landing_tests.py <ref> --run`): every test that reads what was changed since `<ref>`; run at each
  landing. **The whole suite** (`bash scripts/run_suite.sh`) runs at reviews, before outside sends and on changes of the environment (P-143).
  Read its exit code, never a pipe's.
- **Before a computation:** `python3 scripts/checks/already_banked.py` and `python3 scripts/checks/absence_sweep.py`: is it on the record, or on a seat's branch?
- **The atlas** (`scripts/atlas/query.py card <topic>`): re-orientation, and what stood in the way of whom; made again with `scripts/atlas/atlas.py`.
- **The views** (`python3 scripts/views/generate.py`, then `scripts/views/spine.py`): the generated pages under `docs/views/` and the state in README.
- **When a row leaves the register or changes its state,** five more pages are made again, in this order: B1858's `build_map.py --write`, B1861's
  `build_programme.py --write`, B1883's `build_where_we_stand.py --write` (the gate `closure-generated` asks for these three), and the kept runs of
  B1867's `line_or_loop.py` and B1873's `read_checks.py`, which only their own locks ask for.
- **A seal:** write the text, publish its SHA-256 on main in a landing before the text is opened (the gate `seal-published`), then compute or ask.
  *[2026-12-26: this said to write the hash into `docs/SEAL_LEDGER.md` and to push to two remotes; the last hash was entered there by hand in August.]*
- **A review:** `python3 scripts/review/review_tools.py`, `scripts/review/open_review.py`, and the list in `docs/progress/REVIEW_TEMPLATE.md`.
- **The extraction debt, named**: the full inventory of the frozen body's still-live tools (scripts under `frontier/*/` with reuse value) is owed as
  a digest side-task; this page grows only from that audited extraction, never from memory.

## The extraction seed (B1177/R50-5 — the owed digest side-task, opened with the audited first inventory)

- **`e6_centralizer.py`** (54 consumers corpus-wide) + **`frame.py`** — the E₆ centralizer/frame engines;
  the single most-reused unindexed pair.
- **The B1103 engine** (live SEAM/SP-2 consumers) — the being-gate machinery.
- **The B878 Maass solver** — already cost one full failed rebuild (B1007) for want of indexing.
- **Path repairs owed:** three main-branch scripts point at a nonexistent `frontier/B792_maass_m004_eigenvalues`
  (the Maass material lives elsewhere) — repoint or rehome at next touch.
- Rule: this list grows only from audited extraction (per the frozen body's split), never from memory.

## The final attack's and the framing audit's instruments (2026-10-30 to 2026-11-03, B1825–B1829)

- **Step B's generator** (the ten's targets and σ, the lepton factor as a log shift, χ² on continuous τ through rigorous cell
  enclosures, K over the ten, p₂) — `scripts/stepb/` (`stepb_core.py`, `cells.py`, `kten.py`, `compression.py`); the σ-only file
  `scripts/stepb/sigma/SIGMA_ONLY.json` (B1825).
- **The frame's 4D-Higgs identities** (adj(S) = εSᵀεᵀ; Y(S, M) = −Y(adj S, Mᵀ)ᵀ; the order-5 relation Y_e(S) = −λY_d(adj S)ᵀ) and
  importable helpers `M_of`, `S_of`, `adj` — `frontier/B1827_the_framing_ledger/verification/recheck/identities_and_order5.py`.
- **The running control** (the test's own measured inputs run with the Standard Model's one-loop RGEs, full 3 × 3 Yukawas;
  χ²_ten and K's price against M_Z at any scale; reproduces HZ2021's a and b at 10¹² GeV) —
  `frontier/B1827_the_framing_ledger/verification/recognition/running_control.py`.

**Three traps of the window.**
- **Name a code coefficient by the frame's own relation, not by the group theory it resembles** (S291): on order-5 lines the
  singlet's Clebsch relative to the triplet is κ = −k, so a lepton coefficient k = −3 is κ = +3, not SU(5)'s 45; a "control"
  that does not reproduce exactly is mislabelled.
- **Sweep the record for a law before calling it new** (S294): `topic_sweep.py "Y_e = Y_d"` finds B1728 and B1742, which had the
  order-5 SU(5) relations and c = 3's Georgi–Jarlskog reading.
- **An empty bin may be a degenerate point, not a null result** (S291): at a₀ = ±i√(h·h) the Higgs is null (det S = 0) and every
  lightest state is massless (B1659's J4), so a hierarchy filter drops the whole phase.

## Instruments audited at landing (each run on the bench the day it is listed)

- **B1238 (2026-09-02)** — `frontier/B1238_seat_harvest_40a3_bronze_octic/verification/`:
  `bronze_invariant_trace_field.py` (invariant trace field of a SnapPy census word by TWO routes —
  tr(g²) at 1000 bits and the tetrahedra shape field — cross-checked with `nfisisom`; this is the
  E55 axis instrument, and it is what caught the degree-6 error at four sites);
  `b211_phi_jacobian.py` (a plane curve's Jacobian → `ellfromeqn` → minimal model → Cremona label,
  with the isogeny-class degree matrix so a point-count match is not mistaken for a label match);
  `z1_compare.py` (rerun-vs-banked ladder comparison for a deleted cell, byte-identity included).
- **The `tracked-deps` gate** (`scripts/gates/gates.py`, E57) — a tracked test or script may not
  depend on a path that exists on the bench but not in git; the local suite is blind to this class
  by construction, so the gate runs at push.

- **The decadal review's tools (2026-10-02, B1448)** — `python3 scripts/review/review_tools.py [--anchor <commit>]
  [--json out]` prints the mechanical half of a review: the action loop with the age of each carried item, the
  branch inventory (leaf-matched, the two mirrors only), the seals, the provenance sweep on added lines, new error
  classes, unglossed vocabulary, gates no test names, the open relays by direction, and the seeded sample. **Run it
  first; do not rewrite its checks by hand.** The debt checkers have clock seams (`OA_LEAD_TODAY`,
  `OA_RELAY_TODAY`, `OA_HARVEST_TODAY`): run them on the next week's dates before a long suite.

- **The 3D index of a Dehn filling (2026-10-02, B1450)** — `frontier/B1450_the_filled_index_on_the_grid/verification/filled_index.py`:
  `filled(p, q, X)` applies the Gang–Yonekura formula to m004 on B1428's boundary classes, exact integers in
  q^{1/2}, returning `None` where the sum is not absolutely convergent; reproduces the sixteen published
  figure-eight entries. **The formula is proved only when the filled manifold keeps a cusp; on a closed filling its
  value is a definition, not an invariant.** `one_efficiency.py` checks the strict angle structure that makes a
  census triangulation 1-efficient by a cited theorem.
- **What does the record already hold on a subject (2026-10-02)** — `scripts/checks/topic_sweep.py "<regex>" [--refs] [--full]`
  reads every arc's verdict line and FINDINGS title on main (and, with `--refs`, greps every seat's lane); its last
  line is the VERDICT to cite. Binding before any statement of absence or novelty (WORKING_RULES, 2026-10-02).
  **For B1–B500 use `docs/EARLY_RECORD_INDEX.md` instead** (`scripts/checks/early_record_index.py`): their verdict
  lines predate the later vocabulary and a keyword passes over them.
- **The class index on a fibred presentation (2026-10-02, B1453)** — `frontier/B1453_the_sm_seats_join_arcs_harvested/verification/join_own.py`
  (`ballas(q, mu)`, `fibred(W)`, `cocycles`) and `tower_own.py` / `tower_line.py` (cyclic covers, with a line) put
  a representation of a fibred group into the form B1446's `index_num.py` reads. **The stable letter is not the
  meridian unless it commutes with the fibre's boundary**: on Ballas' family the meridian is (u₁u₀⁻¹)⁻¹m; with m
  itself the module check passes and every index reads 0. `fibred` asserts the commutation. On a cover the
  determinant-one line is needed (ν⁻⁴ on the four-fold cover); with the trivial line the count is 0.
- **Re-running a script under several hash seeds (2026-10-02, B1452)** — `frontier/B1452_the_hash_order_residue_run/verification/pass1_all_scripts.py`
  and its three follow-ups run tracked scripts under `PYTHONHASHSEED` 0–3 in a scratch checkout and compare output
  and written files with timings removed. Run scripts from the repository root as well as from their own directory
  before calling one broken, and keep the files they write (a reset between scripts deletes another's input).

- **The slope instruments (2026-10-01, B1432–B1440)** — read these before any probe of the Standard-Model frame on
  a punctured-torus bundle; **never run a module-by-module index census there again**:
  - `frontier/B1438_the_slope_law/verification/slope_census.py` — `slope_census(eps, word, k)`: the index of every
    sector module, the generation-shaped backgrounds, lifts, signs and deck orbits of a level, from the slope
    s(χ) alone (two primes above 2·10⁹); reproduces B1434's 68 levels in twenty seconds. `slope_law.py::exact_slopes`
    gives s exactly over ℚ(ζ_N); `cot_formula.py` the letter-by-letter closed form.
  - `frontier/B1439_the_census_by_slope/verification/census_by_slope.py` — the same with the vanishing of every
    allowed coupling, and `population(maxlen, tmax)` for any range of signed word states.
  - `frontier/B1444_the_backgrounds_are_ends_of_periodic_curves/verification/curve_engine.py` — the periodic curve of
    the trace map through a background (`Background(eps, word, k, ell)`, `.point(e)` at κ = 2 − e by continuation),
    the meridian as the intertwiner, `sector_torsion`, and `analyse` (order and leading coefficient of every
    sector's torsion at the reducible end, against the slopes); `frame_sectors.py` assembles the frame's
    backgrounds from slopes and tabulates their sectors. mpmath at 60 digits: **set `mpmath.mp.dps = 60` in a
    fixture, the suite resets it between tests.** Continuation in real e stops at a branch point of κ (e = 1/4 on
    s961); go round it in the complex plane.
  - `frontier/B1445_the_mass_term_on_the_product_of_two_curves/verification/mass_term.py` — `Level(name, k)`: the
    bidoublet on the product of two periodic curves (`.torsion(l, eta, A1, e1, e2)`, `.fit` for the quadratic form,
    `.frame_cases()` for every coupling of every background); `torsion_n` is the torsion of a module of any rank.
    `frontier/B1446_…/verification/parabolic.py::point(ell, 'end' | 'cusp+' | 'cusp-')` reaches the boundary-parabolic
    points by continuation in the complex plane; `index_num.py::index` is the class index of a numerically given
    module by singular values (report the gap). **Do not run these during a certifying suite: it doubles its time.**
  - `frontier/B1451_the_complete_points_on_other_levels/verification/complete_points.py` — on any level: `Points(L).cusp(ell)`
    follows a periodic curve to its κ = −2 point (four paths tried, parabolic or elliptic reported), `.sector` the
    torsion of a doublet there, `run(name, k)` the frame's sector table and couplings. **A point accepted on a
    residual can sit 10⁻¹⁵ off a double root:** before reading a rank at such a point, polish it with
    `refine_degenerate.py::polish` (110 digits, the Newton step doubled along the degenerate direction) and assert
    the gap between the smallest singular value kept and the largest dropped. `exact_values.py` identifies a point
    and its torsions at 300 digits by `algdep`, accepting only polynomials short against the precision.
  - `frontier/B1459_the_zeros_are_a_theorem/verification/geometric_sign.py` — on any level: `word_c(Phi)` the word c ∈ F
    with c·Φ(ιw)·c⁻¹ = ι(Φw) (free-group conjugacy by cyclic reduction and rotation; the elliptic involution extended
    to the bundle group), and from it the pullback's meridian ρ(c)T and the sign ε in ι̃*ρ ≅ ρ ⊗ ε. **The trap it was
    written to escape (E82 instance, B1459):** `curve_engine.intertwiner` normalises tr T ≥ 0; comparing two normalised
    intertwiners cannot return ε = −1 wherever tr T ≠ 0, so a sign read that way is a normalisation, not a measurement.
    The geometric sign is −1 on 137 of B1451's 376 factors. Reading B1451's stored points: `mpmathify`, then polish
    with `curve_engine.newton` at the stored κ (30 stored digits are not on the curve to the engine's 1e−30).
  - `frontier/B1447_the_branch_off_one_members_higgs_curve/verification/branch_obstruction.py` — a representation of a
    level given by matrices on x, y, t: `G` (the relators), `dG`, classes supported in a block, and the second-order
    test (is G(εu)/ε² in the image of dG); `branch_follow.py::newton` and `burnside` construct nearby exact
    representations and test irreducibility; `branch_parabolic.py` runs a homotopy to a single eigenvalue of the
    meridian. Works for any rank; **mpmath's `matrix(3, 3, list)` ignores the list — build from nested lists.**
  - `frontier/B1435_the_interaction_census/verification/relcup.py` — the relative triple product a ∪ b ∪ h on an
    explicit relative fundamental chain (`Bundle.fundamental()` asserts ∂C = z as integer chains); modules and
    cocycles over a prime field; `interaction_census.py` drives it; `exact_couplings.py` is the second
    implementation over ℚ(ζ_N).
  - `frontier/B1440_the_rank_bound/verification/modules.py` — `build(L, chars, coeff)`: a triangular module of
    any rank, one superdiagonal at a time (returns None when the Massey-type obstruction is non-zero);
    `two_step`, `ext2`, `dsum`; feed the result to B1427's `myindex.index`. Before searching for an index above
    ⌊rank/2⌋ on a one-cusped bundle, read B1440: it cannot exist.
  - `frontier/B1434_the_architecture_census/verification/architecture_census.py` — `monodromy`, `level`,
    `states(maxlen)`: the mapping-torus presentation of any signed word state and its cyclic levels.
  - `frontier/B1441_the_several_cusped_levels/verification/several_cusps.py` — `census(C)` for any SnapPy
    manifold with any number of cusps: every rank-two non-split module of its characters through B1333's
    `mc_lib.check`; `exact_mc.py` is the exact second implementation. One cusp bounds a rank-two background at one;
    two live cusps allow two (B1441).
- **Two gates added 2026-10-01:** `lead-debt` (`scripts/checks/lead_debt.py`: leads and OPEN arcs age at 21 days on
  a ratchet; a lead number carried by two open leads fails outright) and the doc-currency lock
  (`tests/test_doc_currency_gate.py`: the declared-debt set is pinned; another seat's arc number is not a citation).

## Four traps this bench walked into in one session (2026-09-10/11, B1325–B1329)

Recorded because each cost a wrong answer that a re-run caught, and all four are
the same species: **an instrument that cannot see the notation its target is
written in reports a clean result.**

- **A grep over TeX or PDF text must be normalised first.** Three separate wrong
  answers in one session: a prior-art PDF scan reported *zero* "figure-eight"
  mentions when the file reads `ﬁgure` with a **ligature**; a retraction gate
  missed the retracted `all $83$ members` while matching `all 83 members`; and a flattener that
  stripped `~` deleted the markdown `~~strikethrough~~` that marks a line as a
  *mention*, turning a struck-out claim into a live one. **Normalise ligatures and
  TeX wrappers before matching, and read mention-cues from the ORIGINAL line**
  (`scripts/checks/retraction_sweep.py::_flatten`, B1326).
- **`retraction_sweep` now sweeps `*.tex` as well as `*.md`** (B1326). It globbed
  `*.md` only, so `papers/P3_THE_PAPER/main.tex` — the flagship document — was
  structurally invisible to the gate meant to guard it.
- **`scripts/atlas/render.py` renders; `scripts/atlas/atlas.py` mines.** Running
  only the first refreshes the rendered map while leaving `atlas_data.json` stale,
  and `gate_atlas_fresh` then reports the new arcs as dirs-only. **Run `atlas.py`
  then `render.py`, in that order, whenever an arc is added** (B1328).
- **A single `Sym^m` germ is a biased test of the index** (B1329). It has
  `t_0 = 1`, `t_1 = 2`, so the restriction image is a line in a 2-dimensional
  space and `I != 0` would need the extreme `r_1 = 0` or `2`. The realistic object
  is a **sum** — `27` on an `sl2` germ is `(+) Sym^{n_i}`, `t_0 = #summands`. Test
  sums before concluding anything vanishes.

## Three more (2026-10-01, B1432–B1440)

- **A script that writes next to `__file__` and is `exec`'d from the repository root writes into the root.** A banked
  frame run that way overwrote a tracked `results.json`. Run banked scripts in a scratch checkout
  (`git worktree add --detach <dir> HEAD`), never by `exec` from the working tree.
- **A reader sealed with an instrument must be run twice before the seal.** B1439's reader matched its own output
  with its input pattern and could not be re-run; it was sealed, so it could not be fixed (E52).
- **A census that parametrises backgrounds by a lift enumerates only what lifts.** Two seats and main reported "the
  three-fold cover does not fire" for that reason (B1432, E54). Ask of every enumeration what it cannot reach.

## The weave's instruments (2026-10-07/08, B1600–B1620)

Each run on the bench the day its arc banked; reuse by importing the banked file (never by copying), as the later arcs do.
- **The forced cover of a thread** — `frontier/B1602_the_forced_cover_on_every_thread/verification/forced_every.py`
  (A₄/D₄/V₄ kernels by the fibre's image); **read it from the base** at any precision —
  `frontier/B1605_the_cover_read_from_the_base/verification/schreier_cover.py` (Reidemeister–Schreier presentation,
  polished holonomy; acceptance: the four's relator residual ≪ the rank tolerance and χ = 0, the E85 rule).
- **The weave's space V = T ⊕ T̄ and the Hodge–Riemann form** — `frontier/B1600_the_weave_verified/verification/w10_check.py`
  and `w21_check.py`; import W10's module only through the guarded loader in
  `frontier/B1610_the_hands_on_the_founding_torsor/verification/hands_on_the_torsor.py` (W10 writes its banked JSON on
  import; the guard redirects that one write — the truncation incident of S88).
- **The weave's group as a finite group** (multiplication table, classes, automorphisms by generator images, isotypic
  decomposition) — `Group` and `decompose` in `frontier/B1611_is_cp_violation_forced_on_the_weave/verification/cp_on_the_weave.py`.
- **Residual-symmetry mixing patterns** — `frontier/B1612_the_mixing_patterns_the_weave_fixes/verification/mixing_on_the_weave.py`;
  **mass terms** (Dirac and Majorana Clebsch–Gordan, Takagi) — B1615's and B1616's instruments; **the residual group at a
  fixed modulus and its weighted eigenspaces** — B1617's and B1618's.
- **The subgroup lattice of the weave's group and the parity statistics of the rule's fixed-point word** —
  `frontier/B1620_the_breaking_the_weave_allows/verification/breaking_the_weave_allows.py`.
- **The harvest debt across every lane** — `python3 scripts/checks/harvest_debt.py` (per-seat NEW / BACKLOG / relays);
  `--json` for the lists; rows match an item when the seat cell names the seat and the item cell carries its id.

**Two traps of the window.** A landing step that parses the suite's summary must read each count by its own keyword and
gate on the exit status (E87: "1 failed, 7226 passed" read as 0 failed). A detector of a ℤ/2 must be shown to return both
values on a planted pair before it is sealed (E82, B1610's spectrum {1, ω, ω²} was its own conjugate).

## The foundations quest's instruments (2026-10-20, B1670–B1681)

- **The tick of every Sturmian wording on the triplet**, as the product of the letters' lifts, with its operator mean
  and its line in the parity basis — `frontier/B1676_the_tick_on_the_weave_verified/verification/main_check/tick_on_the_weave_main.py`.
- **The common point of the weave of n records** among finite non-abelian SU(2) characters (Dic_m, 2T, 2O, 2I), with the
  exact equal-trace filter — `frontier/B1677_the_common_point_and_the_record_count/verification/the_common_point.py`
  (sealed).
- **A numerical search for move-fixed characters** over SL(2, ℂ)ⁿ, by least squares on the move-defect —
  `frontier/B1679_the_common_point_for_every_n_verified/verification/main_check/main_search.py`.
- **The common point in higher-rank targets,** with an exact intertwiner test of equivalence —
  `frontier/B1680_the_common_point_in_higher_targets/verification/the_common_point_in_higher_targets.py` (sealed).
- **The lifted register's checks and the record's lift,** by the multiplicative product of the letters' lifts —
  `frontier/B1678_the_lifted_register_verified/verification/main_check/` (s1–s9).
- **A GENESIS amendment script** with a hash-pinned source and `--check` —
  `frontier/B1681_genesis_v1_49_two_records_derived/adoption/amend.py`.

**Two traps of the window.**
- B1617's `M_of` is a pointwise lift, not a group section. Lift a word as the product of its letters' lifts, never by
  lifting the composite automorphism (P-207).
- A ledger row's table cell must not contain an ASCII pipe, escaped or not: the parsers split on every `|`.

## The value frame's instruments (2026-10-21 to 2026-10-23, B1720–B1742)

- **The frame's census** (B1656's four-channel coupling at B1667's canonical end, a Higgs direction, the readings S and
  S̃, both horocycles, every line of B1713) — `frontier/B1726_the_two_ingredients_replicated/verification/census.py`
  (sealed); with the Higgs swapped and a norm-law control, `frontier/B1740_the_non_null_higgs_under_the_standard_models_reading/verification/census.py`
  (sealed; its `compute(..., which=)`).
- **The calibration and the precision cells** (random hierarchies and mixings; χ² with σ² = rel² + 0.10²) —
  `frontier/B1720_the_thread_fixes_the_point/verification/compare.py`, and B1735's `calib_chi2.py`.
- **The coupling's closed form** Y = u hᵀ + h uᵀ − (u·h)1 + u₁[h]_× + h₀(u₁1 + [u]_×) —
  `frontier/B1736_the_family_group_is_the_frames_own/verification/the_family_group.py`.
- **A Higgs per sector** (H_u for the up quarks, H_d for the down quarks and leptons, each read S or S̃) on B1740's
  instrument, unmodified — `compute2` in `frontier/B1742_two_higgs_verified_on_main/verification/repro.py`.

**Two traps of the window.**
- mpmath's `jtheta` takes the principal root of the nome, wrong off −1 < Re τ ≤ 1 (the SM seat's W144): build θ₁ and θ₂
  from an explicit q^{1/4} = e^{iπτ/4} or sum them directly, as `b1656_funcs.th_mp` and B1740's census do (P-354).
- On the lines (2/5, k/10) the lepton spectrum is the down spectrum (k even: for any Higgs; k odd: for a Higgs with no QI
  component), so with c = 3 a fit there is Georgi–Jarlskog's by construction and D = 9: count the six as four numbers
  (B1742, P-355).

## Instruments of the week of 2026-11-09 (added 2026-11-11, at B1890's landing)

**For the mathematics.**
- **The joint weights of commuting elements,** in place of a scan along a line: the nullity at every point, real or complex,
  read off one simultaneous diagonalisation, with a direct rank as its control —
  `frontier/B892_second_measurement/verification/walls_on_the_line.py`, and at each real root of the cubic
  `walls_at_the_three_roots.py` beside it. Its accuracy figures change from run to run on one machine; its counts and
  walls do not (B892's findings, the note of 2026-11-11).
- **A Maass form of a real quadratic field at a prime level, built from its definition,** with a guard that refuses a
  series cut before its terms are negligible —
  `frontier/B1885_the_golden_state_on_the_whole_verified/verification/golden_state_on_main.py`.
- **A complete enumeration on the flat-fibre instrument** (an axis, its members, the least one), for the run of 6 and its
  twists — `frontier/B1887_the_loop_check_verified/verification/loop_check_on_main.py`.
- **A window's two ends, measured on random targets only** — the card and its run in
  `frontier/B1882_the_v1_card_run_on_main/`.

**For the record.**
- **The chain of code under a result,** read statically and followed file by file —
  `frontier/B1888_the_public_form_scrutinised/verification/candidate_chain.py`.
- **The seats' digest,** every harvest row sorted to one seat and classed, from the ledger at one commit —
  `frontier/B1889_the_seats_digested/verification/build_seats.py`; and **a checker of quotes** against the rows they name,
  `quote_check.py` beside it.
- **The listener between main and the seats** — `scripts/seats/listen.py` (`docs/seats/README.md`).
- **Unseen planted cases,** sealed by hash before a seat builds and run on what it sends: an export, a repository with
  no commit, cut clones, every date variable, a stubbed clock —
  `frontier/B1890_the_first_enforcement_series_verified_and_landed/verification/run_unseen.py`.
- **A gate is a function of the commit** (from B1890): `scripts/gates/gates.py` reads what kind of tree it is in
  (`checkout_state`) and refuses a gate that cannot look; the day a debt is aged against is the commit's,
  `scripts/checks/commit_day.py`. Run a checker by hand with `--today` for a look ahead.

**Two traps of the week.**
- A line of live counts is the builder's own: refresh it from the builder's build, never from a stored file whose keys
  are sorted (B1861's findings line; a lock caught it).
- A lock that pins a count is wrong the day the count rightly changes. Hold the rule the count stood for (B1861's and
  B1873's locks, repaired on 2026-11-11).

## Instruments of 2026-11-15 to 17 (added 2026-11-17, at B1956's landing)

- **Frame C in extended precision, point by point** (B1945): `determinant_law.parts(tx, ty, a, b, sec)` returns the
  Higgs readings, the channel matrix and the coupling in both readings —
  `frontier/B1945_the_frames_cusp_exponents/verification/determinant_law.py`. Above height 40 raise the working
  precision (40 + 3.5 y digits).
- **The coupling's law over the 24 points, and the operator it is the symbol of** (B1953): `law(Y0, Y1, gen)` finds the
  two unitaries from the pointwise Gramians and returns the phases; `O(Y)` builds the operator on families ⊗ the Weil
  space; `family_gramians`, `phased_sum` —
  `frontier/B1953_frame_cs_down_coupling_is_the_symbol_of_one_covariant_operator_on_families_times_the_weil_space/verification/weyl_operator.py`.
  Scale each Gramian by its own trace when solving for a unitary: under τ → −1/τ the coupling carries a weight ∣τ∣.
- **The Gramian and the sums under T and S** (B1945 § 6) —
  `frontier/B1945_the_frames_cusp_exponents/verification/gramian_and_sum.py`.
- **Level 5's Weil space** (B1951, B1952, B1953): the centre's dictionary, `weil_centre.py`; the lines as Weyl
  operators and the zero modes, `wa2_on_main.py`; the exact facts (the 24 operators D(v), hypercharge as their sum),
  `exact_facts.py`.
- **A knot group's dihedral representations by brute force on SnapPy's presentation, and the covers' cusps** (B1955):
  `dihedral(p)` —
  `frontier/B1955_the_knots_dihedral_cover_supplies_the_weil_space_and_the_parity_with_no_flux/verification/wa3_on_main.py`.
- **A seat's quotations checked against another seat's source, line by line** (B1954): `quotes()` —
  `frontier/B1954_the_physical_lanes_work_of_2026_11_15_to_17_read_and_checked/verification/codex_checks.py`.
- **The gauge eliminants in exact fractions** (B1956): `eliminant()`, `pati_salam()` —
  `frontier/B1956_agy_exps_ten_campaigns_read_at_their_result_notes_and_checked_where_exact/verification/agy_exp_checks.py`.

**Four traps of these days.**
- **The canonical end's table has an edge** (P-864): `canon_readout.canon` returns the nearest tabulated value below
  height about 0.87, with no flag. At −1/τ carry the end by its law, L(−1/τ) = L(τ) + log∣τ∣, and pass it explicitly.
- **A landing's exit code is read from the file it wrote**, never through a pipe; the wrapper's own code is 0 when the
  landing refused.
- **A single gate can be run directly**: import `gates` from `scripts/gates` and call `gates.gate_seen_first()` and its
  fellows. `gates.py --only` runs everything.
- **A new arc folder made while a landing runs fails that landing** (`atlas-fresh`). Draft under `audit/` until it
  returns.


## Instruments of the listening line, 2026-11-25 and 26 (added 2026-11-26, at B2017's landing)

- **The six-move sum's sectors, exactly** (B2011): `sector_data(N, start)` gives the neutral matrix on C-orbit classes and the
  q = 1 charged entries in Z[ω]; `exact_charpolys(data)` returns both characteristic polynomials over Z by FLINT nmod
  charpolys and the CRT past the 7^d bound; `halved_monic(f)` is f(2x)/2^d —
  `frontier/B2011_listening_26_what_the_other_listeners_heard_checked_on_main/verification/sectors_exact.py`.
  At mod 243 (dimension 1946) it takes about 45 minutes.
- **The orbits over the common point mod p^k** (B1996): `orbits_over_common_point(p, k)` —
  `frontier/B1996_listening_12_the_slow_decay_up_the_tower/verification/tower_decay.py`. Import it by reading the source up
  to its `t0 = time.time()` line, as B2011's `honeycomb.py` does.
- **A closed form tested exactly against a characteristic polynomial** (B2011, B2015): take the value's minimal polynomial as a
  resultant with cos(π/M)'s, factor it, and divide (`honeycomb.py`, `rate_law.py`).
- **The congruence orbit O_{3^k} to mod 6561 by lifting** (B2011, B2014): `level(k, prev)` lifts S_{k−1} by 3^{k−1} m and keeps
  the congruence mod 3^{k+1}; permutations of words as index arrays (`ingredients.py`, `walks.py`).
- **A group's every coset space** (B2016): GAP's `ConjugacyClassesSubgroups` and `ActionHomomorphism(G, RightCosets(G, H),
  OnRight)`, exported from sage to JSON and classified in system Python with FLINT (`cosets_export.py`, `cosets_gap.py`).
- **The census of every orbit of every leaf** (B2017): `all_orbits(N)` by union-find on all N³ residues (`census.py`).
- **Explicit irreducible representations** (B2014): GAP's `IrreducibleRepresentations`, with a C-neutral line's value
  6⟨v, π(σ)v⟩/⟨v, v⟩ (`reps_gap.py`).

**Three traps of these days.**
- **sage's Python has no python-flint.** Do the GAP part in sage and the FLINT part in system Python (B2016).
- **GAP's FactorCosetAction refuses the index-1 class;** use ActionHomomorphism on the right cosets (B2016).
- **Sorting eigenvalues to find "the constant mode" fails where ±2 tie in modulus.** Remove the eigenvalue nearest the
  Perron root instead (B1986's fix, the web seat's V1).

## Instruments since December 2026 (added 2026-12-25, at B2078's landing; read against every arc from B2018)

**For everybody, under `scripts/`:**
- **The waves of the figure-eight** (B2035 to B2052): `scripts/waves/flow.py` (a wave and its flow round the knot), `scripts/waves/bundles.py` (the flat bundles by characters, the
  mirror, the cusp's walls) and `scripts/waves/zero_modes.py` (the zero modes of a whole level). The line is closed (the author's direction, P-893); the tools are not.
- **Plates:** `scripts/figures/plate.py` draws one figure from one committed output by a small spec beside it; `gallery.py` shows them all.
- **The tests a landing can turn red:** `scripts/landing_tests.py`, by what each test was seen to read. **The whole suite can be loaded:** `scripts/checks/suite_collects.py`.
- **What is put in, printed at every landing:** `scripts/checks/inputs_scoreboard.py`, with frame E for the closed histories. A change of the list needs its own line, and a trade is called one.
- **A lock may not reach into an ignored folder:** `scripts/checks/ignored_reach.py`. **A word that nobody has used:** `scripts/checks/absence_sweep.py`.

**For the closed histories (runs of moves with an odd number of swaps), exact and in a few lines each:**
- *The level, the trace, the turn of the cube:* `frontier/B2065_on_a_closed_history_little_is_left_to_choose_no_field_on_the_five_can_stand_but_none_and_then_one_whole_generation_does_every_odd_run_brings_its_own_level_and_three_ticks_is_the_least_with_five_and_room_for_the_split/verification/own_level.py`, `frontier/B2067_the_undisturbed_state_comes_in_as_many_versions_as_a_historys_trace_five_is_the_own_level_of_only_five_histories_and_only_at_trace_six_do_the_state_and_the_five_close_together_where_three_versions_have_a_hand/verification/by_residues.py` (every move modulo 8), `frontier/B2075_matter_made_of_five_things_with_one_hand_is_free_of_anomalies_in_four_further_dimensions_and_in_no_other_number_of_them_so_the_four_comes_with_the_five_and_one_whole_number_is_left/verification/which_level.py`.
- *Which fields can run along the five:* `frontier/B2071_matter_is_the_forms_on_a_closed_history_every_closed_odd_history_has_exactly_one_wave_of_one_hand_whatever_its_turn_and_axis_and_only_no_field_on_the_five_leaves_a_whole_generation/verification/no_field_any_axis.py` (matter once), `frontier/B2074_what_every_move_leaves_as_it_is_is_the_half_turn_read_up_to_it_a_closed_history_is_the_three_sphere_with_a_closed_braid_in_it_and_the_five_split_as_three_and_two_since_what_the_run_does_to_them_cannot_stand_and_its_square_can/verification/every_version.py` (in any number of versions), `frontier/B2075_matter_made_of_five_things_with_one_hand_is_free_of_anomalies_in_four_further_dimensions_and_in_no_other_number_of_them_so_the_four_comes_with_the_five_and_one_whole_number_is_left/verification/with_a_field.py` (any number of further dimensions).
- *Anomalies in any even number of dimensions, and whether one is a product of invariants* (`anomaly`, `orbits`): `frontier/B2078_in_six_further_dimensions_with_one_field_of_forms_the_run_itself_can_carry_the_split_and_no_other_field_what_feels_the_weak_force_has_one_hand_and_what_does_not_the_other_and_only_multiples_of_three_copies_stand/verification/in_six_dimensions.py`.
- *The net number of waves of any field that has a law, with or without an axis:* `frontier/B2076_on_a_closed_history_without_an_axis_a_field_has_one_wave_of_one_hand_for_every_eight_numbers_the_forms_are_the_least_that_has_one_a_spinor_has_none_and_three_are_the_forms_with_a_direction/verification/hand_and_size.py` and `with_an_axis.py`.
- *The closed spaces and the braids, by SnapPy:* `frontier/B2073_on_a_closed_history_there_is_no_dial_left_twenty_three_of_the_twenty_eight_shortest_close_into_spaces_that_cannot_be_bent_five_are_named_and_on_every_one_the_state_the_still_field_and_the_split_cannot_be_moved/verification/closings.py`, `frontier/B2074_what_every_move_leaves_as_it_is_is_the_half_turn_read_up_to_it_a_closed_history_is_the_three_sphere_with_a_closed_braid_in_it_and_the_five_split_as_three_and_two_since_what_the_run_does_to_them_cannot_stand_and_its_square_can/verification/braids.py`; the two flat ones `frontier/B2068_exactly_two_closed_odd_histories_are_flat_the_tick_with_an_axis_of_order_three_and_the_tick_done_three_times_with_none_flat_asks_for_the_golden_ratio_and_it_brings_five/verification/flat_runs.py`; the tick's crystal `frontier/B2064_an_odd_run_closes_up_in_two_ways_and_only_the_one_that_leaves_two_special_points_keeps_its_hand_which_is_an_euler_number_one_the_quarter_always_closes_and_the_tick_closes_into_a_crystal/verification/crystal_group.py`.
- *Every state of the two records with a finite image, to order 96:* the builder's `states.g` and `read.py`, `frontier/B2062_the_hand_at_every_finite_state_a_state_is_silent_exactly_when_a_line_through_it_is_flipped_by_every_turning_run_and_only_the_common_point_stands_alone_with_room_for_a_wave/verification/the_builders/`.

**Four traps of these weeks.**
- **GAP breaks a long line at eighty letters when it does not write to a screen,** with a backslash at the end. Join such lines before reading them (B2062's four orders).
- **A coset count that reaches its limit has not said "no end"** (P-908: at seven the count closes, at 29, after some 200,000 cosets).
- **SnapPy names no link without a hyperbolic structure.** An empty list of names is not a new link; read the braid's word (B2074).
- **A theorem proved in four dimensions is not to be used to find the number four** (B2075, section 1a).
- **Gravity's table for any number of directions** (B2137, `what_ends_it.py`): the largest value, over all ways to change, of the wall that is nearest says whether the turns go on or end. *Its controls are nine directions and ten.* Which walls are there has to be asked of what is there: with a force that can point along some directions only the answer is another (B2138).
- **Put the powers back on their sphere after every turn** (B2137, `how_many_shrink.py`). Without it a count of shrinking directions ran off after forty turns, and only the case of three directions, where it has to be one, showed it.
- **A program that says *whatever stands there* has to list what it lets stand there** (B2135: it had let every term at a point treat all directions alike).
- **A search in steps for a place where something is nought can step over it** (row 2667): ask whether the sign changes between two steps, and say *neither* where that is not enough.
- **A test that reads a kept output has to run the program too** (Review 104): five programs of B2134 to B2136 could have been broken and every test had stayed green.
- **Any smooth spread is flat on a short enough stretch** (B2136, `any_start.py`): before a spread is chosen, ask what every spread gives after a few steps.
- **How many turns fit** (B2136, `any_start.py`): three logarithms of lengths, each turned back where it comes to nought, count the turns between now and the shortest time.
