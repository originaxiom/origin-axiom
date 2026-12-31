# B2141 — The pieces that we had separately, laid side by side: what stands on a step done n times is the one step with every n-th root of one, and the sign that parts the force is the one thing that the step does not keep

**Verdict: PROVED** for sections 1, 2 and 4 (a known lemma, an exact table, and a count by hand; tried on two unlike lists of the flat box, with no length in them); **section 3 was a reading, and its answer has been broken** by sm3 (M125, row 2707; B2142). *Expected before each program* (SHA-256 `335308c52a2393810edc4922ee0b4c836ac362aad0cae0db22eb1b28075395a4` and `bfdbc535c6917a2692f4e76a964c309fef1d1cf6574b76689fbbc64ce97eb628`, in `verification/`). Data-free. **0 of 19.**

## The question

The author's, on 2026-12-30: *one way or another we get all of it, separately. Should we not put it together? Here the riddle hides* (P-1000). So: **is there one place where all the pieces that are solid stand together, or can it be shown that there is none?**

## What is put in

- Two records, add and exchange; closed runs. Matter as the forms, with a direction of the history (lines 9 and 10 of the argument), for section 2.
- *Not put in:* a length; a choice of run. The step that is done n times is add, then exchange.

## Seen first

- **Swept** (2026-12-30): `VERDICT topic-sweep /Shapiro|induced representation|leaves over one|cube root of (one|unity).{0,80}(famil|generation)/: 4 of 1880 arcs on main match (PROVED 4); 1 register rows match (QUEUED 1)`; `VERDICT topic-sweep /(three times|tripled|threefold cover).{0,80}(famil|generation|copies)/: 2 of 1880 arcs on main match (PROVED 2); 3 register rows match (DONE 1, QUEUED 2)`; `VERDICT topic-sweep /(both hands|two hands).{0,80}(double cover|done twice|tick done twice|Gieseking)/: 0 of 1880 arcs on main match (none); 1 register rows match (DONE 1)`.
- **Every piece of what follows was on record, and this is its point:** the ring of the three signs, and that it is broken as soon as one is kept (B1600, B1609, the SM seat: *a global omega and the three are exclusive*); that a sign needs an even trace (B2087); a hand for an odd number of exchanges only (B2053); that on the figure-eight every wave has both hands and on the space of the one step each has one (the builder, P-891); *read three times over, each piece is a whole family* (the SM seat, row 2340, P-942); a ring of three copies (B2061).
- **Literature,** from memory: what stands on a covering is what stands below with every way that the leaves can turn (Shapiro's lemma; for waves in a crystal, Floquet and Bloch).

## 1. Two times three classes, and no more

A run does two things on which the pieces hang: it has an even or an odd number of exchanges, and it leaves all three signs that two records can carry, or exchanges two of them, or sends them round in a ring.

| | one hand | the three alike, as one ring | a sign that can part the force | three kept apart | the shortest that grows |
|---|---|---|---|---|---|
| **odd,** all kept | yes | | yes | yes | trace 4: the step **three times** |
| **odd,** two exchanged | yes | | yes | | trace 2 |
| **odd,** in a ring | yes | yes | | | trace 1: the step **once** |
| **even,** all kept | | | yes | yes | trace 6 |
| **even,** two exchanged | | | yes | | trace 4 |
| **even,** in a ring | | yes | | | trace 3: the step **twice,** the figure-eight |

> **No run has both the ring and a sign.** *By hand:* a sign is kept, or it is moved; where the three go round in a ring none is kept. *(All runs of up to ten letters: `classes_of_runs.py`.)*

## 2. Once, twice, three times

A run done n times lies n times over the run done once, and the step moves the n leaves round. **So what stands on the step done n times is what stands on the one step, taken once with every n-th root of one.** *(The lemma; tried on two unlike lists of the flat box, `step_and_roots.py`.)* *Once is closed flat with an axis of order three, three times with none (B2068).*

| | light ones, with a direction |
|---|---|
| **three times** | three, all of one hand |
| **once,** with 1, with w, with w w (w a third of a turn) | **one each, all of that same hand** |
| once, the turn with a minus | one each, of the other hand *(reckoned at Review 105, B2151)* |

- **Three times:** the three families are one, seen with the three cube roots of one. *Plain, with no direction, it is not so: there only the root 1 has a light one.*
- **Twice:** the roots are plus and minus. The step is odd, so what comes with the minus has the other hand. **That the figure-eight has no hand, and that the one step has one, are one and the same fact:** it holds both hands of the step, and so it is its own mirror picture.
- **The sign that parts the force** is kept by the step done three times and not by the step, which carries it into the next of the three. *Whoever takes one has told the three directions apart,* and the ring is broken into one and two.

## 3. The answer, as far as it goes

> **BROKEN WITHIN THE HOUR, AND FOR THE BETTER (sm3, M125, row 2707; B2142).** *This section takes a sign for the only thing that can part the force.* A ring moves every sign, and it need not move a cube root of one: on the step of this page it keeps no phase at all, but the ring of *add add add exchange* keeps one, and three letters that carry it part the five as three and two. **So on that run, done three times, the three are one thing and the force is parted, with one hand and whole families.** What stands here is said of signs, and of three ticks. *And two words were too short:* one hand asks also that the turn done twice is nothing, and *once* in section 2 is closed with an axis of order three.

**There is one place where the solid pieces stand together, but for one: the step done three times,** and that is the page of the argument. One hand, three, whole families, room for the sign.

**What cannot be there is that the three are alike.** With the sign in place the step is no symmetry any more. ~~*So the pieces exclude each other in just one spot:* **either the three are one thing, or the force is parted.**~~ *(By a sign, yes; see the box.)*

| piece | solid, or put in? |
|---|---|
| one hand for an odd number of exchanges | solid, given that matter is the forms |
| three as one step with three roots | solid, **given that matter has a direction; that is put in** |
| the sign, and that two letters carry it | room for it is solid; **it itself is put in** |
| five letters | put in. *At the step's own level there are five of something* (B1951, B1955, and the SM seat, row 2702), *and that the letters are these is put in. A sign round the figure-eight gives the five and minus on two as numbers; round the whole of it two of the 24 stay, and not the known twelve (the SM seat against itself, row 2703)* |
| the road to the known forces by the group of 24 (E6) | **not solid as a mark:** about one space in three has it (B993). It needs the ring |
| six masses | not solid: fitted (B1798) |

## What speaks against it

1. *It explains neither the direction nor why the step should be done three times.* It says that they are one thing seen in two ways, and not that either has to be.
2. The lemma is true of any run and any number. **Three is in it only because the ring has three signs,** and that is so for two records.
3. That a parting breaks a ring of three into one and two is what every model with such a symmetry has.
4. A closed run at rest beside us is still at its wall (B2134).

## 4. And if none of the three signs is taken, but all three with the step?

Then the three would be alike again, and the force parted at each. *By hand:* let every letter carry one of the four signs of two records, plus everywhere included, so that each of the three real ones is minus on just two letters. **There is one way:** one letter for each of the three, and two that carry none. The step moves the three letters round in a ring.

> **What is left of the force of 24 is then the weak part of the two letters and one charge, four in all. The strong force is gone.** *(Six without the step.)* So this is not the way, either.

*Looked at as hard as a yes:* it is said of signs that are the same at every place and of letters that carry one each. A force that is parted differently at different places was not asked.
