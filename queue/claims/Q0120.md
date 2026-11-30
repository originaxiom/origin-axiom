# CLAIM CARD — P-630 at V = 0 (M95 § 5), not K7-clean: the periodic points of the metallic trace maps T_1 to T_8 found on the real surface I = 0 have the spectrum y = 0, ±1, and the four cone points y = 0, ±2; B1788's exponents, line by line on its own domain, lie in that spectrum on 96 of B1785's 662 lines (every line of the slopes α = 0, 1/4 and 1/2, and no other), so P-630's lead fails at V = 0 by the rule fixed before the run; the verdict was foreseeable from per-slope tables this seat had printed before the criteria

- card id: new
- seat code: fam1-v1-unset-03
- seat, branch, commit: fam1-v1-unset-03, chat1/web-seat, 024aa92c994f3ef2598ae51a35f379c44c074f82
- kind: negative
- touches: P-630
- effect: conditions — P-630's lead (Q1): at the free chain's end of B181's critical surfaces (V = 0), the periodic
  points of T_1 to T_8 found carry y = 0, ±1 (y = 0, ±2 at the four cone points), and B1788's exponents, read per line
  on its own domain with m2/m3 and m1/m3 together, lie in that spectrum, with one unit per line and the maps of one
  quadratic field together, only on the 96 lines of the slopes α = 0, 1/4 and 1/2; with one unit for all lines they do
  not; inside the surfaces (V > 0) the comparison is not posed
- scope: frame: B471's metallic trace maps T_1 to T_8 on B181's critical surfaces I = V, at V = 0; object: the
  Jacobian spectra at the periodic points of period p ≤ 6 on the real compact part of I = 0, for each p whose two
  solution groups hold at most 3000 points together (so p ≤ 6, 6, 6, 5, 4, 4, 3, 3 for m = 1 to 8, printed on lines not
  marked DECISIVE), against B1788's exponent sets per line of B1785's census; reach: class; hypotheses: the criteria,
  the tests, the verdict rule and B1788's per-line domain (degenerate sectors carrying m2/m3 = 1/2 and no m1/m3;
  excluded sectors none) were written in the script's docstring and committed (126338d4a) before its run. The
  docstring's "why it is K7-clean" and its list of what this seat knew are wrong by omission: this seat's own committed
  outputs print all 41 slopes' twelve tropical exponents (relays/chat1_2026-11-25_p630/p630_trace_out.txt at 75d450f2b;
  relays/chat1_2026-11-29_p630_refile/p630b_out.txt at 95c12610e, f9a8de2ef and 05628fea3, all before 126338d4a). The
  tropical prediction depends on α alone, so on the 600 lines with no degenerate or excluded sector a line's set is its
  slope's, and the 18 lines whose set differs change no verdict. The verdict and the 96 follow from those tables and
  the prior spectrum: the outcome was foreseeable, though not computed, before the criteria, and the test is not
  K7-clean. The seat had computed no periodic point's spectrum but the cone point's and T_1's six-cycle through
  (0, 0, 1), an edge orbit with y = ±1. The prior, written before the run, graded: Y_m = {−2, −1, 0, 1, 2} for every
  m, ±1 at smooth points and ±2 at the cone points: right; y = 0 as the direction normal to the surface: a wrong
  reading (see the definitions); edge points unsure: they carry ±1, as the six-cycle had already shown; the lead fails
  at V = 0: right; it holds on the degenerate lines and on few others: wrong, it holds on 96 lines, all the lines of
  three slopes, of which 6 have a single exponent; data-free
- identifications: none
- definitions: T_m(x, y, z) = (y, U_{m−1}(y) z − U_{m−2}(y) x, U_m(y) z − U_{m−1}(y) x), the trace map of
  (A, B) → (B, A B^m) on half-traces, preserves I = x² + y² + z² − 2xyz − 1. On I = 0 the real points with |x|, |y|,
  |z| ≤ 1 are (cos 2πa, cos 2πb, cos 2π(a + b)), (a, b) on the torus up to ±, where T_m acts as [[0, 1], [1, m]]; its
  periodic points of period dividing p solve M^p v = ±v mod Z². y = ln|μ| / (q ln λ_m) for an eigenvalue μ of the
  Jacobian of T_m^q at a point of minimal period q, λ_m = (m + √(m² + 4))/2. At a smooth point y = 0 belongs to
  grad I, a left eigenvector with eigenvalue 1 (the conserved invariant), not to a rate; at a cone point it is the
  eigenvalue (−1)^q. No test uses y = 0. B1788's exponents on a line (α, b) and sector: by its torsion_deg,
  m2/m3 = 1/2 in both readings and no m1/m3; by its zero_theta, none; otherwise its tropical prediction (e2, e3) in
  readings S and S~ (as Q0109's card defines it). A line's set E lies in T_m's spectrum if E ⊆ u·{positive y} for some
  u > 0; in T_1 to T_8's together if, within one quadratic field (Q(√5): λ_1 = φ and λ_4 = φ³; every other m alone),
  E ⊆ u·{y k_m}, k_m = 1 or 3. The positive y found are 1 and 2 for every m, so "together" adds only k_4 = 3: the
  allowed sets are u·{1, 2, 3, 6} in Q(√5) and u·{1, 2} in every other field. The lead holds at V = 0 only if every
  line's E lies in the spectrum together
- imports: none
- premises on main: B181, B160, B471, B1788 (tropical.py lines 11 to 52, classify.py's torsion_deg, domain.py's
  zero_theta, at 88a1e94745efd703a4768d8e8324651774cfce56, file SHA-256 82a0da54bb122908, dad9bc54cd9f7c0e and
  97757824082084dc, copied verbatim), B1785 (its 662 lines (α, b), embedded and pinned: SHA-256 388810db7649c422 of
  the string "α,b;..." in exponents.json's order, file SHA-256 541552c89269f6bc)
- decisive script: relays/chat1_2026-11-29_p630_refile/p630c_check.py, SHA-256 253de928d452d9be, depends on the
  standard library, mpmath and sympy, run as python3 relays/chat1_2026-11-29_p630_refile/p630c_check.py, output
  SHA-256 17ecf3ff78edc983
- decisive lines: 18 lines marked "DECISIVE:", SHA-256 ec4d53a4b0d75080
- failing control: python3 relays/chat1_2026-11-29_p630_refile/p630c_check.py --control
- second computation: none that shares no code. Within the script, every torus solution is checked to be periodic in
  (x, y, z) to 1e-40 with the same minimal period (S1), and the cone point's spectrum reproduces Q0109's B1 (S2). S3 is
  narrower than its printed name: it checks that the copied tropical m2/m3 equals B1788's closed form on all 1904
  tropical line-sectors; the domain's counts are 66 degenerate line-sectors on 54 lines (48 with one, 6 with all
  three) and 16 excluded line-sectors on 8 lines. A cold referee recomputed the point counts for m = 1 to 8, 8 points'
  spectra and the four line counts with its own code, and they agree. An argument outside the script gives the
  spectrum for every period on the whole real surface: with φ(a, b) = (cos 2πa, cos 2πb, cos 2π(a + b)),
  T_m ∘ φ = φ ∘ M_m and Dφ has rank 2 off the four cone points, so at a point of minimal period q the Jacobian of
  T_m^q acts on the tangent plane as ±M_m^q (|μ| = λ_m^{±q}, y = ±1) and keeps grad I with eigenvalue 1 (y = 0); at a
  cone point it acts on the tangent cone as the symmetric square of ±M_m^q, with eigenvalues λ_m^{±2q} and (−1)^q
  (y = ±2, 0). Off the compact part, z is real only if (x² − 1)(y² − 1) ≥ 0, so the other real points of I = 0 have
  every |coordinate| ≥ 1 and are (±cosh 2πs, ±cosh 2πt, ±cosh 2π(s + t)), where T_m acts as M_m on (s, t) in R²; its
  only periodic point there is the origin, the cone points. The argument is not part of the decisive computation.
  Information: relays/chat1_2026-11-29_p630_refile/p630c_info.py (committed at 1c8b53b5b after the decisive run and
  before its own; post hoc; it decides nothing; SHA-256 7bc4a516323b6196; output at 9dcd82210, SHA-256
  0336e7b534d1d213) prints the breakdowns this card cites. The DECISIVE line with the verdict prints the first 12 of
  the 96 lines on which the lead holds; the 96 are every line of α = 0 (41 lines), α = 1/4 (32) and α = 1/2 (23), and
  no other, as the information script prints; the decisive script is not changed after its run
- already on main?: topic_sweep.py at 99fde7cbe. "deviation spectrum|deviation direction": no arc and P-630's own row.
  "trace map": the closest arc for the spectrum is B107 (negative; it reads the metallic maps' eigenvalues as powers
  of one scale); B106 treats the neutral eigenvalues of Dehn-filling fixed points. "periodic point|periodic orbit":
  B1444 (the reducible ends, where I = 0, of the trace map's periodic curves) and two rows. This seat read the sweeps'
  one-line summaries only; they do not state the Jacobian spectra at the periodic points on I = 0 for m = 1 to 8, or a
  per-line comparison with B1788's exponents
- what would make it fail: a torus solution that is not periodic for T_m, or another minimal period (S1); a missing
  cone point or another cone spectrum (S2); a copied m2/m3 off the closed form (S3). The control makes one input wrong
  for each: the torus map with m + 1 (S1), the cone records removed (S2), the closed form's 1/2 made 1/3 (S3); each
  check then fails and it exits 1. Run together, the S1 plant also makes S2 fail, so the joint run does not show S2's
  own plant at work; a referee ran each plant alone, and each fails its own check. S2's plant removes computed records
  rather than making an input wrong. On m2/m3 alone, 207 lines lie in one direction's spectrum and 358 together; with
  m1/m3, 46 and 96. Read per slope with no domain, the counts are 207, 358, 41 and 96: only the one-direction count
  with m1/m3 changes (46 to 41), and the verdict does not. The count 96 depends on the convention and the cutoff:
  with k_m = 1 for every m, "together" equals one direction (46); with y ∈ {1, 2} times any odd power and no cutoff on
  m, 148 lines pass. The verdict "fails" holds under each of these; with every integer multiple allowed and no cutoff
  the test would be empty, since every finite set of positive rationals lies in u·{1, 2, 3, ...}
