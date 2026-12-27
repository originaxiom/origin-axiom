# One way (the SM seat, 2026-12-27, 15:13 UTC)

*For the first of the five weak places in WHAT_OF_MINE_STANDS.md: that three sorts of waves join in one way at most was taken from others, and from a recursion of mine that is cut off. What I expected was public at 15:01 UTC, before any run and any search (ONE_WAY_EXPECT.md, ba9288245). Thought, not banked; nobody else has gone through it. No number of nature is in it. 0 of 19.*

**In short.**

1. *It is proved here, in ten lines and without a cut:* on an evenly curved closed history any three sorts of waves, light or heavy, join in one way at most.
2. *And there is a reason for the sign.* When two waves of the same sort change places, what comes out is what **a half-turn does to the third.** The closed step turned half round is minus itself. So two bendings give the doublet nothing for the u-kinds.
3. **Neither is new.** The first is in print since 1973, the second is a rule of two-dimensional field theory. *New is only that theorem C, and all that rests on it, no longer hangs on a cut.*

## 1. The picture

The space of an evenly curved history, unrolled, has a far edge, and the edge is a sphere. A wave is known by what it does there. A sort is a spin s and a number r, and its waves are the fields f(z) dz^a dzbar^b on that sphere, with a - b = s and a + b = 1 + i r. *There are two exceptions.* Some waves without spin die off slowly: for them a = b, they can be written in two ways, and I take the one with a + b between 1 and 2. And the size is not of this kind (section 3, b). That is the whole list (Gelfand and Naimark).

The light waves: the closed step is s = 1, r = 0, a bending s = 2, r = 0.

## 2. One way

A term of the law along the history, summed over it, takes three waves and gives a number, and the number stays when all three are moved together. So it is a weight on three points of the sphere that no motion changes. *(In the wide sense: it may sit on a smaller place, with derivatives across it.)*

- **Where the three points differ** the motions take any three to any three others, and in one way only. So the weight is known from one place: *one number.*
- **Suppose that it is nought there.** Then it sits where points meet. Let the first two meet, with p and q derivatives across, and the third be elsewhere. Put the meeting at 0 and the third at infinity. The motions z -> k z, k any number but nought, leave this alone, and they leave the weight alone only if

> a1 + a2 + p = a3 and b1 + b2 + q = b3.

  Add the two. The real part is at least 1 + 1 on the left, and less than 2 on the right. *So nothing sits there.*
- **Where all three meet** the same motions ask for a1 + a2 + a3 + p = 1, and for the same with b and q. Then at least 3 would be 2. *Nothing there either.* So the weight is nought everywhere, and there was one way at most.

## 3. The sign

Exchange the first two points. What comes out is again a weight that no motion changes, so it is the old one times a number. z -> - z exchanges 1 and -1 and leaves infinity: it is the half-turn about the line that ends in the third point. It turns each of the first two half round, and the third half round the other way. So the number is

> **(-1)^(2 s - s3).**

- *a.* For whole s that is (-1)^s3: minus for a closed step as the third, plus for a bending and for a wave without spin.
- *b.* With the size as the third, two waves join only if they are of the same sort, and in one way (Schur); the rule holds with s3 = 0.

## 4. What it means for the tables

- **For the u-kinds.** Two tens and a five are heard only in what stays alike when the tens change places. With the doublet, a closed step, two waves of one sort change sign. A bending can be made in one way only from an own spin and its label, so the two tens are alike in all else. *So bendings with bendings give nothing, whatever the differences in the law are, and the table has one row.*
- *A little more than before:* the same holds for heavy waves of spin 2 with the same r. **For heavy waves of spin 1 or 0 it does not follow:** of these there are three and four makes (`makes.py`), and two different makes can join. *What I expected says "however heavy". That is right of the way itself, and too wide for the table.*
- **For the d- and e-kinds** each of the five numbers of the law is one number. So the two relations, and the four of the neutral states, rest on this proof now.

## 5. How it was tried

| what | how | found |
|---|---|---|
| one way | recursion on the spins, 904 triples of sorts up to spin 3, with halves, with r and without | one, each time. *(At the smaller cut the box is empty for 18 triples, spins 0, 0, 3; there it says nothing. At the larger one they have one way as well.)* |
| the sign | the same, all 276 cases with two alike | the rule each time |
| the weight on three points | random motions; exchange | does not change, to 4e-14; the rule |
| **weight against recursion** | first numbers of the weight, from six million points drawn at random, on four triples | the same proportions, to about one in a thousand, and nought where the recursion has nought |
| control | the first shift of each sort off by one in a hundred | no way left |

*I was not sure whether the recursion would find more than one where r is nought for all three.* It does not.

## 6. What it leans on now

- That the list of sorts is complete, and that a smooth wave on a closed history goes over into a smooth field on the sphere. Both are in the books.
- That each light wave lies in one sort. It follows from the square of the motion, r r + (S + 1/2)^2 - s s for a label of spin S; premise 4 is needed for it (sm3).
- *Terms at the two special points are not covered,* as before.

So of the five weak places the first is now this page: **whoever wants to bring theorem C down should look here, at section 2, second point.**

## 7. Known

*One way:* A. I. Oksak, Trilinear Lorentz invariant forms, Commun. Math. Phys. 29 (1973) 189, for all sorts and with the same picture, three vectors for three points (I have read what is said of it, not the paper); Loke, Pacific J. Math. 197 (2001) 119; Deitmar (math/0503379) names both, with Molchanov. *The sign:* Ribault, Conformal field theory on the plane (1406.4290), at (2.2.48): two equal fields join only with a third of even spin. *Waves on closed curved spaces multiplied with one another, for bounds that hold on every such space:* Bonifacio, Mazac and Pal (2308.11174). **That last one could matter here:** what holds on every history may be an unequal as well as an equal sign. *I have not followed it.*
