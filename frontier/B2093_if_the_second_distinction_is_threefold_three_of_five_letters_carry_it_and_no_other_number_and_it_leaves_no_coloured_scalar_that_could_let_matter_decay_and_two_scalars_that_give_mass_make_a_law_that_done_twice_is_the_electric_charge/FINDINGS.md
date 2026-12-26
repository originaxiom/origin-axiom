# B2093 — If the second distinction is threefold, three of the five letters carry it and no other number of them; the records of a history can carry it where three divides the trace, no place feels it, and of the scalars it leaves a constant for none that has the colour of a quark; and the two scalars of the letters that give mass, with a value each, make a law that done twice is three times the electric charge

**Verdict: PROVED** (by hand, and by machine in whole numbers; data-free). *Sections 2 and 3 are agy's,* from a thought note that nobody had asked for (harvest row 2316; its own second program, and planted errors caught), made again here by a program of main's; section 1 is main's, on reading it. A hostile reading is asked of sm3 (M53). It bears on P-936, where three and two come from: **it answers the second half of that question if one grants the first.** No run is picked. **0 of 19.**

## The question

B2091 leaves two distinctions. Odd and even carries most of the argument. What parts three letters from two, the strong force from the weak, is another one, and lines 6 and 7 of `docs/THE_ARGUMENT.md` put it in twice: that something parts the letters, and that it parts them into three and two. *Is there a kind of distinction that can part five letters in no other way?*

## What is put in

- B2087: a flat field on the two records of a closed odd history whose values commute; no place feels it.
- **Some of the letters carry a phase, all the same one, and the others none.** The letters' own integral is kept, so the phases multiply to one.
- *Not put in:* how many carry it.

## Seen first

- **Swept** (2026-12-26): `VERDICT topic-sweep /threefold|triality|order three|Z_?3 (charge|phase)/: 24 of 1833 arcs on main match (NEGATIVE 3, OPEN 1, PROVED 20); 5 register rows match (DONE 3, QUEUED 2)` (on other frames, but for B2087); `VERDICT topic-sweep /Georgi.Jarlskog|electric charge/: 8 of 1833 arcs on main match (NEGATIVE 3, OPEN 1, PROVED 4); 14 register rows match (DONE 11, QUEUED 3)` (none on the two scalars' law done twice).
- **B2087** (a sign does it where the trace is even, a phase of order three where three divides it; a function with a phase of order three leaves one doublet and no triplet, agy-exp's), **B2089** (the laws beside d), **B2088** (the scalars), **B2091** (the two distinctions).
- **Literature** (from memory): parting SU(5) by a flat field of finite order on a space that is not simply connected, Hosotani (1983), Witten (1985); that what the middle of SU(3) does to a thing is its triality is in every book. A 45 beside a 5, and its -3: Georgi and Jarlskog (1979).

## 1. Three of five

**Theorem 1. A phase of order n that m of the letters carry, all alike, and that keeps the letters' integral has n dividing m. For five letters: a sign can be carried by two or by four; a phase of order three by three and by no other number; one of order four by four; and none of a higher order.** *Proof.* The phase to the power m is one. QED

So a *twofold* distinction can part five letters as three and two or as four and one, and line 7 has to say which. **A *threefold* one can part them in one way, and that is three and two.** *The three that carry it are the letters of colour, and there are three of them because the distinction is threefold.*

*Where.* The records of a closed odd history can carry a phase of order three just where three divides its trace (B2087): on L L L P, whose trace is three, and which has no other phases than these (B2092); on L F F F, L F L F F and without end. **Not on three ticks,** whose trace is four.

## 2. What it leaves of the scalars (agy)

**Theorem 2. If three letters carry a phase of order three, the phase of any thing made of letters and of their opposites is its number of colours, less that of opposite colours, modulo three.** *Proof.* That is what it counts. QED *(It is the middle of SU(3), and the number is the triality.)*

A scalar that is a function on the history has a constant only where it does not hear the field. So:

| the list of scalars | states | with a constant |
|---|---|---|
| B2088's, 24, 40-bar, three times 5, 10-bar and 1 | 112 | **34** |
| B2091's, 24, 40-bar, 5-bar, 45, 15-bar | 129 | **45** |
| as changes of the law, 5-bar, 45, 15-bar, three times 1, 10 and 5-bar | 113 | **35** |

**What is left has no colour, or eight.** *Nothing with the colour of a quark is left,* and with it goes everything among the scalars that could take a quark into a lepton or two quarks into an opposite one; the doublets that can give mass stay, one for each 5. With a sign it is the other way round: of scalars that are functions it leaves coloured ones and no doublet (agy).

## 3. The electric charge (agy)

Among the scalars that would change the law (B2088, section 6) two of the letters' can give mass: the 5-bar, that takes the one neutral letter to a number, and the 45, in which that letter turns the three colours by 1 and the charged weak letter by -3; *the measure allows no other numbers.* Each by itself is a law beside d (B2089).

**Theorem 3. With both at once the law done twice is, on the letters, -1, -1, -1, 3 and 0: three times the electric charge.** (`verification/threefold.py`; agy, on 256 states of eight anticommuting things; of all forty-five pairs of its nine neutral scalars this is the only one that is not nothing.)

*So the two cannot both have a value if the law is to stay one.* And what stands in the way is just the charge that both leave alone.

## What stands against it

1. **Why threefold?** Nothing here says it. It takes the place of *two and not four* by *three and not two.* Whether lines 6 and 7 become one is for a strict count.
2. *All the same phase* is put in. With a phase and its opposite both, five letters can be parted into three, one and one, into two, two and one, or into four and one.
3. That a scalar is a function on the history, and not a step, is a choice; as a step each stands once under every phase (B2092), and then nothing goes.
4. It asks for a history whose trace three divides, and leaves out three ticks.
5. Matter does not hear it at all (B2087).

## Not claimed

That the second distinction is threefold. That these scalars are there. Any number of nature.
