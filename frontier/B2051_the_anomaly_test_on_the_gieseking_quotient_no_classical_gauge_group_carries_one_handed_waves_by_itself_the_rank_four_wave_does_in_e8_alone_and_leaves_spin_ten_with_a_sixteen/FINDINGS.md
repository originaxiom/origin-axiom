# B2051 — The anomaly test on the Gieseking quotient: no classical gauge group carries one-handed waves by itself; the rank-four wave does in E8 alone, and leaves Spin(10) with a 16

**Verdict: PROVED** (a lemma, a theorem on the classical groups, and a finite table for the exceptional ones; all of it
conditional on what the next section puts in; data-free). Main, 2026-12-24. The tables and the theorem of section 2 were
recomputed by agy-002 with its own code (M113; the foot of this page) *[2026-12-24, Review 99: this read "not yet checked by another seat"]*. **0 of 19.**

This is P-892 (b), the step the builder named after its chirality test (harvest row 2142): say which gauge group acts and
why, then ask which waves cancel.

## What is put in

The object gives flat bundles, their lifts to the Gieseking quotient and their zero modes. It gives no gauge field. Put in
here, by hand:
1. the builder's seven-dimensional product space and fermion, with a reflection that squares to +1;
2. a compact simple gauge group G in seven dimensions, the fermion in its adjoint;
3. one wave as the flat background, by its standard embedding (SU(4) for the rank-4 wave 1 x 19, SU(2) for the first
   wave 2 x 0);
4. the sign of the lift, which chooses the hand;
5. *[added 2026-12-24, from the SM seat's NOTE_3 of 2026-12-23, harvest row 2177]* **that the cusp stays open.** On a closed space of this kind the index is 0: closed up without a boundary, the space gives the other hand back at the far end of the cusp. The hands counted here are those of the open space. *[2026-12-24, B2064: an end can also be closed with two special points and keep the hand, if spin and state together go over; whether this wave does was not looked at.]*

"Consistent" means here: the zero modes' own gauge and gauge-gravity anomalies vanish in four dimensions.

## Seen first

- **Swept:** `VERDICT topic-sweep /anomal.{0,80}(gieseking|zero mode|wave|quotient)|(net hand|one-handed|one hand)|(E_?8|Spin\(10\)).{0,80}(zero mode|protected wave|gieseking)/: 3 of 1791 arcs on main match (PROVED 3); 5 register rows match (DONE 1, QUEUED 4)` — none runs this test.
- **E8 and the 16 have been on the record elsewhere.** B1689: E8 frames over the fibre, by another index rule, give at most
  two SO(10) generations. B1096: a full 16 has no anomaly. B2036 and B2044: Spin(10) read on the sixteen theta
  characteristics, where the knot's group does not act inside Spin(10). Here Spin(10) is what commutes with a background.
- **Literature, from memory:** flat or holomorphic SU(3), SU(4), SU(5) bundles in E8 leaving E6, Spin(10), SU(5) are the
  standard pattern of heterotic models, and unitary stacks needing a Green-Schwarz field is standard for branes. What is
  new here is only which of the object's bundles enter, and what their cusps give.

## 1. The net hand between two bundles is a linking number of their cusps

Let E and F be flat unitary bundles the mirror keeps, with lifts X and Y (X X = R(a)). On E, let W be the space where the
longitude l is -1 and U the space where it is +1. The lift keeps both, and an eigenvalue of X there is a sign times
e(alpha/2), with e(alpha) the meridian's eigenvalue and alpha in [0, 1). Then, off walls, with the lift X (x) conj(Y),

  **S(E (x) F*) = K(W_E, U_F) - K(W_F, U_E),  K(W, U) = the sum over w in W, u in U of (sign w)(sign u) sgn(alpha_w - alpha_u).**

*Proof.* The longitude is -1 on E (x) F* exactly on the blocks E_c (x) conj(F_-c), c running over its eigenvalues. Since
T l T^-1 = l^-1, the lift carries the block of c to the block of conj(c). For c not +-1 the two blocks differ, the lift is
off-diagonal on them, its eigenvalues come in pairs y, -y, and they add 0 to S. For c = -1 the block is W_E (x) conj(U_F),
where the lift is (sign w)(sign u) e((alpha_w - alpha_u)/2). Written with an angle in (0, 1), as T-MIRRORS-INDEX asks, this
keeps its sign if alpha_w > alpha_u and turns it if alpha_w < alpha_u. For c = 1 the block is U_E (x) conj(W_F), and the
same count gives the second term with a minus. A wall is a line with the meridian 1 in any block. QED

By T-MIRRORS-INDEX, which does not ask for an irreducible bundle, the net hand of the zero modes in E (x) F* is -S/2. It is
odd under exchange of E and F, and S(E-bar) = -S(E) when E-bar carries the conjugate lift.

**Two protected waves have no net hand between them.** The reason is a second symmetry, found on every protected bundle by
agy-exp (M88, harvest row 2144): R: z -> z + i sqrt3, with R R = l^-1, which commutes with a, and R T = l^-1 T R. Let an
irreducible E be kept by the mirror and by R, and let V be the lift of R, V V = R(l)^-1. Then V X = c R(l)^-1 X V for a number c, and
applying V twice gives c c = 1. On U, V X = c X V; on W, V X = -c X V; and V commutes with R(a). So if c = -1 the signs on U cancel
at every angle of the meridian, and if c = +1 the signs on W do and S = 0. A protected wave has S not 0, hence c = -1, and its U is
balanced. Then K(W, U) = 0 whenever U is the space of a protected wave, and the formula gives 0, on both sides of any wall. QED
All 24 protected waves of levels 2 to 8 are kept by R with c = -1. Each has a net hand, +-1, against the trivial bundle.

**A bundle that is its own conjugate on the figure-eight is not so on the quotient.** On the six self-conjugate protected bundles
the isomorphism from E-bar to E carries conj(X) to -X, so conjugation sends (E, X) to (E, -X), another bundle. All 24 are
therefore complex on the quotient, and can carry a charge that the two hands do not share. Main's notes M88 and M112 said that a
self-conjugate bundle carries no such asymmetry; that holds on the figure-eight and is wrong on the quotient.

## 2. No classical gauge group carries one-handed matter by itself

**Theorem.** Let G be SU(N), U(N), SO(N) or Sp(N), of any rank, with any flat background on the Gieseking quotient, matter in
the adjoint, and no wall. If the zero modes' gauge and gauge-gravity anomalies vanish, the matter left in four dimensions is
not chiral: under the connected group that is left, its charges come in both hands alike.

*Proof.* Let I(V) = -S(V)/2, which adds over sums and is odd under duality, so that it is 0 on a piece that is its own dual, such as
V_i (x) V_i* or W_a (x) W_b below. Split the defining space under the background's
group: complex pieces V_i with multiplicity n_i (each with its dual in SO and Sp) and self-dual pieces W_a with multiplicity
m_a. The group left is a product of U(n_i), and of SO(m_a) or Sp(m_a). Let t_i be the charge of the centre of U(n_i).
- *Unitary.* The matter is (n_i, n_j-bar) with net hand I(V_i (x) V_j*). In the anomaly, a sum of n_i n_j I_ij (t_i - t_j)^3,
  the term t_i^2 t_j comes from the pair i, j alone. So every I_ij = 0. In SU(N) the t_i obey one linear relation; since the
  sum depends on differences only, and every choice of t is a common shift away from that relation, nothing changes.
- *Orthogonal and symplectic.* Pairs i, j now carry t_i - t_j and t_i + t_j, with net hands I- and I+. The terms t_i^2 t_j
  and t_i t_j^2 give I+ - I- = 0 and I+ + I- = 0. What is left with charge t_i: let C be the sum over a of n_i m_a I(V_i (x) W_a),
  and let B be the net number of fields of charge 2, in the symmetric and antisymmetric squares of n_i. The anomalies t_i^3 and
  t_i-gravity give 8 B + C = 0 and 2 B + C = 0, so B = C = 0. With SU(n_i)^2 t_i, B = 0 gives two independent equations for
  the two squares (their determinant is 2 n_i), so both vanish; for n_i = 1 only one square exists, and B = 0 is it. A piece
  W_a with m_a > 1 carries a charge of its own that no other piece shares with t_i, so its net hand vanishes too. The pieces
  with m_a = 1 all give the same charge, n_i, and C = 0 makes their hands cancel. QED

So the unitary "no" is not a matter of which waves are taken. A Green-Schwarz field, which would repair it, is one more input.

## 3. The exceptional groups: one passes, for one of the two waves tried

For 1 x 19 the background is in SU(4), lift included (det R(a) = det X = 1). The net hands are +-1 on the 4, opposite on the
4-bar, and 0 on the 6, the 10 and the 15.

| G | what is left | what comes with the 4 | one-handed | consistent |
|---|---|---|---|---|
| E6 | SU(2) x SU(2) x U(1) | a 4 | yes | no |
| E7 | SU(4) x SU(2) | an 8 | yes | no |
| **E8** | **Spin(10)** | **a 16** | **yes** | **yes** |
| F4 | SU(2) | a 2; by its other embedding, no 4 | no | - |
| A, B, C, D | | | | never both (section 2; run to rank 8) |

A further sign twist on the turn of orientation, tried in every way in the exceptional groups, adds no case. G2 has no SU(4).

For the first wave, 2 x 0, the lift is i times an SU(2) matrix, so an element g must go with it whose square is -1 on all that comes
with the doublet. Over every such g, in every simple group of rank up to 8: **none is both one-handed and consistent.** In E8 the two choices leave
SU(8) with a 28, and E6 x U(1) with a 27 and a singlet; both are anomalous.

**On the figure-eight itself** the same background leaves more: 1 x 19 is its own conjugate there, the 6 keeps one invariant, and the
group is Spin(11), with both hands. The lift turns the sign of that invariant, and Spin(10) is left.

## Checked

| check | result |
|---|---|
| the formula of section 1 against S computed on the tensor product (`verification/cusp_link.py`, ranks up to 20) | 529 ordered pairs: walls alike on all, S alike on all 364 without a wall |
| the same with the rank-60 wave (`verification/rank60_check.py`, dimension up to 3600) | the other 47 pairs of the 24 waves: walls alike on all, S alike on all 18 without a wall |
| the second symmetry (`verification/r_symmetry.py`) | c = -1 on all 24 (the rank-60 one by its factors); the two lifts anticommute on U |
| the conjugate lift turns S (`verification/anomaly_matrix.py`) | on all 9 conjugate pairs; the same by agy-002 with its own level-8 engine (M112, row 2143), with conj(X) to -X on all 6 self-conjugate ones |
| the theorem of section 2, by linear algebra (`verification/classical_check.py`) | 948 choices of multiplicities, no counterexample |
| the tables of section 3 from root systems (`verification/gauge_test.py`) | as above, for every SU(4) and SU(2) made of roots of one length, and every twist |
| 1 x 19 as an SU(4) bundle (`verification/wave_in_su4.py`) | determinants 1 to 1e-7; invariants on 4, 6, 15: none with the lift |

## What it means

The Gieseking quotient passes the anomaly test, and only with an exceptional group put in. Given a simple gauge group, adjoint
matter and the rank-4 wave of level 8 as background, consistency leaves one group, E8, and one kind of charged matter, the 16
of Spin(10). So GENESIS's choice SE2 costs something definite: on the figure-eight the same background gives Spin(11) and both
hands. The first wave cannot be charged this way in any simple group of rank up to 8.

The reality condition of seven dimensions is symplectic (agy-002, M112), so it cannot be put on a real representation such as the
adjoint. An adjoint field therefore fills both (4, 16) and (4-bar, 16-bar), which are the same charged matter, and the 16 comes twice
with the same hand. Counted as the builder counts, one field to one bundle, it comes once.

## Not claimed

- **That the object asks for E8.** It gives no gauge group, no seventh dimension and no adjoint matter. Once those are put in,
  consistency chooses E8 for this wave.
- **That this is a family of the Standard Model.** A 16 has the charges of one family with a right-handed neutrino. No number is
  compared, and nothing here says why this wave, why level 8, or how many.
- **That the seven-dimensional theory is sound.** Fermions on a space that cannot be oriented may have an anomaly of their own in
  seven dimensions; that was not looked at. And the hand comes from the cusp alone (B2050), so fields put at its end could
  change the count: one more input.
- **Other backgrounds** in the exceptional groups: other embeddings of the same waves, several waves at once, and the waves of
  rank 10 and more.

## What it leaves

The hostile reading (M113) and the seven-dimensional question (A150) are in, at the foot of this page *[Review 99]*. Open: the backgrounds
in E8 not covered here; and what, if anything, on the object's side stands for the gauge group.

## Added 2026-12-24: the hostile reading, and the seven-dimensional question

**agy-002 read this arc hostilely and computed it again with its own code (M113, harvest row 2147).** The linking formula, the theorem on the classical groups and the
table of exceptional groups all come out the same. Three qualifications, which this arc takes:
1. **Section 2 speaks of the connected gauge group.** Where three or more self-dual pieces stand once each in SO(N), a discrete gauge element can give the right- and
   the left-handed copies opposite signs. For an odd net count that is a discrete anomaly; for an even one it is allowed and forbids the mass. So "vector-like" in section 2 is meant under
   the connected group.
2. **"No wall" is a premise of section 2** and not only of the index theorem.
3. **Three inputs were not counted** in the list of what is put in: no wall; gauge fields that vanish at the cusp's end; and a complex fermion in the adjoint, since
   seven dimensions have no real one.

**The web seat looked at the seven-dimensional theory itself (A150, harvest row 2152; not recomputed by main).** On general spaces it has two anomalies, one of them of gravity alone. On four
dimensions times a closed three-space both vanish. The space of this arc has a cusp, and that case is open. Every repair it lists is one more input.

**Nothing new is built on this arc** (P-893): a gauge group put in is a choice, and so is one thread.
