# K3, the second computation: what is free in the fields on a closed run

*Relay package K3 of `relays/closed_line_2026-12-25/PLAN.md`, the second of two computations made at the same time
with no shared code and no shared numbers (the folder of the first was not opened). Exact; data-free. 0 of 19, and
nothing here changes it.*

## The claim

On the eleven odd runs of at most 6 adds that have a hand, closed along T T with the least axis, the first cohomology
of the run's group is **zero** with the trivial line, the orientation sign, the state's own algebra S, every kept
parity with T -> +1, and S times a kept parity; it is **not zero** with the three directions V (dimension 1, and 3 on
F F F), with every kept parity with T -> -1 (dimension 1), and with V times a kept parity on F F F (dimension 2).
So as flat gauge fields, to first order: the state (SU(2)) cannot be moved on any of the eleven; the still SU(5)
field cannot; the sign of type 3 + 2 on a kept parity cannot when T goes to 1, and has 12 directions when T goes to
the sign as well, on each of the 8 pairs of a run and a parity it keeps.

## Scope

- **Object:** Gamma(run, n) = < a, b, T | T a T^-1 = psi(a), T b T^-1 = psi(b), T^(2n) = 1 >, with real coefficients.
- **Reach:** a stated list: the 16 cyclic words in L and F with an odd number of F and at most 6 letters; 5 of them
  turn the cube by a half (no hand) and are left out; the other 11 are computed, each with every bundle listed below
  (76 dimensions in all).
- **Assumed:** nothing beyond the definitions. The dimensions are ranks of whole-number matrices.
- **Infinitesimal only.** A dimension is that of a tangent space. One step past it is taken for one case, and marked.
- **One of two computations inside one session.** The comparison with `K3/first/` is not made in this folder. Inside
  this folder: two routes in python, and a second program (GAP). No other seat has read it.

## Definitions (enough to check from this page)

- F2 = <a, b>. L: a -> a, b -> b a. P: a <-> b. F = L P. For a run, written in L and P: x, y = a, b; for each letter
  c in order: x, y = subst_c(x), subst_c(y); psi(a) = x, psi(b) = y. The tick: psi(a) = b, psi(b) = a b.
- The common point: a -> i, b -> j (unit quaternions). u_L = (1 - i)/sqrt2, u_P = (i + j)/sqrt2. The lift of a run is
  U = (lift of the last letter) ... (lift of the first letter); this order gives U rho(x) U^-1 = rho(psi(x)) for
  x = a, b on all 16 runs, the other order on 6 of them only (computed, not assumed; where both hold they give the
  same U up to sign, since the two conditions fix U up to sign). C is v -> U v U^-1 on the imaginary
  quaternions, a signed permutation matrix. |tr U|^2 = 4, 2, 1, 0: the cube is turned by nothing, a quarter, a third,
  a half; n = 1, 2, 3 for the first three.
- The bundles (matrices of a, b, T):
  W0 = (1, 1, 1); We = (1, 1, -1);
  chi(p,q)+ = ((-1)^p, (-1)^q, 1) and chi(p,q)- = ((-1)^p, (-1)^q, -1) for each non-zero (p, q) the run keeps
  (the sign a -> (-1)^p, b -> (-1)^q unchanged by psi);
  V = (diag(1,-1,-1), diag(-1,1,-1), -C); S = (the same, the same, +C), which is the second exterior power of V;
  V x chi(p,q) and S x chi(p,q) with T -> 1 on the sign.
  A third turn keeps no parity (4 bundles), a quarter turn keeps one (8 bundles), no turn keeps three (16 bundles).
  Each is a representation of Gamma(run, n): each of the three relators, T^(2n) = 1 among them, was multiplied out in
  each bundle on each run. **None had to be dropped.**
- The label (p, q) of a kept parity depends on which rotation of the cyclic word is written. The words used here are
  the first rotation in the order L < F. For another rotation the labels are in `closed_runs_out.txt`
  (for example L F keeps (1,1) and F L keeps (1,0)).

## The method (no Fox calculus)

Every bundle factors through one finite group G, the image of g -> (S(g), e(g)), e the orientation sign; its order
is 8, 8, 24 for no turn, a quarter, a third. Let theta be the character of G on the first rational homology of the
kernel. For a subgroup H of G with preimage Gamma_H: b1(Gamma_H) = < theta, 1_H^G > (Shapiro's lemma), and
dim H^1(Gamma; W) = < theta, chi_W > (transfer; real coefficients, finite index).

- **Route 1.** chi_W is a rational combination of the permutation characters of the cyclic subgroups of G (Artin's
  induction theorem), so dim H^1(Gamma; W) = sum c_H b1(Gamma_H). b1(Gamma_H) is the corank of the
  Reidemeister-Schreier relation matrix: each relator is traced from each coset through the coset table, and its
  passages over the edges outside a spanning tree are counted. For a sign this is the usual statement: the free rank
  of the kernel of index 2, less that of the group.
- **Route 2.** theta itself: the trace of each element of G, as a deck transformation, on the cycles of the covering
  graph of the kernel, less its trace on the span of the relators' cycles; then the inner product with chi_W.
- **A second program.** GAP (`second_program.g`) builds runs, psi, lift, groups and image by itself and takes the
  abelian invariants of the preimage of every subgroup class with its own routines; `second_program.py` compares.
- The two routes share the coset table and the tracing of a word. They share no linear algebra. Route 1 and the GAP
  program share the route and no code.

## Seen first

- **Swept** (2026-12-25, `scripts/checks/topic_sweep.py ... --refs --full`). The topic's own sweep:
  `VERDICT topic-sweep /(first|twisted|group) cohomology.{0,120}(closed run|closing|orbifold|crystal)|H\^?1\(.{0,40}(ad|adjoint|V\b|sign|parit).{0,120}(clos|orbifold|crystal)|infinitesimal(ly)? (rigid|deformation).{0,80}(clos|run|orbifold)|(flat|still) (field|bundle|connection).{0,80}(closed run|closing).{0,80}(free|rigid|deform|moved)/ (full text): 1 of 1805 arcs on main match (PROVED 1); 0 register rows match (none); 6 other lanes match`
  (the six lanes' names are left out of this page: one of them holds a word this folder may not hold).
  The one arc is B1260, on another point: on a closed oriented three-manifold h1(V) = h1(V*).
  Two wider sweeps: `/closed run|closed along|T\^\(2n\)|axis of order|twisted cohomology|H\^1\(Gamma|flat (SU|gauge|connection|bundle)/`:
  89 of 1805 arcs, 14 register rows; `/cohomolog|H\^1|Fox|deformation|infinitesimal|rigid/`: 319 of 1805 arcs,
  35 register rows. Read by their one-line verdicts only: none takes the first cohomology of a closed run's group.
  P-909 (what can stand on a closed run) is package K4's.
- **What the record has and this meets.** B2064, section 5 and `verification/flat_motions_out.txt`: on the OPEN
  group the motions of flat space with turning part V, the origin apart, have dimension 3, 1, 1, 1 for no turn, a
  quarter, a third, a half (42 runs of up to 8 adds). That number is dim H^1(Gamma(run); V). B2064
  `crystal_group_out.txt`: the tick's kernel of index 24 has 49 Schreier generators and is the group of whole
  shifts. `larger_runs_out.txt`: the two-sided cover of the closing of F F F has homology Z/4 + Z/4.
- **Literature, from memory, not read here:** Weil (1964): the tangent space to the representations of a group at
  rho, conjugation apart, is H^1 with the adjoint of rho as coefficients. Shapiro's lemma; the transfer for a
  subgroup of finite index; Artin's induction theorem; the Reidemeister-Schreier method; the exact sequence of Wang
  for a bundle over the circle. For a crystal group with shifts Lambda and point group P:
  H^1(Gamma; W) = Hom_P(Lambda x R, W).

## The result

dim H^1(Gamma(run, n); W). "per parity": the same value for each parity the run keeps.

| run | the cube turned by | n | Gamma^ab | kept parities | W0 | We | chi+ per parity | chi- per parity | V | S | V x chi per parity | S x chi per parity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F | a third | 3 | Z/6 | none | 0 | 0 | | | **1** | 0 | | |
| L F | a quarter | 2 | Z/2 + Z/4 | (1,1) | 0 | 0 | 0 | **1** | **1** | 0 | 0 | 0 |
| L L F | a third | 3 | Z/3 + Z/6 | none | 0 | 0 | | | **1** | 0 | | |
| F F F | nothing | 1 | Z/2 + Z/2 + Z/2 | (0,1) (1,0) (1,1) | 0 | 0 | 0 | **1** | **3** | 0 | **2** | 0 |
| L F F F | a quarter | 2 | Z/2 + Z/12 | (0,1) | 0 | 0 | 0 | **1** | **1** | 0 | 0 | 0 |
| L L L L F | a third | 3 | Z/30 | none | 0 | 0 | | | **1** | 0 | | |
| L F L F F | a third | 3 | Z/3 + Z/18 | none | 0 | 0 | | | **1** | 0 | | |
| F F F F F | a third | 3 | Z/66 | none | 0 | 0 | | | **1** | 0 | | |
| L L L L L F | a quarter | 2 | Z/2 + Z/12 | (1,1) | 0 | 0 | 0 | **1** | **1** | 0 | 0 | 0 |
| L L L F F F | a quarter | 2 | Z/2 + Z/20 | (0,1) | 0 | 0 | 0 | **1** | **1** | 0 | 0 | 0 |
| L F L F L F | a quarter | 2 | Z/2 + Z/28 | (1,1) | 0 | 0 | 0 | **1** | **1** | 0 | 0 | 0 |

Left out, a half turn, no hand: L L L F, L L F F F, L L F L F F, L L F F L F, L F F F F F.
The table with one column for each bundle: `h1_table.tsv`. dim H^0: `h0_table.tsv`; it is 1 for W0 and for S x chi
on each kept parity, and 0 for every other bundle on every run.

How it was computed, in numbers: the two routes give the same 76 dimensions; b1 of the preimage of each of the 116
subgroup classes equals < theta, 1_H^G >; the GAP program gives the same 76 dimensions and the same abelianisation
for each of the 116 preimages (free rank and every prime power).

**Every run and bundle where the dimension is not zero:**

- V: 1 on each of the ten runs that turn the cube, 3 on F F F. This is the number of directions the run's turn keeps.
- chi-: 1 on L F (1,1), L F F F (0,1), L L L L L F (1,1), L L L F F F (0,1), L F L F L F (1,1), and on F F F for each of
  (0,1), (1,0), (1,1). Eight in all.
- V x chi: 2 on F F F for each of its three parities.
- The first homology of the kernel of Gamma -> G has free rank 3 on the third turns and on F F F, and 1 on the
  quarter turns: as a representation of G it is V, V, and the one line chi-.

### What the numbers mean for a flat gauge field (standard deformation theory, to first order)

The tangent space to the flat connections at rho, gauge apart, is H^1(Gamma; ad rho).

- **(i) The state as a flat SU(2) bundle:** ad rho = S. dim H^1(Gamma; S) = **0 on 11 of 11.** (On Gamma(run, n) the
  doublet itself goes round T^(2n) as -1, B2064 theorem 1; its adjoint S is a representation, and that is what is
  deformed.) The same number says that V cannot be moved as a flat O(3) field: its adjoint is its second exterior
  power, S.
- **(ii) The still SU(5) field:** 24 dim H^1(W0) = **0 on 11 of 11.**
- **(iii) The sign diag(1,1,1,-1,-1) on a kept parity chi, T -> 1:** 12 dim H^1(W0) + 12 dim H^1(chi+) = **0 on 8 of
  8** pairs of a run and a parity.
- **(iii) The same with T -> the sign as well:** 12 dim H^1(W0) + 12 dim H^1(chi-) = **12 on 8 of 8** pairs: L F,
  L F F F, L L L L L F, L L L F F F, L F L F L F once each, F F F three times.
- The sign on T alone (We): 12 dim H^1(W0) + 12 dim H^1(We) = 0 on 11 of 11.

**Decision.** Every one of (i), (ii), (iii) is zero on the five third turns F, L L F, L L L L F, L F L F F, F F F F F,
where (iii) is empty because no parity is kept. On the five quarter turns and on F F F, (i), (ii) and (iii) with
T -> 1 are zero and (iii) with T -> the sign is 12.

**What V's dimension is.** V is not the adjoint of a field in (i) to (iii). H^1(Gamma; V) is the tangent space to
the maps of the group into the motions of flat space with turning part V, the origin apart: the size of the run's
shadow in flat space (B2064, section 5). On the tick and on F F F, where the closed space itself is flat, it is the
one free length of the crystal's cell and the three free lengths. As a gauge statement, not in the plan's list: the
flat O(4) field V + W0 has adjoint S + V, so it has dim H^1(V) directions.

### One step past the infinitesimal (not asked; marked)

For each of the 8 pairs `dihedral_family.py` multiplies out the three relators in the group D of pairs (m, s), m whole,
s = +-1, (m1, s1)(m2, s2) = (m1 + s1 m2, s1 s2), and finds a -> (x, (-1)^p), b -> (y, (-1)^q), T -> (0, -1) with
(x, y) = (1,-1), (1,-1), (0,1), (1,0), (2,-3), (1,-1), (2,-5), (1,-1) (in the order of `dihedral_family_out.txt`), and
no solution in the box that is not a multiple. Composed with (m, s) -> (rotation by m f)(reflection if s = -1) this is,
for every angle f, a flat O(2) field equal to W0 + chi- at f = 0, with a trace 2 cos(m f) that changes. So each single
one of the 12 directions is the tangent of an actual family. Whether the 12 together form a smooth piece of dimension
12 is not decided.

### A reason, found after the numbers (by hand; not part of the claim)

Let N be the kernel of F2 -> (Z/2)^2; its cover of the fibre is a torus with four points taken out. Its first real
homology is that of the closed torus (a, b act trivially, T by the matrix of psi, which has trace not 0 and
determinant -1 and so no root of unity as an eigenvalue) plus P, the classes of the four lifts of l with sum 0.
P has a basis e_chi, one for each of the three signs chi != 1; a, b act by chi, and T e_chi = - e_chi', chi' o psi =
chi (minus because psi(l) = l^-1). By the exact sequence of the bundle and the transfer for F2 / N, for every bundle W
here:

    dim H^1(Gamma(run); W) = dim W^Gamma + dim Hom_Gamma(P, W)          (open),
    dim H^1(Gamma(run, n); W) = dim Hom_Gamma(P, W)                      (closed, run with a hand).

Closing removes the first term because a class that is constant on T does not vanish on T^(2n); for these bundles
on a run with a hand it removes nothing else (either every vector kept by T lies in W^Gamma, or Hom(P, W) = 0).
For V the second term is the number of directions C keeps; for S it is the multiplicity of -1 in C, which is 0 on a
run with a hand and 2 on a half turn; for chi+ it is 0 and for chi- it is 1.
`formula_check.py` evaluates dim Hom_Gamma(P, W) as a corank and compares it with route 1 (and route 2 up to 8 adds) on
every odd run of at most 10 adds, open and closed: 200 groups, 1528 dimensions, all equal; dim Hom(P, S) = 0 on all 76
runs with a hand. If the statement by hand is right, the table's pattern holds for every odd run with a hand. It has
not been read by anyone else.

## The control on the open run

`open_control.py`: the same method without T^(2n) = 1, on F, L F, F F F. Against what the open space must give (the
exact sequence of the bundle; statements (a) to (f) in the script's head): the trivial line 1 = the free rank of
Gamma^ab (Z, Z + Z/2, Z + Z/2 + Z/2); We 0; chi+ and chi- together 1 on each kept parity; V and S together 1, 1, 3;
V = 1, 1, 3, the record's dimension of flat motions; closed <= open for every bundle. All hold. On all eleven runs
closing changes W0 from 1 to 0 and S x chi from 1 to 0, and nothing else.

## The expectation of PLAN.md, and how it came out

- *"Zero for the trivial bundle on every closed run (finite first homology)."* **Holds,** 11 of 11.
- *"For the others the session does not know ... whether it is one the line uses is what the run decides."*
  **Decided:** one of the line's own bundles has room on every run. It is V, on all eleven; and the sign of a kept
  parity with T -> -1, on the six runs that keep one.
- *"Fails as a statement of 'nothing free' on any run where one of the line's own bundles has a nonzero dimension."*
  **It fails on all eleven runs,** by V (1, or 3 on F F F), and on six of them also by chi- (and on F F F by V x chi).
  What does stand: nothing is free in the state's own algebra S, in the trivial bundle, in the orientation sign, in a
  kept parity with T -> 1, or in S times a parity.
- The plan's explored note, that small-index subgroups have infinite first homology, is accounted for: the kernel of
  Gamma -> G has free rank 3 or 1, and all of it is the shifts of the shadow in flat space.

## The decisive script

- `decisive.py`, SHA-256 `c62d1ac0110f4f0a...`; its output `decisive_out.txt`, SHA-256 `ad63ce0516988366...`.
  Standard library only; about 2 seconds; exit 0. It recomputes both routes for the 11 runs, compares with the table
  filed inside it, and prints 23 lines starting `DECISIVE:`.
- The others: `closed_runs.py` (everything, per run; writes the two tables), `second_program.py` with
  `second_program.g` (GAP), `open_control.py`, `formula_check.py` (about 20 seconds), `dihedral_family.py`,
  each with its `_out.txt`.

## The control

`control.py` runs `decisive.py --plant open`: **the closing relation T^(2n) = 1 is left out of every group.** Then
the trivial line has dimension 1, Gamma^ab is infinite, S x chi has dimension 1, and 16 of the 23 lines do not hold.
It prints `CONTROL FAILS:` and exits 1, without a traceback (`control_out.txt`).

## What would make the result fail

- A bundle of the list that is not a representation of Gamma(run, n), or does not factor through G (each was
  multiplied out; a slip in the convention for psi or for the order of the lifts would show there, and the GAP
  program builds both by itself).
- A coset table or a traced relator that is wrong in both routes at once: they share that part. The GAP program does
  not share it, and the statement by hand uses neither a coset table nor a relator (it uses psi modulo 2 and the
  bundles' matrices).
- The first computation (Fox calculus) giving another dimension anywhere in the table.
- For the readings: if a field of the line is deformed inside another group than the one named, its adjoint is
  another bundle and the number is another.

## What was not done

- Runs of more than 6 adds are not in the claim. `formula_check.py` goes to 10 adds by python alone (no GAP).
- No proof for every run: the reason above is by hand and unread.
- Nothing beyond first order, except the families of `dihedral_family.py`. Obstructions, and the shape of the space
  of flat fields near these points, are not computed.
- No bundle outside the list: no SU(5) field other than the still one and the sign 3 + 2; no bundle through another
  finite quotient (for a quarter turn the two-dimensional part of P is one, and it is not among the line's bundles).
- The half turns are not closed. No closing along l, no larger axis than the least.
- Whether Gamma(run, n) is the group of the closed space as B2064 builds it is taken from the plan, not shown here.
  Two things fit: the two-sided cover of the tick's closing has abelianisation Z/3, and that of F F F has Z/4 + Z/4,
  the record's line.
- Nothing is compared with a measured value. No physics is claimed.

## For the session that reads this

- PLAN.md speaks of "the eleven odd runs of up to five adds". Counted here: 10 cyclic words of up to five adds (8
  with a hand) and 16 of up to six (11 with a hand).
- PLAN.md's K3 says "each closed run of K2" (up to eight adds); this package was set at 6.
- The labels (p, q) are those of this folder's rotation of each word; compare by run and by dimension, or use the
  line of rotations in `closed_runs_out.txt`.
