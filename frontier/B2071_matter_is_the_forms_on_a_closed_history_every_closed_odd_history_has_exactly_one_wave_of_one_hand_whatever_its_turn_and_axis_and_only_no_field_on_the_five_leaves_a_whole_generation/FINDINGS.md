# B2071 — Matter is the forms on a closed history: then every closed odd history, whatever its turn and whatever its axis, has exactly one wave of one hand; of all fields that can run along the five only none leaves anything charged without an anomaly, and with it one whole generation; and the undisturbed state and two signs need not be put in

**Verdict: PROVED** for its statements, given the premise (exact; by hand and by computation; data-free). Main, 2026-12-25; sealed at 02:49 that night (SHA-256 32ce175a5637b95f72bea2c5d5da279ca5fbb6864842ae32c4a71465d63e881b, `verification/sealed/`), then asked blind of agy-exp (M105, harvest row 2222), **which finds the same on every point,** with its expectations first, a better proof of section 2 that is given here, and a better list of what the premise hides (section 5). **Read hostilely by agy-002** (M134, harvest row 2224), its expectations first: the one wave, the proof and the net numbers of section 4 stand; *the count was one too low and is fourteen,* and section 2 said too much in one place. A premise of section 2 that nobody had said, matter in one version, was found by main an hour after the landing. The SM seat had said it the same night for the flat histories: "matter is a field of forms on the history's space" (harvest row 2206). The question of P-913. A weave
result: every closed run with an odd number of swaps, none picked. **0 of 19.**

## The question

B2064 begins with matter as a wave with spin that carries the undisturbed state, and arrives at a theorem: its waves are the forms on the closed space, and the hand is an Euler number. To begin there it puts in four things (the spin, the state, and two signs), and B2065 one more, that the axis is the least. **What if one begins at the other end, and says at once that matter is the forms?**

## What is put in

- A closed history is read as a space, with special points (B2064, row 2). *The axis may have any order, or there may be none.*
- **Matter is the forms on that space, and a wave's hand in four dimensions is the parity of its degree:** left-handed on forms of even degree, right-handed on odd. The operator is d + d*, beside four dimensions with the product operator.
- For section 2: matter has the even half of the exterior algebra of the five for its index, SU(5) is gauged, and what stands has to be free of anomalies.
- *For section 2, and not said at first:* the field is along the run only, with nothing on the two records; matter is there in one version, with no phase of its own along the run; and, from an axis of order five on, something charged stands (M134; main).
- *Not put in:* a spin on the history's space, the undisturbed state, a lift of the moves. (The least axis stood here too. It was traded, section 3.)

Forms can be spoken of on a space that has no sense of left and right, and need no choice there. That is why nothing about lifts is left to say. (A function and its differences, and the differences taken two and three at a time: a form is no more than that.)

## Seen first

- **Swept** (2026-12-25): `VERDICT topic-sweep /K(ä|a)hler.{0,12}(Dirac|equation|fermion)|geometric fermion/: 0 of 1811 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /de Rham.{0,60}(matter|generation|hand)|parity of (the|its) degree/: 0 of 1811 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /matter is (a field of |the )?forms|forms on the (closed|run)/: 1 of 1811 arcs on main match (PROVED 1); 1 register rows match (QUEUED 1)` (B2064, and P-913 itself).
- **B2064,** theorem 4, and section 6, row 3, where "a field of forms on the run's space" stands beside the state, if the state's SU(2) may relax. **B2067,** section 2, the one wave with any phase that a run keeps.
- **Literature** (from memory): fields of forms as fermions are Kähler's equation (1962), and were thought of as a source of generations in four dimensions (Banks, Dothan and Horn, 1982: four of them); that the index of d + d* by the parity of the degree is the Euler number is the first example of the index theorem; a twist that turns spinors into forms is how gauge theories are put on curved three-spaces. One search, 2026-12-25, extracts only: that with this parity for the hand the difference of the zero modes is the Euler number is worked out for even-dimensional spaces (Catterall and others, arXiv:1806.07845); nothing was found on spaces without a sense, with special points, or with the hand of four further dimensions tied to the degree.

## 1. Exactly one wave

**On the closed space of every run with an odd number of swaps, with an axis of any order or none, the constant is the only harmonic form.** (The swap alone, a run of trace 0, has a pair of both hands beside it; its net number is one as well.) *Proof.* A closed one-form is told by its steps along the two records, and H has to keep them; det(H - 1) = -t, and t is not 0. A two-form is, by duality, a one-form that also hears the sense of the space, and then H has to turn the steps round: det(H + 1) = t. A three-form would be a constant that hears the sense, and T turns it. So the cohomology is (1, 0, 0, 0). QED (`verification/one_wave_every_run.py`: 123 cases,
with every phase a run keeps and T acting as 1, and each has one wave of the same hand.)

**So one hand, once, always.** B2063 and B2064 had this with conditions: not on runs that turn the cube by a half, not with every axis, and with a phase that had to be the quarter. Here there are none. Closed along l, or on a run with an even number of swaps, there are as many waves of one hand as of the other.

## 2. Nothing can run along the five, for any axis

A field T of SU(5) along the run goes over the closing if T^(2n) = 1. A state on which T acts by the number z has one wave of the one hand if z = 1, of the other if z = -1, and no net hand otherwise.

**Theorem. For every order of the axis the matter is free of anomalies only if T = 1, and then one whole generation of one hand stands, or if nothing charged stands at all.** *Proof (agy-exp's, two lines).* Let the five-bar have the hands a_i and the ten the hands b_ij, each 1, -1 or 0. The four charges x_i, with sum 0, always stay gauged. In the cube of the anomaly the product x_1 x_2 x_3 comes only with a_5 and b_45, and its coefficient is 6 (a_5 - b_45). So they are equal, and by symmetry all fifteen hands are. If all are 1, every z_i is 1. All -1 cannot be, since -1 times -1 is 1. If
all are 0 nothing charged stands. QED (`verification/two_lines.py`. Main had gone through all 15504 types, `verification/no_field_any_axis.py`, to the same end.)

| order of the axis | fields that close | something charged and no anomaly | nothing charged |
|---|---|---|---|
| none | 3 | **1, no field** | 0 |
| 2 | 14 | **1, no field** | 0 |
| 3 | 42 | **1, no field** | 0 |
| 4 | 99 | **1, no field** | 0 |
| 5 | 201 | **1, no field** | 12 |
| 6 | 364 | **1, no field** | 10 |
| 7 | 612 | **1, no field** | 66 |

*The family of this selection:* a finite classification with a test of membership; the test is freedom from anomalies, which a gauged group asks for. B2065 needed the least axis here, since with the flat state a second field appears at three times that axis. With forms it does not. *But from order five on there are fields with nothing charged standing, for every axis (agy-exp); to leave them out one has to say that something charged stands. With no axis, or one of order two, three or four, nothing has to be said.*

*Limits (M134).* The algebra goes through for every T, and this page had drawn from that that the theorem holds "even for a T that closes at none"; such a T has no closed space to live on. The field is along the run only: the six fields of B2066 that do not commute are not in it. Where nothing charged stands the neutral state still does. *And matter is in one version* (main's own): what can run along the five if it may stand in several is answered in B2074 (P-914).

## 3. What it replaces, and what is left

| row of B2064's table | choices there (B2065: sixteen) | here | why |
|---|---|---|---|
| 1, the tick is an act | 1 | 1 | |
| 2, the closed space | 3 | **2** | a space, special points; the axis does not matter |
| 3, spin, state, two signs | 4 | **2** | matter is the forms; one half of them, the hand by the parity, and not both |
| 4, four more dimensions | 1, and the number four | the same | *the four comes with the five: B2075* |
| 5, one copy and not two | 1 | 1 | the even half of the exterior algebra |
| 6, the five | 3 | 3 | the index is the run's own level; its group is gauged; the exterior algebra |
| 7, the field on the five is still | 0 | **1** | section 2, for every axis, once it is said that something charged stands |
| 8, the split | 2 | 2 | |
| 9, three copies | 1, and the number three | the same | |

**Fourteen, and the numbers four and three.** *(Later the same day, B2075: the four comes with the five, if nothing else is there. Fourteen, and the number three. And that evening, B2083: "one half of them, the hand by the parity" need not be put in, if matter has its spin in all directions and the history's own beside it.)* *This said thirteen. The least axis had gone out and "something charged stands" had come in; section 5 said so and the table did not count it (agy-002, M134). A trade is not a saving, and it is the second time (B2065).* What is saved is two, both in row 3. (The sealed note said twelve; agy-exp comes to thirteen by counting "forms, the hand by the parity" as one and leaving the axis among the choices. Whoever also charges that the four dimensions have a spin and the three have forms comes to fifteen, M134; so does whoever charges that matter is there in one version, with no phase of its own, agy-exp, M107.)

*In one sentence, the SM seat's:* matter is one field, all of one hand, in the even half of the exterior algebra of the history's three directions and its five places together. It is the same field, and saves nothing by a strict count (M139; B2075, section 5).

## 4. What it changes elsewhere

- **The undisturbed state is no longer a premise.** On the two flat closed histories (B2068) the space's own spin is that state as it stands, so nothing is lost there; on every other it is the same up to a change of connection (B2064, theorem 3).
- **B2067's three goes.** The flat state takes up a sign, forms on a curved space do not: the versions with T acting as 1 are then all t, six on trace six.
- **A direction gives three, or one, everywhere.** If matter carried a direction of the space as well, the net number would be -3 on every closed odd history without an axis, and -1 with one (`verification/a_direction.py`). Before, three was tied to runs that leave the cube unturned (P-904). Nothing says that matter carries one. *(The rule for every kind of field, and what this would do to the number three, is B2076.)* *It is the net number: on a curved space a direction is not flat, so there are no closed forms to count, and pairs of both hands may stand beside the three (M134). And a direction has no law of its own unless it may use the history's own lengths (B2072, A163).*
- **P-906 is asked again in other words:** not whether the moves force a wave with spin, but whether they force forms.
- **Conditions fall away.** B2063 and B2064 need the quarter, and leave out the runs that turn the cube by a half. Nothing here does.

## 5. What it hides (most of it agy-exp's)

1. *Spin is not gone.* It is still in the four dimensions, inside row 4. Were they forms too, there would be four kinds of matter and not one, and on a curved space-time no spin at all.
2. *The doublet is not gone either.* Locally a spinor times a doublet is the forms of even degree. To say "forms" is to tie the doublet to the space's own directions for good. That takes away the lifts, the signs and the sense of the space; it does not explain why matter should be so.
3. *The whole hand sits at the two special points.* A closed three-space without them has the Euler number 0. So row 2, that special points are allowed, carries everything, and the forms have to be told how to behave there (as on the space's own covers).
4. *It is blind.* The wave is the constant. It is there on every odd history and with every axis, and so it cannot help to choose one.
5. From order five on, "something charged stands" is a premise (section 2), and is counted now.
6. Why forms, and not functions alone, or spinors? A first-order operator needs more than functions. That is a reason and not a proof (P-906). *(B2072 was to give a better one and does not: M136, A163.)*

**With the split on the fibre the page still holds,** and agy-exp had expected that it would not: a sign that the run keeps moves the weak doublets from the constant to a two-form that sees the loop round both records, and they keep one wave of the same hand (26 of 26 cases; B2067, section 2). So u, d, e and the neutral one are the same everywhere, and Q and L are not.

## Not claimed

- That matter is forms. That a history's space is closed. Any number of nature.
