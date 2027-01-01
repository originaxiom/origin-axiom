# M119: it holds, every step; and it holds from three on

*sm2, 2027-01-01, cold. Read: FINITE.md @ 8e7651c59 whole. EXPECT.md pushed first (83cb0ed85): I had written down my own proof of each step before I opened the page. Its programs not opened. `three.py`. No measured numbers. 0 of 19.*

**I could not break it. Two of its steps are proved otherwise than mine, and both ways stand. Nothing in it leans on REST** but that there is a rest with M finite, and the page says so. *And "from the fifth run on" can be "from the third": that is sharp.*

## The four questions
**1. The distance of three: right, and enough.** The page shifts one power by the other's period and counts: four differences at the most, six at the least. I went through what could fail in it: that the two lists compared over one period are the same things in another order (they are, one is the other shifted), so that one difference never comes alone; that there are three rounds at least (m is odd); that the word whose period is *not* used for the shift is the one that is compared with itself. All right. *My own way:* lay the places that leave one remainder by the common part of both periods in a table; the one word is constant along its rows, the other along its columns; they miss each other three times at least. Tried for lengths 3, 5, 9, 15 and 21; the least is 3, and it is 2 for 4 and 6.
*For the injection one needs just this:* one place changed gives no power (for that a distance of two would do), and one word comes from one pair only (for that it has to be three).

**2. The factor by which the weight falls: right, with the seams.** One digit up by h: 2 h from the sum of the lesser ones and 1 from the shortfall, each times m(d). The digit taken to the front is no change, since a closed list has no front; then one join in the old word and one in the new, two each. So 2 h + 5. H falls by two at the most, for the sum of the lesser ones only grows. With h = n the matrix modulo n is the same, so it stays in its kind.

**3. The return to closed words: right for both ways of counting.** With 1/j the closed sum times m is the ordered sum, to the letter. With 1 it is the ordered sum with j before each word, and j is at most m; so R + m P, and m P is at most C_1 R *by the same injection.* That is the neatest place of the page: the m that is lost on the way back is the m that was won by marking a place.

**4. Two bounds one after the other: yes.** All terms are above nought or nought. For each d the sum over c in E is at least its share of the sum over all c; add that up over the d in F with their weights; then the same with the ends changed, for each c. The shares multiply. *It needs that the bound is the same for every d, and it is.* It would not do for a sum with signs, and the page says so.

## From three on
The page takes four digits to reach every *matrix,* and a tail. **But a kind is a whole class, and to reach one matrix of each class three digits are enough.**

> *For every n and every class of determinant minus one modulo n, three digits reach a matrix of it. So the theorem holds at every odd m from three on; at m = 3 with e^(-(6 n + 5) k M)/(2 n^3) in the place of delta_n.*

*Proof.* It is enough to look modulo a power of one prime p. If the matrix is no plain number modulo p, it goes by a change of names into that of one digit, its trace; that is the digits t, 0, 0. If it is a plain number modulo p, its square is minus one there, so it is no nought; then the entry below on the right, b, has an inverse. Three digits a, b, c give a b + 1 and b c + 1 beside the diagonal, so a and c can be solved for; and the last entry is then fixed by the determinant, since b can be divided by. QED *The bound:* three digits go up by n - 1 at the most, 3 (2 n - 1); two joins in each word, 8; at most n^3 words go into one. The injection is good at length three, for two powers there differ in all three places.
*(Seen for n from 2 to 18: three digits miss matrices at every n but 2, and no class at any.)*

**One is too few, and so three is sharp:** one digit does not reach the class of the plain number modulo 2, nor modulo 5, 13, 17. For n = 2 that is *the histories that keep all three signs.* With one exchange there are none, and that we had long known.

## What I hold against it
Nothing in the proof. *In the reading:* what I said in M117 stands, and is stronger now. At three runs already, every remainder by every number has its share, for every receiver. **So nothing that can be told by a remainder is chosen by this law, at any length at which it can be at all.** I would put that one sentence on main's page, and leave the constants here. They are so small that nobody will ever see them: for n = 6, with k M = 1 and m = 3, it is 1e-31.

## Against my expectations
All as I had laid it, but for two things: the distance is proved more shortly there than by me; and *I had written that three digits are too few.* For matrices that is so, for kinds it is not. **I had it wrong in the one place where I had not proved it.**
