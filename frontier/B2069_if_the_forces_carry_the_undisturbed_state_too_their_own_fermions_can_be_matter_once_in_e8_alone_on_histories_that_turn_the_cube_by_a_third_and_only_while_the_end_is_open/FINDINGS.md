# B2069 — If the forces carry the undisturbed state as well, their own fermions can be matter, once: in E8 alone, on histories that turn the cube by a third, as one whole 27, for a phase in an open range; and only while the history's end is open

**Verdict: PROVED** for the case that passes, and that it cannot close (by hand, exact); *that nothing else passes is the builder's exhaustive computation, blind, with proofs for the classical groups and for half turns; main had only sampled it.* Data-free. Main, sealed 2026-12-24 at 22:33 (SHA-256 242056a6c91461d43bf75507b74ac03a0171b0eac1d5647bfadc61eb1d6df422, `verification/sealed/STEPPING_BACK.md`, item 5); the builder, blind, by hand and before any code at 77821adb3 and in full at 78745bbd7
(M157, harvest row 2209). Read hostilely by agy-002 (M132, harvest row 2221), its expectations first and by its own code: the case is right, it does not close, and proof, computation and view are kept apart. **The question of P-905. Nothing is built on it, and the author sees it first (P-893).** A weave result: all runs with an odd number of swaps, all simple groups. **0 of 19.**

## The question

B2059 asked whether the forces' own fermions could be matter, with the undisturbed state in the *space's* internal rotations, and proved that they cannot, for any group. It had put in without saying so that the gauge group is trivial along the two records. What if the forces carry the same state, through some SU(2) inside their own group? *(E8 is here as an answer to a question put to every simple group, and not as a place to start from.)*

## What is put in

- B2059's setting: the seven-dimensional gauge multiplet on the space of a run, the undisturbed state in its internal SU(2), an open end (P-902).
- New: the same state in the gauge group, through any SU(2) of it; T acts by that SU(2)'s turn times anything that commutes with it.
- Asked: matter of one hand, free of anomalies for everything that is still gauged.

## Seen first

- **Swept** (2026-12-25): `VERDICT topic-sweep /(gauge multiplet|gaugino|forces. own).{0,80}(matter|27|E_?8)/: 1 of 1808 arcs on main match (NEGATIVE 1); 1 register rows match (QUEUED 1)` (B2059, and P-905 itself); `VERDICT topic-sweep /standard embedding|spin connection.{0,40}gauge/: 2 of 1808 arcs on main match (PROVED 2); 0 register rows match (none)`; `VERDICT topic-sweep /\bE_?8\b.{0,80}(27|commutant|gauge multiplet|one-handed)/`: B1275, B1138, B1150 and others, all with E8 put in from the start and three families from its SU(3).
- **Literature:** a gauge field set equal to the space's own directions, E8 broken to E6 and the 27 as a family, is string theory's standard embedding (Candelas, Horowitz, Strominger and Witten, 1985; from memory). What is here is that asking every simple group on these spaces leaves that one case.

## 1. The case that passes

E8 falls under the SU(2) that sits in SU(3) as its triplet and under E6 into (78, spin 0), (27, spin 1) and its conjugate, and (1, spins 1 and 2). On a run that turns the cube by a third the net hand of a triplet at the phase y is minus the sign of sin 2 pi (3 y): *the three axes in a ring count three times the angle.* The 78 has waves only for phases between 1/6 and 1/3 and in the mirror range.

Let T leave Spin(10) x U(1) of E6, with the phase x on the 16 of the 27, -2x on its 10 and 4x on its 1; the 78's 16 has -3x. With y = 3x: the 27 has one hand all through if sin 2 pi y, -sin 4 pi y and sin 8 pi y have one sign, that is for y between 1/4 and 3/8; and the 78 is silent if y is not between 1/6 and 1/3. **So 1/3 < 3x < 3/8, or the mirror image** (`verification/by_hand.py`, exact fractions). There one whole 27 = 16 + 10 + 1 of one hand stands, once, and it is free of anomalies: 16 - 20 + 4, 16 - 80 + 64 and, with Spin(10), 2 - 2 are all 0.

## 2. Nothing else (the builder's)

*The family of this selection:* a finite classification with a test of membership. All simple groups, the finitely many SU(2)s of each and the four turns of the cube are put to one test, the one under "Asked"; nothing is selected by a value, a least or a consistency condition that was found afterwards.

| the run turns the cube by | why nothing passes |
|---|---|
| nothing, or a quarter | for all 152 SU(2)s of the five exceptional groups the charges and their cubes are linearly independent, so no choice of hands at all can cancel |
| a half | a proof: the hands come in pairs of both signs |
| a third | independence again for 96 of the 152, or no field; the other 56 gone through one by one; eight of E8's SU(2)s pass, and all eight are section 1's case, with the same fields |
| any, for the classical groups | B2051's theorem; tensoring with the internal doublet changes neither premise |

**A trap** that both met: on a run that leaves the cube unturned the same E8 shows three 27s of one hand, and it looks like three generations. It fails. The two records act there by signs, so two circles of SU(3) are still gauged; the three 27s carry the charges of the three directions, and the cubes add up to 81 a1 a2 a3.

*Limits of this part (M132): simple groups only, and the state brought in through an SU(2). And as the builder says:* T in the connected part of what commutes with the state, for the exceptional groups; the fields come from a numerical construction of the algebras, rounded to integers and 24ths within 1e-5.

## 3. It cannot stand on a closed history

A field goes over a closing along T T with an axis of order n only if its phases are odd multiples of 1/4n (B2064, theorem 1). The forces that are left have the phase 0, and their own fermion then asks 4n/6 to be odd, which it never is (`verification/by_hand.py`). **So on a history that turns the cube by a third the forces' own fermions do not go over the end, whatever the axis.** *And neither does the 27 by itself (M132): its 16 asks that three divide n and that 2n x be a half, and then its 10, with twice the charge, is off by a half.* The case lives with an open end only, and B2064 to B2067 are about closed ones.

## 4. What it costs

A group (E8) and an SU(2) in it; a number from an open range, which nothing fixes: with nothing put in beside the SU(2) no group passes on any run; an open end; and eleven states beside the sixteen, a ten and a one, that are not seen. It gives one generation and not three.

**Main's view:** it is a true answer to a fair question, it is known in another dress, and nothing on the present line asks for it. It is banked and not built on.

## Not claimed

- That E8, or this SU(2), is asked for by anything. That the seven-dimensional theory is sound on every space (A150).
- That the independence of the charges' cubes has a common reason; none is known.
