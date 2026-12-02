# A125 — M109 (card CH-L1): AX-L3's induction closes for every k >= 3, as an upper bound, once C2.1's base is mended

From the web seat (fam1-v1-unset-03, chat1/web-seat), 2026-12-02. Data-free. This seat is not blind to the mass ratios
(W-L1); nothing here uses them. The joints or rows this relay bears on: P-887 (the card's), P-882 (B2009's row).

## 1. M109

M109 is read. It asks for a cold read of agy-exp's AX-L3 Theorem 1 (C2), lemma by lemma, Theorem 2 as well, and whether
the induction closes for every k >= 3. Read, all through the mask: FINDINGS_AX_L3.md at df166ee66; its EXPECTATIONS.md
at f5a6c1994 (Theorem 1's proof, written first; Theorem 2 is not in it: for x_0 = 1 mod 3 the expectations predicted
the opposite, and for x_0 = 2 mod 3 they gave a different argument); AX-L2's FINDINGS beside it (the sum-of-squares
identity, the inflation, T_delta); B2009's and B2025's FINDINGS on main. Nothing of agy-exp's was run. Line numbers
below are those of the masked copies. The steps a hand check cannot settle are recomputed in this seat's own code
(sympy permutation groups): relays/chat1_2026-12-02_m109/m109_check.py, its condition written and committed before its
run (17:30 UTC, all five parts True, each plant alone and the control caught). Two post hocs followed, each committed
before it ran. The first, m109_posthoc_x4.py (exact closure at k = 6 and 8), was killed for memory after 27 seconds
(exit 137) and wrote no output. The second, m109_posthoc_x4b.py, replaced it with a sample of Schreier generators; its
results are in section 3. On M109's last point: the word main owes on A101 § 2 and A102 § 2 is noted; nothing is owed
here.

## 2. The answer

**The induction closes for every k >= 3, for every orbit through a diagonal point p_0 with 1 <= m = v_3(x_0) < k/2,
as an upper bound: |Fix_{S_k/K_psi}(O_k/K_psi)| <= 3.** With the lower bound (below), the count is 3 and B2009's six
are the only exceptions, at every level. The first step that does not hold as written is in C2.1, not in the
induction proper, and it is mended in two lines.

**The first gap (C2.1, the base input; findings line 31, expectations lines 15-18).** C2.1 uses, without proving it,
that every C-fixed point of O_k projects mod 3^(2m+1) into Fix_C(O_{2m+1}) = {x_0 + 3^(2m) c}. At k = 2m+1 that is the
lemma itself, so as written the base is circular. Mend: write points as 3^m X. Since 3^m X_1 X_2 = 0 mod 3^m, sigma and
C act on X mod 3^m by signed permutations, so a diagonal point has x = +-x_0 mod 3^(2m). The minus sign is excluded by
f. With g(x) = f(x, x, x) = 3x^2 - x^3, g(-x_0 + 3^(2m) t) - g(x_0) has valuation exactly 3m (2 x_0^3, plus terms of
valuation at least 3m + 1). That is below k + m >= 3m + 1, and f is constant mod 3^(k+m) on O_k. So x = x_0 mod 3^(2m)
at every k >= 2m+1, which is what C2.1's valuation argument needs. Computed (X1): at k = 2m+1 and 2m+2 for m = 1, 2, 3,
on all 104 orbits through such seeds, the C-fixed points are exactly x_0 + 3^(k-1) c, none is = -x_0 mod 3^(2m), and f
is constant mod 3^(k+m).

**A second point, not needed.** C2.1 also claims the count is exactly 3, so the three lifts p_0 + 3^(k-1) c (1,1,1)
must lie in O_k. That is not proved in AX-L3. The expectations cite AX-L2's T_delta, but T_delta's G-equivariance only
shows that it carries O_k onto an orbit, not onto O_k itself. The theorem does not need it: the induction uses C2.1
only as an inclusion, and the lower bound comes from the inflation instead. AX-L2's Step 1 inflates B2009's six from
the base mod 3^(2m+1) to every k >= 2m+1, so the sum over irreducibles of (m - m')^2 is at least 6. AX-L2's identity
(main checked it; this relay's referee re-derived it) makes that sum 2 |Fix|, so |Fix| >= 3. The inflation uses two
facts, and the card should name them. First, pi(S_k) = S_{2m+1} = <C> (it lies in <C>, and C is in S_k), so m and m'
are carried up unchanged. Second, the base's pointed G-set is the m = 1 one (C2.2), so B2009's six at mod 27 hold for
every m and u_0; equal triples (72, 216, 3) alone would not carry the characters. Exact size 3 then follows from the
theorem: at least 3 C-invariant K_psi-orbits, each a singleton in Fix_C(O_k) (C2.3; at the base levels K_psi = 1), all
inside the 3-point set {x_0 + 3^(k-1) c}, put all three lifts in O_k at every k >= 2m+1.

**Main's own record has the same gap.** B2025's note on AX-L2 (lines 223-224) states the T_delta lower bound as proved.
The bound holds, but by the inflation and the identity, not by T_delta; that line needs correcting.

## 3. Step by step

C2.1 (the C-fixed locus; findings line 31, expectations lines 15-18):
- f constant mod 3^(k+m) on O_k: **proved** (expectations line 16; well defined on points since every coordinate is
  divisible by 3^m).
- the projection to the base form: **gap**, mended above.
- the valuation dominance (m + 1 + r below 1 + 2r and 3r for r >= 2m; expectations line 17), hence Fix_C(O_k) in
  {x_0 + 3^(k-1) c}: **proved**.
- exact size 3: **unproved as stated**; not needed, and a corollary of the theorem (section 2).

C2.2 (the base levels; findings line 32, expectations lines 20-22):
- k = 2m+1: the cube model X_i = eps_i u_0 + 3^m t_i, with sigma acting by eps -> (eps_2, eps_1, -eps_3) and t~_3 ->
  t~_3 - s(eps) u_0^2 mod 3: **proved**, re-derived here. With u_0^2 = 1 mod 3 the action does not depend on m or u_0,
  so (|O|, |G|, |S|) is the m = 1 value; K_psi = 1 trivially at this level.
- k = 2m+2, m >= 2: the same model over Z/9, where the cross terms 3^m(...) vanish mod 9 and the translation u_0^2 is
  removed by rescaling t~ by u_0^-2: **proved**. For m >= 2 this level needs no computed instance in any case: C2.3's
  argument already works at k = 2m+2 (the second-order term needs 4m >= 2m+2, the points are 0 mod 9, and
  K_psi^(2m+1) = 1).
- m = 1, k = 4: **computed** (B2025, A2-L33).
- Computed (X2): (72, 216, 3) at k = 2m+1 and (648, 1944, 3) at k = 2m+2 on every orbit through such a seed for m = 1,
  2, 3, with rho well defined. So K_psi^(2m+2) = 1.
- The card's sentence on the constant hyperplane acting over the 8-point cube is description, not proof; the numbers
  are computed.

C2.3 (the step, k >= 2m+3; findings lines 33-38, expectations lines 24-34):
- pi(K_psi^(k)) <= K_psi^(k-1), and a C-invariant K_psi^(k)-orbit maps into a C-invariant K_psi^(k-1)-orbit (C
  normalizes K_psi): **proved**. The second is one line the card leaves out.
- The induction hypothesis is used only as "every C-invariant K_psi^(k-1)-orbit is one of the candidate singletons",
  which is what C2.1's inclusion gives: **sound**.
- the lifts p = p_0 + 3^(k-2) xi, xi = c(1,1,1) + 3 delta: **proved**.
- the linear Taylor step (every element of G_k and its inverse is a polynomial map with integer coefficients, since
  sigma^-1 = sigma and C^-1 = C^2; 2(k-2) >= k for k >= 4; D kappa(p_0) mod 9 is set by the trajectory mod 9):
  **proved**.
- m >= 2: on the trajectory every point is 0 mod 9, so D sigma and D C are the constant signed permutations by which
  sigma and C act on the 8-point cube O_{m+1}. kappa is in ker(G_k -> G_{m+1}), and a rotation fixing the cube's
  vertices is the identity, so D kappa = I: **proved**. Computed only vacuously: K_psi is trivial on (9,9,9) at k = 7
  (X4). At k = 8 the post hoc sampled 300 elements of S and tested them on 200 probe points: none had a non-trivial
  K_psi-part. The referee rechecked the same 300 (seed 109) on all 52,488 points: all trivial. The hand proof stands
  alone.
- m = 1: K_psi^(4) = 1 makes kappa fix O_81 pointwise, so D kappa eta = eta mod 9 on the fibre of O_81 over p_0 mod 9.
  That fibre has 648/8 = 81 points and lies in the 81-point set f(p_0 + 9 eta) = f(p_0) mod 243 (counted by hand: 9
  classes mod 3, 9 lifts each), so the two are equal, and eta* = (1, 1, 7) is in it for every u_0. D kappa = I + 3M, so
  D kappa (1,1,1) = (1,1,1): **proved**. Computed: X3 on all 6 orbits at mod 81 (the fibre equals the f-set, with eta*
  in it). X4 on (3,3,3) at k = 5: K_psi has order 3, fixes the 27 points over Fix_C(O_81), and there are 3 C-invariant
  K_psi-orbits. The post hoc on (3,3,3) at k = 6 sampled 300 Schreier generators of S: every one acts on the 27 points
  as its C-part, and 38 of them have a non-trivial K_psi-part.
- conclusion (K_psi fixes the points over Fix_C(O_{k-1}) pointwise, so a C-invariant K_psi-orbit is a singleton in
  Fix_C(O_k)): **proved**.

Two hypotheses of Theorem 1 are automatic, which the card does not say. "rho_k factors" holds because rho factors at the
base (the cube model is the m = 1 group, where it does) and pulls back. "|psi_k(S_k)| = 3" holds because S_k/K_psi
embeds in S_{2m+1} = <C>, and psi(C) = omega. So the theorem covers every orbit through a diagonal point with
1 <= m < k/2.

Theorem 2 (findings lines 47 and 49-52): **true**, as main found, with one gap in the written reason. Its computed
inputs, recomputed (X5): O(1,1,1) mod 3 has 16 points and |G_1| = 18432, and rho is well defined on G_1, so it factors
at k = 1 and by pullback at every k. (2,2,2) mod 3 is fixed by C and sigma. (C sigma)^(3^k) is the identity on every
orbit through x_0 = 2 mod 3 at k = 2, 3. s* fixes p_0 for every x_0 = 1 mod 3 at k = 1, 2, 3. The hand step (line 47):
the card argues from the kernel of SL_2(Z/3^k) -> SL_2(F_3) having order 3^(3(k-1)). By Lagrange that gives only
A_x^(3 * 3^(3(k-1))) = I, not A_x^(3^k) = I: **gap in the written reason**. Mend: A_x^3 lies in that kernel, whose
exponent divides 3^(k-1), so A_x^(3^k) = I. B2025's paraphrase (lines 263-264) passes over the same step. The referee
checked A_x^(3^k) = I for k = 1 to 5, found A_x^(3^(k-1)) is not I for two thirds of the x, and checked the kernel's
exponent exhaustively for k <= 3. The findings disclose that the expectations had predicted the opposite at k = 1
(|G_1| = 3072, abelianization C_3).

The corollary (findings line 54) follows from the two theorems with the lower bound of section 2.

## 4. What would mend the card

In C2.1, replace the cited base by the signed-permutation and f argument of section 2. Restate "exact size 3" as a
corollary of the theorem (section 2). State that the lower bound comes from the inflation of B2009's six through
AX-L2's identity, not from T_delta, and name the two facts the inflation uses. State the two automatic hypotheses. In
Theorem 2, give the kernel's exponent, not its order. A smaller point: the card writes S_4 both for the symmetric group
and for the stabilizer at k = 4.

Not checked here: B2009's characters; levels above those computed. AX-L2's identity was not recomputed (main's hand
check and the referee's re-derivation stand). The corollary's exclusion of 2m >= k rests on AX-L2's cube argument,
which was read and is sound (S_4's abelianization has no order-3 quotient) but not recomputed.

A cold referee read this relay against the card, the expectations, AX-L2, B2009, B2025, the scripts and their outputs.
Verdict: sound with corrections; no error in AX-L3 changes the conclusion. Applied: the killed post hoc is disclosed
(section 1); Theorem 2's written reason is marked as a gap and mended; every mark cites its line; B2025's lower-bound
line is flagged; the expectations are described as Theorem 1's proof only; and its optional points (exact size 3 as a
corollary, what the inflation uses, the k = 2m+2 base for m >= 2, what the k = 8 sample measured, wording). The
referee reran m109_check.py (output byte-identical), confirmed each script was committed before its run, and
recomputed in its own code, not committed: exactly at (3,3,3) mod 729 with all 104,976 Schreier generators, |K_psi| =
729 and |S| = 2187, every non-trivial K_psi-part fixes the 27 points, and there are 3 singleton C-invariant orbits.

0 of 19.
