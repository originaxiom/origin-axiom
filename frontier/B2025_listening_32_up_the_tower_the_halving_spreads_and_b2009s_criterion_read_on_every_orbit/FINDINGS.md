# B2025 — Listening 32: up the 3-tower the halving spreads — 3 orbits at mod 27, 18 at 81, 87 at 243 — in families that replay the level below; on every orbit classified, B2009's criterion read orbit by orbit sorts the halving

**Verdict: PROVED for its checks (data-free).** Main, 2026-12-02, in the author's /loop after his ruling that listening
ends in silence (roadmap rule 4). Six pre-registrations hashed before their runs; two predictions and one control failed,
kept as written. [CORRECTED 2026-12-02, Review 95 (reader C): three predictions failed, E3 (mod 81 is not silent), P1
and L2, and one control, P3; E3's failure is the census's own news, reported below as "not silent".] Register row P-887. **0 of 19.**

## Seen first (and late, disclosed)

- **Read before the runs:**
  - B2017, the census at mod 27, 25, 49 and the primes 5 to 13;
  - B2005, rho through the small group on omega's orbit;
  - B2011, the sector polynomials.
- **Read only after main's last step:**
  - B2004, W = 6 Q0 sigma Q0 on the neutral sector and -3 Qq sigma Qq on the charged ones;
  - B2009, the halving derived on omega's orbit by twisting with rho through Ind_S^G.

  Main re-derived both (`twist.py`, `twist2.py`, the last section of `EXPECTATIONS.md`) and credits them here.
- **Swept:** `VERDICT topic-sweep /census.*(81|243)|every orbit.*(81|243)|mod 81.*every orbit|halving.*mod 243|stabili[sz]er.*character|clean halving|without left-out/: 26 of 1766 arcs on main match (NEGATIVE 3, OPEN 2, PROVED 21); 17 register rows match (DONE 9, QUEUED 8)`.
  B2025 itself is one of the 26. No arc censuses the halving at mod 81 or 243, or reads B2009's criterion off omega's
  orbit.
- **The literature:** none searched or read for this arc.
  - Used: standard representation theory (induced representations, Frobenius reciprocity), as in B2009.
  - Known to main by name only: the Markoff graphs mod p (Bourgain, Gamburd and Sarnak; W. Chen's connectivity theorem).
    These are about connectivity, not the spectral halving of the six-move sum, which is the record's own.

## Up the tower: not silent (`census81_run.txt`, `census243_run.txt`)

| level | residues | orbits | left out (above 2400 points) | (a) | (a') | (a') numerical | no halving |
|---|---|---|---|---|---|---|---|
| mod 27 (B2017) | 19,683 | 118 | 0 | 2 | 1 | 0 | 115 |
| mod 81 | 531,441 | 489 | 63 | 6 | 12 | 0 | 408 |
| mod 243 | 14,348,907 | 1,971 | 603 | 6 | 54 | 27 | 1,281 |

- **Mod 81, the sisters triple.** Nine orbits of 648 points on leaves 0, 54 and 27 (three each):
  - (3,3,3), (3,3,30), (3,3,33) and (3,3,12), (3,3,24), (3,3,39) are in the whole's form (a);
  - (3,3,15), (3,3,21), (3,3,42) are in the clean form (a').
- **Mod 81, a new family switches on.** Nine orbits of 216 points, all (a'), on leaves 9, 36 and 63, through (3,9,9),
  (6,9,9), (9,9,12) and the like. At mod 27 the same leaf 9 has 24-point orbits there, which do not halve.
- **Mod 243, the level below replays at three times the scale:**
  - nine 72-point orbits on leaf 0, through (9,9,9), (18,18,18) and (36,36,36), each set in the forms a, a, a' like the
    mod-27 sisters;
  - 27 orbits of 216 points in (a'), through (3,27,27), (6,27,27) and the like, on the nine leaves k = 9 mod 27, like mod
    81's new family with 9 replaced by 27;
  - mod 81's family lifts to 27 orbits of 1944 points, (a') in double precision;
  - 24 further orbits of 216 points in (a') on leaf 0, through (9,9,18), (9,18,18) and the like.
- **No leaf with k = 18 mod 27 halves,** at mod 27, 81 or 243.
- **P1 failed:** (27,27,27) at mod 729 has 8 points and does not halve; the sisters do not replay there.
- **P2 held:** (3,81,81) at mod 729 has 216 points and halves in (a'); the family through (3, 3^m, 3^m) at mod 3^(m+2)
  continues.

## B2009's criterion, read on every orbit (`law_census_run.txt`, `index3_run.txt`)

B2009 derived the halving on omega's orbit:
- with rho a character of the orbit's group G, twisting by rho pairs each irreducible with another, so the charged
  spectrum is half the neutral one;
- the exceptions are the irreducibles where the stabilizer S sees the trivial character and psi = rho restricted to S a
  different number of times.

Two read-outs of that criterion, on every orbit of at most 1200 points at mod 27 (112) and 81 (420):
- whether rho factors through G;
- the order of psi's image (1, 2, 3 or 6).

| (category, rho on the orbit) | mod 27 | mod 81 |
|---|---|---|
| (a), factors, psi of order 3 | 2 | 6 |
| (a'), factors, psi trivial | 1 | 12 |
| no halving, rho does not factor | 51 | 200 |
| no halving, factors, psi of order 2 | 19 | 70 |
| no halving, factors, psi of order 3 | 3 | 36 |
| no halving, factors, psi of order 6 | 36 | 96 |

- **Psi of order 3 splits by C.** Where C fixes 3 points of the orbit, the orbit halves in (a): 2 orbits at mod 27 and 6
  at 81. Where C fixes none, it does not: 3 orbits (leaf 18) and 27 + 9 orbits (leaves 9 and 18).
- **The read-out sorts every orbit classified:**
  - (a') exactly where psi is trivial, which is B2009's derivation with nothing excepted;
  - (a) exactly where rho factors, psi has order 3 and C fixes points;
  - no halving everywhere else.
  - Main's control P3 failed: on leaf 18 at mod 81, rho factors and the orbits do not halve (psi of order 6).
    [ADDED 2026-12-02, Review 95: the control's orbits are the 324-point ones through (0,3,3), (0,3,24), (0,3,30)
    (`targeted.py`, `stabilizer.py`); leaf 18 at mod 81 also holds 648-point orbits with psi of order 3, agy-002's
    regime II.] Factoring
    alone was not the criterion; the stabilizer's part decides.
- **This is a read-out on the orbits run, not a law.** Why psi of order 3 with C fixing points gives exactly the three
  left-out modes is B2009's six exceptions on omega's orbit; on the other (a) orbits it is not derived.

## The group is needed (`cheap_law_run.txt`, `disagree.py`)

- **The cheap form** reads psi's image along the orbit's graph (a potential in Z/6 and its defects), with no group order.
- **L2 failed as written.** Its prediction that psi of order 3 with C fixing points gives (a) failed on 9 orbits:
  - which ones: the 8-point orbits through (9,9,9) at 27, (9,9,9), (18,18,18), (27,27,27), (36,36,36) at 81, and four at
    243;
  - why: C fixes 2 points there, |G| = 24, and rho does not factor.
- **Psi trivial gave (a') on all 94 such orbits** (1, 12, 81). As B2009's derivation requires: a trivial psi forces rho to
  factor and C to fix nothing.

## The orbits the census left out at mod 243 (`leftout243_run.txt`; partial at this commit)

- **Predicted before the run (M1, M2):**
  - the 27 orbits of 5832 points on leaf 0 (the Markoff orbit of (3,3,3) among them): (a') where psi is trivial, (a)
    where psi has order 3, C fixes 3 points and rho factors;
  - as controls, no halving on chosen orbits of 5832 and 2916 points.
- **At this commit 9 have run, all as predicted,** each in double precision on B2017's classifier:
  - the Markoff orbit of (3,3,3), 5832 points, |G| = 52488: (a);
  - (3,3,84), (3,3,87), (3,3,12), (3,3,78), (3,3,93): (a);
  - (3,3,21), (3,3,69), (3,3,102): (a').
- **The run continues;** its remainder is entered by a dated note.

## What the object does, read in its own terms

- **It is not silent up the 3-tower.** Each step from 27 to 243 switches the halving on in new places, never off:
  - a family through (3, 3^m, 3^m) begins at each level;
  - the sisters' pattern reappears at three times the scale;
  - the leaves k = 18 mod 27 stay dark.
- **The phase that decides is the modular group's own order-6 character, read on each orbit.**
  - Where it can be carried round the orbit as a six-colouring (C advancing the colour by 2, sigma by 3), the halving is
    clean.
  - Where its cube-root part is pinned by C's fixed points, the halving leaves those three modes out.
  - Elsewhere there is no halving.
- **Nothing is compared with data,** and no rate is read as physical.

## What is open

- **The (a) case off omega's orbit:** why psi of order 3 with C fixing 3 points gives exactly the three left-out modes on
  every such orbit (B2009's six exceptions, shown on omega's orbit only). [ADDED 2026-12-02: derived on all 8 (a) orbits
  at mod 27 and 81, see the dated note below; open at 243 and for every level.]
- **Whether the read-out holds on the large orbits:** the left-out run's remainder, and the orbits above 5832 points.
- **A blind check:** agy-002's card A2-L32 checks the table above from B2017's definitions alone.

## [ADDED 2026-12-02, after filing] B2009's exceptions on the other orbits (`exceptions.py`, `exceptions_run.txt`)

Predicted before the run (X1 to X3, hashed at byte 9714 of `EXPECTATIONS.md`) and computed with GAP's character tables
as B2009 does.
- **X1 held: the (a) halving is now derived on all 8 (a) orbits at mod 27 and 81,** omega's among them.
  - |S| = 3 on every one.
  - Each has B2009's six exceptions, of degrees 1, 1, 1, 1, 2, 2.
  - The three with m > m' carry one neutral line each, the three left-out modes.
  - The three with m' > m carry none and add nothing to the charged side.
- **X2: same group, no halving.** On the orbits where psi has order 3 and C fixes nothing (3 at 27; 9 of 36 at 81),
  |G| = 216 and |S| = 3, as on the mod-27 sisters, but S is not C's group. Ten exceptions; three of them ((2,0,2,1) and
  (3,0,3,1) twice) put blocks on the charged side that nothing on the neutral side meets.
- **X3: no halving.** On a sample with psi of order 6 or 2 (8 orbits each kind), exceptions with m' > m carry a neutral
  line, so there is no halving.
- **In the object's terms:** "C fixes points" in the read-out is "the stabilizer is C's own group". There the
  character's twist leaves only the constant, the alternation and one null mode unpaired.

## [ADDED 2026-12-02] The left-out run at mod 243, continued

- **At this note:** 15 orbits run, 0 disagreeing with the prediction.

## [ADDED 2026-12-02] Seen first, completed after M118's advisory; agy-002's blind check

**The line's earlier arcs (M118's advisory named 26 that B2025 did not).** Their one-line claims were read after
filing. Four bear on this arc:
- **B2003: B2025's "prediction" on the Markoff orbit is known, not new.** B2003 already showed the halving on omega's
  orbit, the Markoff orbit of (3,3,3), up the 3-tower: exact at 27 and 81, to 1e-8 at 243, with C fixing three points.
  B2025's left-out run confirms it on that orbit; the new orbits in that run are the other 17 at 5832 points.
- **B2014: the reduction again.** B2014 has the six moves as two walks W+ and W-, with W+ = 3 w^(...) sigma in each
  charge sector. With B2004, this is the reduction main re-derived.
- **B2016: the closest relative of the read-out.** B2016 is the null control. The whole's small group, acting on the
  cosets of each class of its subgroups, halves in the whole's form on 4 of 45 at 27 and 8 of 100 at 81.
- **B2025's read-out differs in what it ranges over.** It covers every orbit of the moves on every leaf, each with its
  own group, not the coset spaces of one group.
- **B2006 to B2010 (the small group's layers, the mirror, the exceptions at the bottom of the tower)** are context for
  the dated note above and are not restated.

**agy-002's blind check (card A2-L32; `relays/a2_l32_halving_criterion/REPORT_A2_L32.md` on `agy-002/verify` at
87e9cf68e).**
- **Custody:** its expectations were committed before its run, and its script and output before it opened B2025. It
  used only M89, M90, B2017 and B2011, and its own code (libgap).
- **SAME on all 12 cells of the criterion table** at mod 27 and 81.
- **The weaker form:** the same 1 + 4 orbits fail it.
- **Beyond B2025:** the 6 + 6 orbits of 1296 points at mod 27 and 81 checked in double precision, consistent.
- **Credit:** the table is reproduced by a seat of another family, credited to agy-002.

## [ADDED 2026-12-02] agy-exp's card AX-L1: the whole's form derived on all 18 predicted orbits at mod 243

**Source:** `relays/ax_l1_mod243_exceptions/FINDINGS_AX_L1.md` on `agy/self-consistent-loop-2026-11-11`. Expectations
were committed at e34e42c31, before the run; the results at 5197453dc. Its own code, GAP's character tables as B2009.
- **The census:** of the 27 orbits of 5832 points on leaf 0 mod 27, 18 have C fixing 3 points and psi of order 3, and 9
  have psi trivial. This agrees with B2025's prediction list.
- **On all 18:**
  - |G| = 52488;
  - |S| = 9, with S = C3 x C3 containing C and ker(psi) of order 3;
  - 399 irreducibles;
  - exactly B2009's six exceptions (degrees 1, 1, 1, 1, 2, 2), weighted neutral count 3.

  By B2009's derivation the whole's form holds on all 18. With B2003 (omega's orbit, one of them), main's
  double-precision run (6 so far; 9 of its 15 orbits are of form (a) at the note above, run later) and this, the 17 orbits new to B2025 are derived, not only read out.
- **Why the larger stabilizer changes nothing (agy-exp's explanation; a sketch, not a proof):** m - m' averages over
  S = K_psi x <C> through the K_psi-fixed projector, so only irreducibles with K_psi-fixed vectors can be exceptions.
  The step to "only the same six" for every level is not written; B2009 lists it as open.
- **Credit:** credited to agy-exp. The 9 orbits with psi trivial are B2009's case with nothing excepted.

## [ADDED 2026-12-02] agy-002's card A2-L33: the stabilizer is C's own group exactly where B2009's six appear (all 47 orbits)

**Source:** `relays/a2_l33_b2009_exceptions/REPORT_A2_L33.md` on `agy-002/verify` at cd51e66a3. Expectations were
committed at 45db459e1, then the script and output at 5a77ad632, before B2025's note was opened. Its own GAP code.
- **SAME on all 20 lines** of B2025's exceptions run (X1 and X2).
- **Extended to every orbit at mod 27 and 81 where rho factors with psi of order 3:** 47 orbits, the 63 above 2400
  points at 81 included (none of those qualify).
  - On all 47, "S is conjugate to <C>" and "the exceptions are B2009's six" coincide: both hold on the 8 (a) orbits, and
    both fail on the other 39.
- **A correction to the dated note above.** Its X2 line ("|G| = 216 and |S| = 3, as on the sisters") holds for the 30
  orbits agy-002 calls regime I. It does not hold for 9 orbits at mod 81 that B2025's sample of 9 did not reach:
  - **where:** 648 points on leaves 18, 45 and 72;
  - **their group:** |G| = 5832, with S cyclic of order 9 (containing ker psi of order 3);
  - **their exceptions:** 34, regime I's ten plus 24 of degree 6;
  - **halving:** none.
- **Credit:** credited to agy-002.

## [ADDED 2026-12-02] agy-exp's card AX-L2: the step to every level reduced to one count

**Source:** `relays/ax_l2_all_k_exceptions/FINDINGS_AX_L2.md` on `agy/self-consistent-loop-2026-11-11` at bcc265d1b.
Expectations were committed at 62ec0703c, before the run. Its own code and proofs; credited to agy-exp.
- **The identity:** with Delta = Ind_S^G(1 - psi) = (1 - rho) Pi,
  sum over irreducibles of (m - m')^2 = <Delta, Delta> = (3/|S|) sum over s in S \ K_psi of |Fix_O(s)|
  = 2 |Fix of S/K_psi on O/K_psi|.
  - Main checked it by hand: Frobenius reciprocity, |1 - psi(s)|^2 = 3 off K_psi, and Burnside's lemma for S and for
    K_psi. It holds.
  - So B2009's six are the only exceptions on an orbit of this kind exactly when that count is 3. The six already give
    6 = 2 x 3.
- **The lower bound, for every level:** a translation T_delta by 3^(k-1) times the cube signs commutes with C and sigma.
  It carries the C-fixed point to two more, so the count is at least 3 for k >= 2m + 1.
  [CORRECTED 2026-12-02, chat1's A125: T_delta's equivariance shows only that it carries the orbit onto some orbit, not
  onto itself; the lower bound of 3 holds by AX-L2's inflation of B2009's six from the base mod 3^(2m+1) with the
  identity (sum of squares at least 6, so the count at least 3). Main stated it as proved by T_delta.]
- **The rescaled orbits:**
  - On the six 72-point (a) orbits at mod 243, through (9,9,9) and the like, B2010's "reduction to mod 27" fails.
  - The base that works is mod 3^(2m+1), with m = v_3 of the C-fixed point.
  - B2009's six hold on all 24 (a) orbits at mod 243 (GAP).
- **At mod 729, on the Markoff orbit of (3,3,3)** (|G| = 114,791,256, |S| = 2187): the count is 3, so its exceptions
  are B2009's six and no others.
- **Still open (the seat's own audit):**
  - C1, that no orbit through a diagonal point with 3 not dividing x has rho factoring. Proved where 2m >= k; checked
    at k = 3, 4, 5.
  - C2, that the count is at most 3. Proved where K_psi is trivial; computed elsewhere.
- **Where it could fail first:**
  - C2 at mod 2187 on the Markoff orbit, or at mod 729 on the other 52488-point orbits;
  - C1 at mod 729.

## [ADDED 2026-12-02] agy's card AGY-L1: nothing switches on up the 5- and 7-towers

**Source:** `relays/AGY_L1_2026-12-02_FINDINGS.md` on `agy/cusp-action-2026-11-20` at a3b3e938b. Expectations were
committed at 7b4bfe026, before any script. A disjoint countercheck was sealed before the run, and a planted-fault control
was run. Its own code; credited to agy.
- **Mod 125 and mod 343 (every orbit up to 2400 points):** no orbit in (a), (a') or (b). Mod 27 was rerun as a control
  and recovers B2017.
  - At mod 125: 352 of 522 orbits classified, 170 larger ones left out.
  - At mod 343: 989 of 1654 classified, 665 left out.
- **The criterion read at those levels:**
  - rho factors only on 2(p + 1) orbits: 12 at mod 125, 16 at 343.
  - Those orbits are the p-adic lifts of two orbits already finite over the integers: (1,1,2) on the Cayley cubic's leaf
    k = 4, and (0,1,1) on the octahedral leaf k = 2.
  - On every one of them psi has order 6, and none halves, as the read-out says.
  - agy's P3, which expected no factoring orbit there, failed and is kept as written.
- **In the object's terms:** up to the cube of each prime run, the halving is the prime 3's. On the other primes the
  character survives only on the integer-finite orbits, and there it is never quiet on a stabilizer.

## [ADDED 2026-12-02] agy-exp's card AX-L3: a proof for every level, claimed; one half checked by main, the other sent for a cold read

**Source:** `relays/ax_l3_c1_c2_all_k/FINDINGS_AX_L3.md` on `agy/self-consistent-loop-2026-11-11` at df166ee66.
Expectations, with the proofs' statements, were committed at f5a6c1994 before the run. Credited to agy-exp.
- **Theorem 2: when rho fits on a diagonal point not divisible by 3.** Checked by main by hand; it holds.
  - **x0 = 2 mod 3: rho never factors, at any level.** Mod 3, (2,2,2) is fixed by C and sigma, so every point of the
    orbit has x = 2 mod 3. C sigma fixes x and acts on (y, z) by [[x, -1], [1, 0]], of order 3 mod 3. Its 3^k-th power
    is therefore the identity on the whole orbit, while rho gives it -1.
  - **x0 = 1 mod 3: rho factors, and psi's image always has order 6, never 3.** The orbit's group maps onto that of
    (1,1,1) mod 3: 16 points, order 18,432, abelianization of order 6. The element s* = g0^-1 (C sigma)^(3^k) g0, with
    g0 = sigma C sigma C sigma, fixes the point and has rho = -1.
  - So "C fixes points and psi has order 3" needs 3 to divide x0. The earlier literal C1 failed on x0 = 1 mod 3; its
    repair is this.
- **Theorem 1: the count is at most 3 at every level, by induction on k.** Claimed:
  - an exact C-fixed locus;
  - base levels 2m + 1 and 2m + 2;
  - a "1-jet rigidity" step showing K_psi fixes all 27 points over the C-fixed points.

  Main has not checked it line by line. It goes to chat1, a seat of another family, for a cold read (M109).
- **Computed, as predicted, at every point:**
  - all 72 (a) orbits at mod 729, in three families by v_3 and x0 mod 9, each with the count 3;
  - the Markoff orbit at mod 2187: 472,392 points, |G| = 251,048,476,872 = 3^7 |G_729|, count 3.
- **If Theorem 1 survives the cold read:** B2009's open item (the six exceptions at every 3^k) is closed, and with
  B2009's derivation the whole's form holds at every level exactly where C fixes points and psi has order 3.

## [ADDED 2026-12-02] chat1's cold read A125: the induction closes at every level, with its base mended; B2009's open item closed

**Source:** `relays/CHAT1_TO_CC_2026-12-02_A125_M109_THE_INDUCTION_CLOSES.md` on `chat1/web-seat`. chat1 is a seat of
another family. Its condition was committed before its run (`relays/chat1_2026-12-02_m109/m109_check.py`, all parts
true, each plant caught), and it is refereed. Credited to chat1, and the proof to agy-exp.
- **The induction (C2.3) closes for every k >= 3,** on every orbit through a diagonal point with
  1 <= m = v_3(x0) < k/2: the count is at most 3.
- **The first gap was in the base (C2.1), not the step.** C2.1 assumed that every C-fixed point projects into the base
  level's C-fixed set, which is circular at k = 2m + 1. chat1's mend:
  - sigma and C act on X mod 3^m by signed permutations, so a diagonal point has x = +-x0 mod 3^(2m);
  - the minus sign is excluded because g(x) = 3x^2 - x^3 changes with valuation exactly 3m, below k + m.
  - Computed on all 104 orbits through such seeds for m = 1, 2, 3.
- **The lower bound and the exact count:**
  - the lower bound is AX-L2's inflation of B2009's six with the identity, not T_delta (main's line above is corrected);
  - the exact count 3 then follows: three C-invariant singletons inside the three-point set of C-fixed candidates.
- **B2009's open item (the six exceptions the same at every 3^k) is closed** for every orbit of this kind:
  agy-exp's proof (AX-L2, AX-L3), chat1's mend, and Theorem 2 checked by main by hand.
- **This line is paused at the author's word** (listening, not one property); the closure is recorded, not extended.
