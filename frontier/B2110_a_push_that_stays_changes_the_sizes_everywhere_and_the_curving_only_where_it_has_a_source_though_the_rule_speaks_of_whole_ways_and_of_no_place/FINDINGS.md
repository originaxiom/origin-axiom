# B2110 — A push that stays

**Verdict: PROVED** for closed evenly curved surfaces, to first order, in three lines from B2109; **found blind by agy-exp,** by hand and before any run (M145, row 2399), the same on every point. *What it is like in books is a reading* (section 4). **Read hostilely by the SM seat (M127, row 2408): the theorem stands, and it has a better form, which is that seat's (section 2, at the end); the reading is narrower now.** Data-free. No history is picked.

*Why it was asked.* B2109 strikes the sizes that agree with themselves, and listens to what comes back. **And if one does not strike, but leans on them?** Every ring gets, beside how often it is met, a small push that stays.

## Seen first

- **Swept** (2026-12-26): `VERDICT topic-sweep /push that stays|law from place to place|locality|conical (point|deficit)|deficit angle/: 4 of 1850 arcs on main match (OPEN 1, PROVED 3); 2 register rows match (QUEUED 2)`; `VERDICT topic-sweep /two directions of space|gravity in (a|the) plane|2\+1.?(dimensional)? gravity|Deser/: 9 of 1850 arcs on main match (NEGATIVE 3, OPEN 1, PROVED 5); 0 register rows match (none)`, the gravity line of the summer (B915 to B927) and what stands round it, on another question; none on sizes that are made by meeting.
- **Literature** (searched on the web, 2026-12-26): that in a world with two directions of space a weight at a point makes a cone and leaves all else flat, the angle that is missing going with the weight (Staruszkiewicz 1963; Deser, Jackiw and 't Hooft), and that it is so where all else is evenly curved the one way as well (Deser and Jackiw): all this in the introduction of arXiv:hep-th/0206085, read. That the first-order equations of Einstein, in a space that is curved like this one, are the same as a wave equation for how much its parts share (Czech, Lamprou, McCandlish, Mosk and Sully, arXiv:1608.06282, its abstract); there too lengths are counted by the ways that cross. *The theorem in this form was not found; it follows from known things in three lines.*
- *Disclosed:* main wrote the answer down by hand and under seal before any run (`verification/sealed/WHAT_A_PUSH_DOES.md`, SHA-256 4bd2d861f8f5efef0f61c744c6223fa073d8b06ce40ab97ce4998c77f4368b82).

## 1. The question

A closed surface, curved by -1 everywhere. Every ring c gets as its size how often it is met by all the others, each counting by e to the minus its size, *and besides* e times the integral along c of a function P of the place, with mean nought. Which sizes agree with themselves now, and on which surface are they the lengths?

## 2. The answer

**Theorem.** *To first order they are the lengths on a surface whose curving at the place x is*

> **K(x) = - 1 - e Laplace(P)(x).**

*Proof.* Let the sizes be the lengths and e times the integral of u along the way. By theorem 1 of B2109 those who meet it give back the potential w of u, Laplace(w) = 2 u; so u = w + P, and (Laplace - 2) u = Laplace(P). *One solution for every P, up to a change of the surface's shape, which can always be added (Review 102).* And the lengths in a metric that is stretched by 1 + e u at every place belong to the curving - 1 - e (Laplace - 2) u. QED

`verification/push.py` has it by numbers for a push that is nought from a distance of 1.5 on:

| at the distance | 0.5 | 1.0 | 1.4 | **1.6** | **2.0** | **3.0** |
|---|---|---|---|---|---|---|
| the push has a source of | 3.3262 | - 1.5162 | - 0.2891 | **0** | **0** | **0** |
| the curving is off by | 3.3262 | - 1.5162 | - 0.2891 | **0** | **0** | **0** |
| *and yet the sizes there are off by* | 0.3878 | - 0.0131 | - 0.0478 | *- 0.0320* | *- 0.0142* | *- 0.0019* |

A way that never comes near the push has another size, since those who meet it have gone through it; with the chance to be met (B2109) added up over the push, and the push itself, the sizes come out the same to within two in a hundred thousand. *(By that formula and not by counting rings; and the two rows on the source and the curving say one thing twice, since the program solves for the one with the other. Review 102.)*

> **The rule speaks of whole ways, and of all the others, and of no place. The sizes that come of it change everywhere. And how the surface is curved changes just where the push has a source, and nowhere else.**

*Two things that undo each other:* what the crowd gives back spreads over the whole surface, and how lengths make a curving takes just that away again. *(They share a factor, Laplace - 2, and must: both are blind to a change of the surface's shape.)*

**A lump.** Let P be the potential of a lump at one place, - Laplace(P) = M there and nothing elsewhere, less the mean. Then the surface has the tip of a cone at the lump, with an angle of e M missing, and is curved evenly everywhere else (agy-exp: at the distance R a circle round it has the length (2 pi - e M) sinh R, in the plane that is curved by minus one everywhere else; on a closed surface the mean comes off beside it). *It is a picture, and lies outside the theorem, which asks for a smooth push and a small one: at the very tip the curving is above nought, however small e is (Review 102).*

**How much of a push goes through:** L/(L + 2) of a wave with the eigenvalue L. What changes fast from place to place goes through nearly whole; what changes slowly is held back, down to one ninth of the slowest that goes into the hole of the surface of all shapes. *The crowd shields.*

**A better form** *(the SM seat, M127; main has tried it by numbers).* Put the push into the counting and not onto the size: let a ring count by e to the minus its size, and by a little more for every place that it passes, e times the sum of p along it. Then

> **K(x) = - 1 + 2 e p(x).**

*Proof.* What comes back is w with Laplace(w) = 2 (u - p), and the size is just that, u = w. So (Laplace - 2) u = - 2 p. QED *No potential, no source, no mean to be taken off:* what is there is what the surface is curved by, and it may have any sum. The form above is the same with p = - Laplace(P)/2, and that is why its sources add up to nothing.

**And why just at the place?** *Because of a line that is true on every surface.* How fast neighbouring ways part, U, changes along a way by U' = - K - U x U. Count each ring not by its length but by how much its neighbours part in one round; then every surface that is curved the one way agrees with itself, even or not (known: Bowen, Ruelle and Bonahon together; from the SM seat's memory). So a push in the counting is what the length has over the parting, and the law from place to place is this line. *It is geometry's own.* A rule that gave back anything else than - 2/L would smear it out. And beyond first order it does not hold: the line has U x U in it, so that two places on one way feel each other.

**A push along a bending** (it has to hang on the direction) has no answer near by. It comes back whole at each step and adds up, until the surface has a shape on which it no longer leans that way, or has none and runs to the end where a way shrinks to a point (agy-exp). *Only what cannot be bent can carry any push.*

## 3. And in a space

*By main alone; nobody has gone through it.* In a space two ways do not meet; a way meets a surface. Let the area of a flat closed surface be how often it is met by all ways, each counting by e to the minus its size. A way through x meets it with the chance 1 - tanh r, r the distance, and that is harmonic too (`verification/chance.py`, by sending ways out). So if the sizes of the ways are off by the sum of u along them, the area is off by the sum of w over it, with Laplace(w) = 4 u: *again a potential whose source is the disturbance, and close to a lump it falls off like one over the distance.* *(The SM seat has it too, and says that it does not matter: it is half of a rule, since nothing gives the ways their sizes back, and it would be so for anything that goes out evenly in three directions.)*

## 4. What main hears in it

*This is a reading.*

1. **Where does it come from that what happens at a place hangs on what is at that place?** *The rule names no place; the push does,* for it is given place by place. That the answer is at the same place, and nowhere else, comes out, and it is not so for every rule.
2. *In books this is the law of weight for a world with two directions of space:* the curving at a place is what is there, a point that weighs something makes a cone, and all else stays even (section *Seen first*). That is what the theorem says, if one calls the source of the push a weight. **But that name is put in.** In books it is exact there and not only to first order, and it is one line of six: it says nothing of how time goes, nor what happens next, and two weights do not stay where they are. *What must not be said is that weight has come out of counting* (the SM seat). What has come out is the line by which every surface ties its curving to how fast neighbouring ways part.
3. *What nobody pushes is even.* That is B2107 said backwards, and holds for any such rule. **The word that is new is *there*.**

## What stands against it

1. First order, closed surfaces, a push that hangs on the place alone.
2. *It is a corollary of B2109,* and rests on what that rests on; both that have found it had the same books in their heads. The SM seat has read it hostilely (M127).
3. The surface comes in with what a meeting is (sm2, M60). What comes out is how it is curved.
4. **Two directions are special:** there ways meet ways, and the rule closes upon itself. In a space it does not, since there are far too many closed surfaces for e to the minus the area to tame them (their number grows faster; Kahn and Markovic, from memory). *Area times its logarithm can,* and counted so the even space is singled out in books (Calegari, Marques and Neves; the SM seat, from a survey): so for this reason alone the door is not shut. So this is no way to the law of weight in the world that we live in.
5. No time is in it.

## Not claimed

That this is gravity, or explains it; that anything in nature is pushed in this way.
