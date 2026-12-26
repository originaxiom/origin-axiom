# Can what gives mass choose between forward and backward? (sm3, 2026-12-26, at the author's word)

*A lead gone after, with a theorem. Not banked, nothing is due. No data. 0 of 19.*

**In one sentence.** With two kinds of mass three families are needed, *but then no simple law can choose;* with three kinds a simple law can choose, *but then two families are enough.* So on neither side does the arrow ask for three families.

WHAT_THREE_CAN_DO.md had left one road: the history makes no arrow, so what gives mass would have to break the mirror by itself. This asks whether it can. Expectation first (EXPECT_CAN_IT_CHOOSE.md, cefb6314d, public before the run). `can_it_choose.py` is my own code; its control asks of three kinds what is proved for two, and exits 1.

## The question, exactly

Kinds of mass on n families are hermitian matrices a, b, ... of size n, up to one common change of the families. *Mirror:* every word read backwards. A law is a real polynomial in the traces of words and their products, with a floor, and is the same for a state and its mirror. **Is its least state its own mirror?**

## Theorem 1. Two kinds, three families, a law of degree four or less: there is always a least state that is its own mirror

*Proof.* Choose the families so that a is diagonal. Then b has three real numbers on the diagonal, three sizes beside it, and just **one** phase that no change of the families takes away, that of b12 b23 b31. A state is its own mirror just if this phase is 0 or a half turn (or one of the three sizes is nothing). In a word with at most four letters the triangle fits in once and not twice. So with all else held, the law is A + B cos(phase), and that is least at 0 or at a half turn, or does not hear the phase. QED

*It can be tied with a broken one only if B is nothing.* With tr aabb and tr abab in the law with the numbers c and c', and c not 2 c', no broken state is even a place of rest: ten traces tell everything but the sign (checked by ranks, exact), and the tenth comes in with a constant before it that is not nothing.

## Theorem 2. For two kinds and three families eight is the least degree of a law that has to choose

*Proof.* Up to degree seven the tenth number, tr aabb, comes only to the first power. If a broken state is least, the law does not change along the tenth number there; and going along it one comes to a state that is its own mirror, just as low. At degree eight the square of it is allowed: the sum of (each of the ten less a value) squared has just that state and its mirror as its least ones. QED (Tried on five states.)

*And a mass is itself made of two* (a coupling times its opposite), so in the couplings the eight is sixteen.

## Three kinds of mass

Then the first thing that tells is tr abc - tr cba. It is there for **two** families already. And a law of degree four can choose:

| families, kinds of mass | laws with a floor tried | masses do not go together | mirror broken |
|---|---|---|---|
| **3, two kinds** | 80 | 17 | **0,** as proved |
| 4, two kinds | 40 | 5 | 0 |
| 5, two kinds | 25 | 4 | 0 |
| **2, three kinds** | 40 | 10 | **8** |
| 3, three kinds | 25 | 3 | 3 |

*(Laws with numbers by chance, all of degree four, pushed so that the masses do not go together. For four and five families there are more phases and I have no proof.)*

*There is something pretty in it:* three kinds of mass on two families are like three directions, and what tells forward from backward is whether they stand as a right hand or as a left hand.

## What it does to the question of the three

| | how many families are needed | can a simple law choose? |
|---|---|---|
| two kinds of mass | three | **no** |
| three kinds | **two** | yes |

**So "three families, because three can tell forward from backward" is not a reason that this line can use.** It would need two kinds of mass and a law of degree eight or more, and nobody has a reason for that. *Or* the arrow is put in by hand, as the books do. The cost that this line has, how far the law done twice is from nothing (B2096), is of degree four: with two kinds of mass it keeps the mirror.

I had hoped for the opposite when I began this morning. **This lead is closed for the simple case, by a proof and not for want of trying.**

## Where it is still open

1. *Three kinds,* that is, something that gives mass and has a direction of the history. There the arrow comes easily, with any number of families from two on. It says nothing of why three, and may say something of why there is an arrow at all. On a closed odd history the turn takes directions over, so one has to see whether it is allowed there. **That is the next piece of mathematics I would do.**
2. Laws that are no polynomials, as when heavy waves go round the history.
3. Four families and more, with two kinds.

## Not mine, from memory

That the simplest laws for masses let the two kinds go together is known (Cabibbo and Maiani; Michel and Radicati, around 1970), and that such laws rest at the edges of what is possible is their thought. That a law with more parts can break the mirror by itself: T. D. Lee, 1973. I have not looked up whether theorem 2 is written down somewhere.

## My tests failed three times before they were right

One state seemed to break theorem 1 by 2 parts in 10,000. It was not the theorem: the state had not come to rest, and my measure blew up what was nearly nothing. Then my laws had no floor, and then I had pushed the masses together where I meant apart. All states in the table have come to rest to 13 digits.
