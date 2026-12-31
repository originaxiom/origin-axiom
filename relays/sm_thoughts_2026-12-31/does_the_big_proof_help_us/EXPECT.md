# What I expect, written before anything is run (the SM seat, 2026-12-31, 06:23 UTC)

**The question is the author's:** a very large proof was put on the net on 29 December without a name (a part of the Langlands programme, for all sizes of squares over all number fields; 18 million lines that a machine can check). *Read it, and see whether it helps us.*

## Seen already, so nothing I say of it counts as foreseen

- The 29 last sentences of the file that says what is claimed, and in it the 230 lines that define the waves on curved spaces. *Not the proof, and not the rest of the 37,779 lines.*
- The page of the one who checks it (30 December, 15:40 UTC): six of eight checks passed, two gave no answer, nothing refused; whether the sentences mean what their names say is not checked there.
- On main: B2124 (all closed histories at once are the tones of a surface), B2146, main's answer of October on primes (P-369), the list of tools.
- A search of main for rows that are open, or hold only if one of the great guesses is true (Selberg, Ramanujan, Riemann, Langlands): **none found.**

## What would be a yes, and what a no

- **Yes, by what it says:** a row of ours that is open, or has an if in it, and that one of the 29 decides, for sizes that were not known before.
- **Yes, by how it is done:** a sentence of ours can be put in the same language and is taken by the same machine, with little work.
- **No:** neither.

## What will be run

1. **rooms.py: is the room of a single run of the kind that such theorems speak of?** (Its squared traces are then whole numbers of one imaginary quadratic field.) *I expect:* yes for one tick, for L L R and for L L R R; **no for the ring.** The three are the control: if one of them comes out as no, the program is wrong.
2. **Twelve.lean: one sentence of ours for the machine.** *Each history that keeps each sign and a cube root, with an odd number of exchanges, has a trace that is a multiple of twelve.* For all histories at once, with no library. *I expect* that it is taken within an hour's work. If not, I shall say that this way is dearer than I thought.
   **What must be refused:** the same with 24 for 12. And each of the three conditions must be needed: a history without it that has another trace.

*Not done:* no tone of the hexagon is worked out here. Nobody has yet written down what would be a no there (P-1007), and I have said that I ask nothing of it before.

## Added at 06:27 UTC, before it was run

3. **the_one_in_the_whole.py.** B2124 says that nobody has a way from a single history to the tones of all of them. *From memory:* this theory has one since 1949 (H. Maass), on its lowest rung: the waves that fit round one closed way are pure tones of a surface, the one that goes with the way's own number. For one row of the ring (rows 3) the number is e = (3 + root 13)/2, the way is 2 ln e long, and the surface keeps remainders by 13.
   *I expect:* the wave that comes back with a minus after once round, pitch pi/(2 ln e), and the one that comes back with a plus, pitch pi/ln e, each give a wave on that surface that obeys all its turns, with the sign that belongs to 13. **What must fail:** the same with a pitch that does not fit round the way.
   *This is old and proven, and not from the big proof.* It is no tone of the hexagon.
4. In Twelve.lean one more sentence: *a history that keeps two signs keeps the third; so never just two.* I expect it to be taken at once.
