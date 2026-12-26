# B2110 — A push that stays

**Verdict: PROVED** for closed evenly curved surfaces, to first order, in three lines from B2109; **found blind by agy-exp,** by hand and before any run (M145, row 2399), the same on every point. *What it is like in books is a reading* (section 4). Data-free. No history is picked.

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

*Proof.* Let the sizes be the lengths and e times the integral of u along the way. By theorem 1 of B2109 those who meet it give back the potential w of u, Laplace(w) = 2 u; so u = w + P, and (Laplace - 2) u = Laplace(P). *One solution, for every P.* And the lengths in a metric that is stretched by 1 + e u at every place belong to the curving - 1 - e (Laplace - 2) u. QED

`verification/push.py` has it by numbers for a push that is nought from a distance of 1.5 on:

| at the distance | 0.5 | 1.0 | 1.4 | **1.6** | **2.0** | **3.0** |
|---|---|---|---|---|---|---|
| the push has a source of | 3.3262 | - 1.5162 | - 0.2891 | **0** | **0** | **0** |
| the curving is off by | 3.3262 | - 1.5162 | - 0.2891 | **0** | **0** | **0** |
| *and yet the sizes there are off by* | 0.3878 | - 0.0131 | - 0.0478 | *- 0.0320* | *- 0.0142* | *- 0.0019* |

A way that never comes near the push has another size, since those who meet it have gone through it; counted by who meets whom and added to the push the sizes come out the same to five digits.

> **The rule speaks of whole ways, and of all the others, and of no place. The sizes that come of it change everywhere. And how the surface is curved changes just where the push has a source, and nowhere else.**

*Two things that undo each other:* what the crowd gives back spreads over the whole surface, and how lengths make a curving takes just that away again. *(They share a factor, Laplace - 2, and must: both are blind to a change of the surface's shape.)*

**A lump.** Let P be the potential of a lump at one place, - Laplace(P) = M there and nothing elsewhere, less the mean. Then the surface has the tip of a cone at the lump, with an angle of e M missing, and is curved evenly everywhere else (agy-exp: at the distance R a circle round it has the length (2 pi - e M) sinh R).

**How much of a push goes through:** L/(L + 2) of a wave with the eigenvalue L. What changes fast from place to place goes through nearly whole; what changes slowly is held back, down to one ninth of the slowest that goes into the hole of the surface of all shapes. *The crowd shields.*

**A push along a bending** (it has to hang on the direction) has no answer near by. It comes back whole at each step and adds up, until the surface has a shape on which it no longer leans that way, or has none and runs to the end where a way shrinks to a point (agy-exp). *Only what cannot be bent can carry any push.*

## 3. And in a space

*By main alone; nobody has gone through it.* In a space two ways do not meet; a way meets a surface. Let the area of a flat closed surface be how often it is met by all ways, each counting by e to the minus its size. A way through x meets it with the chance 1 - tanh r, r the distance, and that is harmonic too (`verification/chance.py`, by sending ways out). So if the sizes of the ways are off by the sum of u along them, the area is off by the sum of w over it, with Laplace(w) = 4 u: *again a potential whose source is the disturbance, and close to a lump it falls off like one over the distance.*

## 4. What main hears in it

*This is a reading.*

1. **Where does it come from that what happens at a place hangs on what is at that place?** Here it is not put in. What is put in speaks of wholes only, and the law from place to place comes out.
2. *In books this is the law of weight for a world with two directions of space:* the curving at a place is what is there, a point that weighs something makes a cone, and all else stays even (section *Seen first*). That is what the theorem says, if one calls the source of the push a weight. **But that name is put in,** and a push may always be said to be the potential of something. What is not put in is that nothing else is needed.
3. *What nobody pushes is even.* B2107 had that the crowd makes a surface even. Here is the other half: where it is not even, somebody pushes there.

## What stands against it

1. First order, closed surfaces, a push that hangs on the place alone.
2. *It is a corollary of B2109,* and rests on what that rests on; both that have gone through it had the same books in their heads. Nobody hostile has read it.
3. The surface comes in with what a meeting is (sm2, M60). What comes out is how it is curved.
4. **Two directions are special:** there ways meet ways, and the rule closes upon itself. In a space it does not, since there are far too many closed surfaces for e to the minus the area to tame them (their number grows faster; Kahn and Markovic, from memory). So this is no way to the law of weight in the world that we live in.
5. No time is in it.

## Not claimed

That this is gravity, or explains it; that anything in nature is pushed in this way.
