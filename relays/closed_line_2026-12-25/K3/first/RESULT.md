# K3, first computation — what is free in the fields on a closed odd run, to first order

*Package K3 of `relays/closed_line_2026-12-25/PLAN.md`, the "first" computation. Exact; data-free; nothing is compared with a
measured value. The package's second computation is in another folder, which was not opened. **0 of 19**, and nothing here
changes it.*

## The claim

On each of the 11 odd runs of at most 6 adds that have a hand, closed along T T with its least axis n, the first cohomology
of Gamma(run, n) is **0** with the trivial line, the orientation sign, each kept parity sign with T -> +1 and the state's
own algebra S; it is **1** with each kept parity sign with T -> -1; and with the three directions V it is the number of
directions the run's turn of the cube keeps (**3** on F F F, **1** on the ten others).

So, to first order: the state and the still SU(5) field cannot be moved on any of the 11; a sign field of type 3 + 2 on a
kept parity cannot be moved if T -> +1 and has 12 directions if T -> the sign. All of (i), (ii), (iii) are zero exactly on
the five runs that turn the cube by a third, which keep no parity.

## Scope

- **Object:** the group Gamma(run, n) = < a, b, T | T a T^-1 = psi(a), T b T^-1 = psi(b), T^(2n) = 1 > and the real
  representations listed below. That this group is the group of the run closed along T T with an axis of order n is taken
  from the plan and from B2064; it is not shown here. One tie to the record was computed (the GAP program; for F F F also
  `two_sided_cover.py`): the two-sided cover, made abelian, is Z/4 + Z/4 for F F F and Z/12 + Z/12 for L L L L F F F, the
  homology B2064 has for those closings (`larger_runs_out.txt` there, made with SnapPy).
- **Reach of the computed claim:** a stated list, the 11 runs F, LF, LLF, FFF, LFFF, LLLLF, LFLFF, FFFFF, LLLLLF, LLLFFF,
  LFLFLF, each at its least axis.
- **Computed beyond the list, by the same script:** the 65 further runs with a hand of 7 to 10 adds, and the 11 runs with
  the axis 3 n. Each has the row of its turn (below).
- **An argument for every odd run with a hand** is written out below. It is by hand, by the same computation's author, and
  has been read by nobody else. The computed claim does not rest on it.
- **Assumed:** the standard reading of H^1(Gamma; ad rho) as the tangent space to flat fields at rho. First order only.

## Definitions

- F2 = < a, b >, l = a b a^-1 b^-1. L: a -> a, b -> b a. P: a <-> b. F = L P. A run is a cyclic word in L and F with an odd
  number of F; its adds are its letters. psi: x, y = a, b; for each letter c of the run, written in L and P, from the first:
  x, y = subst_c(x), subst_c(y); psi(a) = x, psi(b) = y. For the tick psi(a) = b, psi(b) = a b.
- The common point: a -> i, b -> j in the unit quaternions. The lifts: u_L = (1 - i)/sqrt2, u_P = (i + j)/sqrt2. The run's
  lift is U = u_(last letter) ... u_(first letter); then U rho(x) U^-1 = rho(psi(x)). (Tested on all 16 runs; the other
  order holds on 6 of them only.) C is the rotation v -> U v U^-1 of the imaginary quaternions in the basis i, j, k, a
  signed permutation matrix. tr C = 3, 1, 0, -1: the cube is turned by nothing, a quarter, a third, a half. A run has a hand
  unless tr C = -1. The least axis n is 1, 2, 3 for nothing, a quarter, a third.
- A parity (p, q) is the sign a -> (-1)^p, b -> (-1)^q. The run keeps it if psi does not change it.
- The bundles W: **W0** trivial; **We** a, b -> 1, T -> -1; **chi(pq)+**, **chi(pq)-** a kept non-zero parity with T -> +1,
  T -> -1; **V** a -> diag(1,-1,-1), b -> diag(-1,1,-1), T -> -C; **S** the same with T -> +C; **V\*chi(pq)**, **S\*chi(pq)**
  these tensored with chi(pq)+.
- H^1 by Fox calculus: a cocycle is (v_a, v_b, v_T) in W^3 killed by the matrix (rho(d r / d x)) over the three relators
  r and the three generators x; a coboundary is (rho(g) w - w)_g; h1 = dim(cocycles) - dim W + h0, h0 = dim W^Gamma.
- Flat fields, first order: (i) the state, a -> i, b -> j, T -> a phase times U, has the adjoint bundle S: h1(S).
  (ii) The still SU(5) field: 24 h1(W0). (iii) The SU(5) field g -> diag(1, 1, 1, chi(g), chi(g)) for a sign chi of
  Gamma(run, n): 12 h1(W0) + 12 h1(chi); with chi = chi(pq)+ the sign sits on a and b only, with chi = chi(pq)- on T as well.

## Seen first

- **Swept** (two sweeps, `--refs --full`; one lane's name is left out of both lines and written as "[the assistant session of
  2026-12-20]", because it holds a word this folder's files may not contain):
  `VERDICT topic-sweep /(first cohomology|H\^?1\(|twisted cohomology|infinitesimal(ly)? (rigid|deform)|deformation.{0,40}(flat|represent)|Fox (calculus|jacobian|derivative)|locally rigid|flat (connection|bundle).{0,60}(deform|modul|free))/ (full text): 95 of 1805 arcs on main match (NEGATIVE 13, OPEN 9, PROVED 73); 3 register rows match (DONE 1, QUEUED 2); 6 other lanes match (agy-002/verify 850, agy/qhc-listening-2026-12 901, chat1/web-seat 655, [the assistant session of 2026-12-20] 901, cld/intelligent-fermat-4en5k8 904, sm/cards 899)`
  and
  `VERDICT topic-sweep /(closed run|closing|closed space|orbifold|special points).{0,160}(cohomology|H\^?1|deform|rigid|moduli|free (number|length|shape)|Fox)|(cohomology|H\^?1|deform|rigid|Fox).{0,160}(closed run|closing of|orbifold|special points)/ (full text): 8 of 1805 arcs on main match (NEGATIVE 2, PROVED 6); 1 register rows match (DONE 1); 6 other lanes match (agy-002/verify 35, agy/qhc-listening-2026-12 38, chat1/web-seat 30, [the assistant session of 2026-12-20] 38, cld/intelligent-fermat-4en5k8 39, sm/cards 38)`.
  The lanes were counted, not read. The 95 and 8 arcs were read by their verdict lines; B1926, B2053 and B2064 were opened.
  None computes the cohomology of a closed run. Five bear on it:
- **B2064, section 5** (`flat_motions.py`): every odd run of up to 8 adds has a shadow in flat space, of dimension 3 if the
  cube is unturned and 1 otherwise. That is h1(V) of the OPEN run. This package finds the same numbers and that the closing
  keeps them.
- **B1926**: on a bundle that cannot be oriented, a class over a character trivial on the turn of orientation vanishes on the
  loop round both records, and over a character twisted by the orientation sign it is free there. That is the mechanism of
  step 3 below, for one line at a time on the open bundle.
- **Register row P-635** (it cites B1836; the arc was not opened): on the fibre alone, H^1 with the state's algebra is 3
  with the boundary free and 0 with it held. Step 3 uses the same fact.
- **B2064, section 4:** the sign characters of the closed space are the sign of the turn and the parities the run keeps.
- **B1260:** on a closed oriented space of three dimensions duality makes h1 of a bundle and of its dual equal. A closed run
  is not oriented and has two special points; the second pattern below is the same count with the orientation sign and the
  special points put in.
- **Literature, from memory, not read here:** Fox calculus for the cohomology of a presented group; that H^1 with
  coefficients in the adjoint bundle is the tangent space to flat fields, and that its vanishing gives local rigidity; the
  five-term exact sequence of a group extension; the lemma on induced modules; duality and the fixed-point formula on a
  closed orbifold; that for a flat crystal H^1 with the turning part as coefficients counts the free lengths of the cell.

## The result

h1, from `h1_table.tsv`. "-": the run does not keep that parity, the sign is not a bundle on it (50 such signs were tested:
each fails a relator).

| run | turn | n | group made abelian | W0 | We | chi+ (each kept) | chi- (each kept) | V | S | V\*chi | S\*chi | parities kept |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F | a third | 3 | Z/6 | 0 | 0 | - | - | 1 | 0 | - | - | none |
| LF | a quarter | 2 | Z/2 + Z/4 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | (1,1) |
| LLF | a third | 3 | Z/3 + Z/6 | 0 | 0 | - | - | 1 | 0 | - | - | none |
| FFF | nothing | 1 | Z/2 + Z/2 + Z/2 | 0 | 0 | 0, 0, 0 | 1, 1, 1 | 3 | 0 | 2, 2, 2 | 0, 0, 0 | (0,1), (1,0), (1,1) |
| LFFF | a quarter | 2 | Z/2 + Z/12 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | (0,1) |
| LLLLF | a third | 3 | Z/30 | 0 | 0 | - | - | 1 | 0 | - | - | none |
| LFLFF | a third | 3 | Z/3 + Z/18 | 0 | 0 | - | - | 1 | 0 | - | - | none |
| FFFFF | a third | 3 | Z/66 | 0 | 0 | - | - | 1 | 0 | - | - | none |
| LLLLLF | a quarter | 2 | Z/2 + Z/12 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | (1,1) |
| LLLFFF | a quarter | 2 | Z/2 + Z/20 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | (0,1) |
| LFLFLF | a quarter | 2 | Z/2 + Z/28 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | (1,1) |

- **Each bundle is a representation of Gamma(run, n):** 76 bundles on the 11 runs, each tested on the three relators,
  T^(2n) = 1 among them. None is dropped. V fails T^(2m) = 1 for every m below n.
- **h0** (`h0_table.tsv`): 1 for W0 and for each S\*chi (the kept direction is a constant section); 0 for every other bundle.
- **The left-out runs:** LLLF, LLFFF, LLFLFF, LLFFLF, LFFFFF turn the cube by a half and have no hand.
- **Two ties to the record, by hand.** The tick's closed group is the group of a cubic crystal whose point group acts on
  space without an invariant line or plane (B2064, section 5), so the only motions with that turning part are changes of
  the cell's size: one free length there, h1(V) = 1 here. The closing of F F F is flat with turning parts diag(+-1, +-1, +-1),
  so three lengths are free (the plan's K2 expects three): h1(V) = 3 here.

**The decision.**

| runs | (i) the state | (ii) the still SU(5) field | (iii) the sign 3 + 2, T -> +1 | (iii) the sign 3 + 2, T -> the sign |
|---|---|---|---|---|
| F, LLF, LLLLF, LFLFF, FFFFF (a third) | 0 | 0 | no parity is kept | no parity is kept |
| LF, LFFF, LLLLLF, LLLFFF, LFLFLF (a quarter) | 0 | 0 | 0 | **12**, on the one kept parity |
| FFF (nothing) | 0 | 0 | 0, 0, 0 | **12, 12, 12**, on each of the three kept parities |

- Every one of (i), (ii), (iii) is zero on 5 runs: F, LLF, LLLLF, LFLFF, FFFFF.
- Not zero, 8 cases on 6 runs: LF chi11-: 12. FFF chi01-, chi10-, chi11-: 12 each. LFFF chi01-: 12. LLLLLF chi11-: 12.
  LLLFFF chi01-: 12. LFLFLF chi11-: 12.
- The sign on T alone (a, b -> 1, T -> the sign) uses We: 12 h1(W0) + 12 h1(We) = 0 on all 11.
- **The other bundles with h1 not zero:** V on every run (1; 3 on FFF) and V\*chi on FFF (2 each). V is not the adjoint
  bundle of (i), (ii) or (iii). H^1(Gamma; V) is the space of actions of the group on flat space by motions with turning
  part V, the origin apart: B2064's shadows. The closing keeps all of them. On a quarter turn the one class of V is the class
  of chi- on the kept direction; on FFF the three classes of V are the three chi-.

**What the numbers say, as deformation theory, first order only.**

- (i) The state's flat bundle is rigid to first order on each closed run, h1(S) = 0. This uses T. On the two-sided cover
  of the closed run the same algebra has h1 = h1(S) + h1(V) = 1, or 3 on FFF (`two_sided_cover.py`, computed on the cover's
  own presentation): there the state has first-order motions, and T turns each into its negative. Whether they exist beyond
  first order is not decided here.
- (ii) The still field is rigid to first order: the group made abelian is finite on each closed run.
- (iii) With T -> +1 the sign field is rigid to first order. With T -> the sign it has 12 first-order motions, one for each
  generator of SU(5) that the sign matrix turns over.

**One step beyond first order, for the lines only** (`family_exhibit.py`; a remark, outside the package's first-order
question). A cocycle z with values in a sign chi is a homomorphism g -> (x -> chi(g) x + z(g)) to the motions of a line. If X
is a generator that the sign matrix turns into -X, then g -> exp(theta z(g) X) diag(1,1,1,chi(g),chi(g)) is a flat SU(5)
field for every theta, and it is the sign field at theta = 0. With X = E_14 - E_41 and the angle of cosine 3/5 the relators
were multiplied out in exact fractions on all 8 cases: they give the identity, and the loop l goes to a rotation that is not
1 (it is 1 for the sign field). So each of the 12 directions, taken alone, is the start of a family of flat fields. Whether
the 12 can be moved together is not decided. In group terms: Gamma(run, n) maps onto the infinite dihedral group for each
kept parity.

**Three patterns, counted by the decisive script and not put in.**

- Of each pair W, W\*We the smaller h1 is 0 (76 of 76). What is free sits in the bundles where the turn of orientation acts
  with the other sign: chi- and not chi+, V and not S.
- h0(W) - h1(W) + h1(W\*We) - h0(W\*We) = (1/n) times the sum over odd m below 2n of tr_W(T^m), for 76 of 76 bundles. This is
  what the Euler number of a closed space of three dimensions with two special points gives when duality is twisted by the
  orientation sign (from memory; not proved here). With the first pattern it fixes every row: the classes that exist are the
  ones the two special points ask for, and no others.
- The row depends on the turn only (76 runs with a hand of at most 10 adds; the 11 again with the axis 3 n).

**Why the row depends on the turn only: an argument for every odd run with a hand** (by hand; each step was also computed,
`open_run_control.py`, items 2, 4, 5).

1. *Closing.* A cocycle of Gamma(run, n) is a cocycle z of the open group with z(T^(2n)) = N z(T) = 0, where
   N = 1 + rho(T) + ... + rho(T)^(2n-1); the coboundaries are the same. (k = T^(2n) acts as 1 on W, so
   z(g k g^-1) = rho(g) z(k): z vanishes on every conjugate of k as soon as it vanishes on k.) So h1(closed) is at most
   h1(open). If rho(T) has no eigenvalue 1 then N = 0, because (rho(T) - 1) N = rho(T)^(2n) - 1 = 0, and
   h1(closed) = h1(open).
2. *The open run* is F2 extended by the powers of T, so h1(open; W) = h0(W) + the dimension of the classes of H^1(F2; W)
   that T keeps, T sending a cocycle z of F2 to x -> rho(T)^-1 z(psi(x)) (the five-term exact sequence).
3. *The loop.* For a non-trivial sign chi of F2, H^1(F2; chi) is a line and z -> z(l) = (1 - chi(b)) z(a) - (1 - chi(a)) z(b)
   is one-to-one on it. For an odd run psi(l) = l^-1 (L keeps l, P inverts it), and z(l^-1) = -z(l) because l acts as 1.
   So if W is a sum of non-trivial signs on F2 (each chi, V, S), then z -> z(l) identifies H^1(F2; W) with W, the class
   T makes of z has the value rho(T)^-1 z(psi(l)) = -rho(T)^-1 z(l) on l, h0 = 0, and
   **h1(open; W) = dim ker(rho(T) + 1)**: 1 for chi-, 0 for chi+; for V, where rho(T) = -C, the directions C keeps, 3 or
   1; for S, where rho(T) = C, the directions C turns into their negatives, none unless the turn is a half.
4. *The trivial signs.* On H^1(F2; R) = R^2, psi acts by its matrix M on the abelian F2. det M = -1, and tr M is at least 1:
   M has no negative entry, so tr M = 0 would make it the exchange matrix, whose entries add up to 2, and each add raises
   the sum of the entries. The characteristic polynomial x^2 - (tr M) x - 1 is then not 0 at 1 or at -1, so T keeps no
   class of H^1(F2; R) with either sign: h1(open; W0) = 1, the class with z(T) = 1, and h1(open; We) = 0. That class has
   z(T^(2n)) = 2n, so it does not go over the closing.
5. *Together.* Closed: W0, We, chi+, S give 0 (steps 1, 3, 4). On chi- and on V, T has no eigenvalue 1 (C has no eigenvalue
   -1 on a run with a hand), so closed = open: 1, and 3 or 1.
6. *V\*chi and S\*chi* are the trivial sign on the kept direction e plus two non-trivial signs; C e = e, since e is the axis
   of a quarter turn or C = 1. Steps 3 and 4 on
   the two parts give open V\*chi = 2 unturned, 0 for a quarter, unchanged by the closing; open S\*chi = 1, the class with
   z(T) = e, which the closing removes since N e = 2n e.
7. *The parities kept.* C permutes the three coordinate lines as psi permutes the three non-zero parities. So a run keeps 3
   parities if unturned, 1 for a quarter, none for a third.

So for every odd run with a hand, at every axis for which the bundles are defined: (i) = 0, (ii) = 0, (iii) = 0 with T -> +1
and 12 with T -> the sign for each kept parity; all zero exactly on the runs that turn the cube by a third.

## The expectation of PLAN.md, and how it came out

- *"Zero for the trivial bundle on every closed run (finite first homology)."* **Held:** h1(W0) = 0 and the group made
  abelian is finite on 11 of 11 (and on the 65 further runs).
- *"For the others the session does not know ... Whatever comes out is kept."* It came out as the table above: S, chi+, We
  zero everywhere; chi- one on each kept parity; V one, or three on FFF.
- *"Fails as a statement of 'nothing free' on any run where one of the line's own bundles has a nonzero dimension; that run
  is then listed with the dimension."* **"Nothing free" fails on all 11 runs,** through V: dimension 1 on F, LF, LLF, LFFF,
  LLLLF, LFLFF, FFFFF, LLLLLF, LLLFFF, LFLFLF and 3 on FFF. Through the sign of a kept parity it fails on 6 runs, with
  T -> -1 only: dimension 1 on LF, LFFF, LLLLLF, LLLFFF, LFLFLF and 1 on each of three parities on FFF. It holds for the
  state's own algebra and for the trivial bundle on all 11.
- *"Read with care: a nonzero dimension is an infinitesimal statement."* Kept. Beyond first order only the lines were
  looked at (the exhibit above).

## The decisive script

- `python3 decisive.py`, standard library only, under 15 seconds, exit 0. SHA-256, first 16 hex digits: **499db4c61a9fcf8d**.
- Its kept output `decisive_out.txt`: 60 lines, each starting "DECISIVE:". SHA-256, first 16 hex digits: **c0bd517b73d0ea48**.
- It tests its own method while it runs and exits 1 if a test fails: the order of the product that gives U; each bundle on
  each relator; each vector of the Fox matrix's kernel is put into the affine group of W and the relators are multiplied
  out there, with no Fox rule (160 vectors on the list); each coboundary lies in the kernel; on three open runs the
  trivial line gives 1. The results are printed as they come and are not asserted.

**Computed three ways inside this folder** (one session; not a check by another seat):

| what | how | where |
|---|---|---|
| the table | Fox calculus, exact fractions, standard library | `decisive.py`, `closed_run_h1.py` |
| the same 176 cells, and all 36 rotations of the 11 runs | no Fox rule: sympy, relators multiplied out in the affine group with unknown shifts; runs made from compositions; U as a 2 x 2 matrix | `crosscheck.py` |
| the same 76 bundles (h0, h1, n, the group made abelian) | GAP, a second program: no Fox calculus, ranks of first homology of subgroups of finite index (stabilisers of a coordinate vector and of its line) | `gap_second_program.g` |

**The open run** (`open_run_control.py`): on F, LLF, FFF, and on all 16 runs, the trivial line gives 1, the rank of the first
homology. Fox calculus and the five-term sequence, coded apart, agree on 124 of 124 bundles. V has the record's dimension
(B2064) on 16 of 16 runs. On F and LLF: W0 1, We 0, V 1, S 0. On FFF: W0 1, We 0, chi+ 0, chi- 1, V 3, S 0, V\*chi 2, S\*chi 1.

## The control

`python3 control.py` plants one error: in the Fox derivative the term of an inverse letter is taken as -1 in place of
-x^-1. Nothing else is changed. The tests of the method catch it (283 faults on the 11 runs, their axes 3 n and the three
open runs; 46 of the 60 lines differ; the tick's row becomes V = 0, S = -1), and the control exits with status 1 and no
traceback. Status 0 would mean the error was not
caught; status 3 that the sound run itself had a fault or something raised.

## What would make the result fail

- Another exact computation giving another number in any cell of `h1_table.tsv` or `h0_table.tsv`, or finding that one of
  the 76 bundles fails a relator of Gamma(run, n).
- For the reading as the closed run's fields: Gamma(run, n) not being the group of the run closed along T T with an axis of
  order n.
- For the argument for every run: an odd run with a hand whose row is not the row of its turn. None among the 76 of at most
  10 adds.

## Not done

- Runs that turn the cube by a half. Runs of more than 10 adds (computed: none; the argument covers them).
- Axes other than n and 3 n.
- Anything beyond first order, except the exhibit for the lines: no obstruction was computed, the 12 directions were not
  moved together, and the first-order motions of the state on the two-sided cover were not followed.
- Other bundles: the five itself, SU(5) fields that are not a sign of type 3 + 2, fields with values in the centre, the
  doublet of the state with its phase and the spin. Only the adjoint bundle of the state was used.
- Which spaces the closed runs are (package K2). SnapPy and Regina were not used here.
- The identity at the special points is counted on 76 bundles and not proved. The five-term sequence, the lemma on induced
  modules and the reading of H^1 as a tangent space are standard facts recalled, not read here.
- No size, mass, angle or coupling. No meaning is given to the 12 or to the families.

## Files (all in this folder)

- `decisive.py`, `decisive_out.txt`; `control.py`.
- `closed_run_h1.py`, `closed_run_h1_out.txt` (every object of every run written out), `h1_table.tsv`, `h0_table.tsv`.
- `open_run_control.py`, `open_run_control_out.txt`.
- `crosscheck.py`, `crosscheck_out.txt`.
- `gap_second_program.g`, `gap_second_program_out.txt` (run as `gap -q --quitonbreak gap_second_program.g`).
- `two_sided_cover.py`, `two_sided_cover_out.txt`; `family_exhibit.py`, `family_exhibit_out.txt`.
