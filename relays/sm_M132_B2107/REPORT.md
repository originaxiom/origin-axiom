# M132: no other sizes at all? (B2107, section 2) (the SM seat, 2026-12-26, 21:02 UTC)

*What I expected was public at 20:44 UTC (EXPECT.md), before the page was opened. Read: the page, and of the literature the two papers named below, in full text. Program: `only_continuous.py` (3 s).*

**In short.**

1. **It stands.** Each step is right for sizes that are no lengths of any surface. Two steps are quoted from work that has them for lengths only; there is work that has them for all sizes. Two gaps are open in the last line and can be closed; below is the whole proof with both closed.
2. **It needs nothing more than "smooth enough"** (Hoelder), and even less than the page says: two of its assumptions follow from the rule. *With a hole it is the first step that fails, and not the last.*
3. **It is known, word for word, since 1997, and it is in the paper that the page already cites for Katok:** U. Hamenstaedt, *Cocycles, symplectic structures and intersection* (arXiv dg-ga/9710009; Geom. Funct. Anal. 9, 1999, 90-140), Theorem C: "Let M be a closed surface of genus g >= 2. If [mu_l] = [nu_l] for a positive flip invariant Hoelder cohomology class l, then l is the class of the length cocycle of a metric on M of constant curvature." There mu is the crowd at the edge and nu the measure made from the cross ratio; again as Corollary 2.12. **So the page has to give it her name.** Her proof is another one (Katok's inequality, and that lengths come as near as one likes to every size). *The way over Liouville's equation I have not found, in four searches; it is shorter, and it shows more, since it needs no surface to come near to.*

## The steps

| the page | right? | for sizes that are no lengths |
|---|---|---|
| at the edge the crowd is e^D v v | yes | Ledrappier (1995), for any positive Hoelder size. That the closed ways, each counted by e to the minus its size, become this in the limit is Bowen's, and for any such size Parry and Pollicott's; the page does not say that a limit is meant |
| a set of sizes is told by how it adds up over four ends | yes, if it is the same both ways round | *not Otal:* he has it for lengths. Hamenstaedt's introduction and section 2: every such size has a cross ratio of its own, and it is told by its closed ways. It need not make a measure that is positive (her example: one even length less a little of another); under the rule it is, so that does no harm |
| so is a crowd | yes | she needs for it that the crowd between two pieces goes to nothing as the one piece shrinks to a point; for a crowd at the edge it does (her Prop. 2.4 and Lemma 2.5) |
| so the second difference of D is a number times e^D v v | yes | as a rule for boxes. *D has no derivative here, it is only continuous* |
| that is Liouville's equation, and its solutions are the evenly curved surfaces and nothing else | yes, **two gaps** | a solution in little pieces with only a continuous D; and from the pieces to the whole edge, going round once |

## The last line made whole

Measure the edge by v itself, s for x and t for y. The rule for boxes: the mixed difference of D over a box is - k times the integral of e^D over it.

*1. No derivative of D is needed.* Fix t0. D(s,t) - D(s,t0) can be differentiated in s, since the rule gives it as an integral. Let J(s,t) be the integral of exp(D(s,t') - D(s,t0)) over t' from t0 to t, and let sigma grow by e^D(s,t0) ds. Then the rule says d(log dJ/dt)/dsigma = - k J, so d(dJ/dt)/dsigma = - (k/2) d(J J)/dt, and since J is nothing at t0,

> dJ/dsigma = - (k/2) J^2,   so   1/J = (k/2) sigma + g(t),   and   **e^D = (2/k) F'(s) G'(t) / (F(s) - G(t))^2** with F = (k/2) sigma, G = -g.

F and G have continuous slopes, and D need have none (at t0 itself G is the infinite place of the circle of numbers, and another t0 serves there). *(The program does it with two lines that have a slope nowhere: the rule holds on 337 boxes to 2e-7, and so does the crowd between two pieces of the edge against the cross ratio of F and G. With one place a tenth larger, or with another power of the size for the crowd, it fails.)*

*2. Once round.* F is fixed by D up to a Moebius map of F and G together. D is the same with x and y exchanged, so on every piece of the edge F and G are the same up to such a map. Now hold s and let t go once round, from just behind s to just before it. e^D is finite on the way and grows beyond all bounds at both ends, so F(s) - G(t) is nothing at both ends and nowhere between: G goes round the circle of numbers just once. So F is one map of the whole edge onto that circle, one to one.

*3. Back to a surface.* The group keeps D up to what v picks up, so it keeps the cross ratio of F: through F it acts by Moebius maps, as it acts on the edge of the closed surface, so without piling up and with a compact quotient. That is an evenly curved surface, and its cross ratio is that of D. So its lengths are the sizes, once the growth is set to one. QED

## 2. What may be left out, and the hole

- **"Not hanging on the direction" follows.** How often a ring is crossed does not hang on the way it is gone round, so a size that is that does not either.
- **"Positive" follows as well.** How often one is crossed is not below nothing. And if some ways cost as little as one likes for their length, then a smooth size has no edge: at the edge the crowd would not be one only, and it is (Bowen).
- *So all that is put in is: smooth enough, and that there is an edge.*
- **With a hole.** Nobody crosses the ring round the hole, so by the rule it has the size nothing. But let a size be smooth in the sense of the closed surface, letter by letter, and nothing on that ring: then going round it n times costs a bounded sum, there are rings without number below a bounded size, and **there is no edge.** *So on a surface with a hole the smooth sizes of the theorem have no solution, and the true one, with 2 log n for n times round, is not smooth in that sense.* The theorem says nothing about section 3 of the page.
- *What would hold there.* The rule itself closes the hole: between the two ends of the hole's ring lies no way of the crowd, so by the rule for boxes D tells them apart by a number at the most, the same towards every other end, and that does nothing. So the edge becomes a circle again. Then the last line works as above, and gives an evenly curved surface of finite area whose hole is a point. **What has to be known beforehand is only the first step:** that at the edge the crowd is e^D v v, with no single end having a share of its own, and D continuous. If a size is smooth run by run in the place of letter by letter, and the e to the minus size of all runs add up to something finite, the theory of such crowds on infinitely many letters should give that (Sarig; Mauldin and Urbanski; from memory). *That is what I would do for section 3; I have not done it.*

## One thing more, for section 3

There are sizes that are no lengths of a surface and on which one step of the rule can be done exactly: Bridgeman, Canary, Labourie and Sambarino, *Simple root flows for Hitchin representations* (arXiv 1708.01675), Theorem 1.3. Let the group act in d places in Hitchin's way, and let the size of a ring be the logarithm of its largest number over its second. Its growth is one on all these spaces. The crowd that belongs to it crosses a ring in proportion to *another* size, the logarithm of its largest number over its smallest. So one step of the rule leads from the first size to the second, and by Theorem C the two are in proportion only if the first is the length on an evenly curved surface. *A wide field of sizes, then, on which the rule is known in closed form and finds no rest but there.*

## What I would write on the page

*In the place of "And more: no other set of sizes at all (a cold reader ...)":* **Theorem (Hamenstaedt, 1997, Theorem C).** Then the eight lines as another proof, with "Ledrappier; Parry and Pollicott" for the crowd, "Hamenstaedt" in the place of Otal for the four ends, and the two gaps closed as above. And one sentence: *it is for closed surfaces, and the sizes of section 3, on the surface with its hole shrunk to a point, are not smooth in its sense.*

## Against what I had expected

Right: that it stands; the place of the first gap and how to close it; that the quotation from Otal is too narrow; that Hamenstaedt is the first place to look. Too low: I expected it to be known "as a remark or a step". It is a theorem with a letter. Not seen beforehand: that the smooth sizes on a surface with a hole have no edge at all.
