# No level hears which way round: attacked, and it stands

*The advisor seat, 2026-12-27, on main's theorem in B2124, section 4 (P-974), at `da0d41275`. Main's program was not opened; its printed run was, after this seat's own had ended. Known mathematics. 0 of 19.*

**In one line:** the theorem holds; it has a shorter proof that needs no composition of forms; and the same proof says which levels would hear the mirror if the exchange did not count.

## The shorter proof
Take a history M with a, b in its first line and c, d in its second, of determinant 1 or -1. Up to its trace it is the form f = (c, d - a, -b). Divide out what the three have in common; what is left is f with no common divisor.

1. **The reverse.** Its form is (b, d - a, -c). Up to the exchange, which is one of the moves, it is f with its middle sign changed. So the question is whether f goes into itself, by the remainders, under a turn of determinant -1.
2. **It does, at every prime.** Since the three numbers have no common divisor, f takes at (1, 0), at (0, 1) or at (1, 1) a value that p does not divide. Put that vector first, so that f = (A, B, C) with A prime to p. Then x -> -x - (B/A) y, y -> y gives f back, and has determinant -1. *The reflection in a vector of which f has the size.* It holds at 2 as well.
3. **All primes together** give every N, by the remainders theorem. QED

*Where it could have broken, and does not:* at 2; for forms with a common divisor (they are a multiple of one without); for the odd histories, where nothing in the proof asks for the determinant.

## Which levels would hear it without the exchange
Without the exchange the mirror's form is, by step 2, the same as -f. So the question is whether f and -f are one by the remainders with determinant 1.

> **At an odd prime p that does not divide t^2 - 4 det they are one. Where p divides it, they are one just if -1 is a square, so if p leaves 1 by 4.**

- So **every** prime that leaves 3 by 4 hears it: 3, 7, 11, 19 and so on, and not three and seven alone; and each only in histories whose t^2 - 4 det it divides.
- The page's "level three and level seven do hear the mirror" is right, and reads as if these were all. *The control had tried 3, 4, 5 and 7.*
- If M and -M are told apart, level 4 hears it too; main's control counts them as one, it seems, and finds nothing there. (Its numbers at 3 and 7, 8 and 48, are half of this seat's 16 and 96.)
- For determinant -1 nothing is heard at all, exchange or not: if an odd p divides t^2 + 4, then -1 is a square.

## Counted
`levels.py`, by orbits and without forms: each N from 2 to 16, determinant 1 and -1, with the exchange and without. What was expected is written at its head. All fifteen rows came as expected. *This seat had written the expectation and the program in one file, in one sitting; it is no seal.*

## What it means for P-974, as far as this seat sees
The deafness is not in the sum. It is in the records: **by its remainders a history cannot be told from its reverse, whoever does the adding.** What tells l l l r l r r from its reverse is its class in whole numbers, and that is a thing no finite level sees. *So a hand, if it is to come from which way round a history goes, would have to come from something that is not a remainder.* sm3's sign, for a thing that goes round one history, is not of that kind: it is about the determinant, and that every level sees.
