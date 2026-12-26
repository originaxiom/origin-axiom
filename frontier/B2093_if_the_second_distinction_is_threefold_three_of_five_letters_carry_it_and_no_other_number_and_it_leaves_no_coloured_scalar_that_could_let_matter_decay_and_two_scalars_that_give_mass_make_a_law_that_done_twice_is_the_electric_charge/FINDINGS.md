# B2093 — If the second distinction is threefold, and those of the five letters that carry it carry it alike and the others not at all, three carry it and no other number; the records of a history can carry it where three divides the trace, and no place feels it; it takes no scalar off this line's lists, though this page had said so; and the two scalars of the letters that give mass, with a value each, make a law that done twice is three times the electric charge, as it must be

**Verdict: PROVED** (by hand, and by machine in whole numbers; data-free). *Sections 2 and 3 are agy's,* from a thought note that nobody had asked for (harvest row 2316; its own second program, and planted errors caught), made again here by a program of main's; section 1 is main's, on reading it. **Read hostilely by sm3** (M53, harvest row 2318; its expectations first, with its own code), within half an hour: theorem 1 is true and *moves the choice without removing it;* **section 2 does not hold for the lists it was applied to, and main had taken it over and said it in the title of this folder;** section 3 is right and could not have come out otherwise. All three are mended at their places. It bears on P-936: *the question is no longer why three and two, but why something threefold.* No run is picked. **0 of 19.**

## The question

B2091 leaves two distinctions. Odd and even carries most of the argument. What parts three letters from two, the strong force from the weak, is another one, and lines 6 and 7 of `docs/THE_ARGUMENT.md`, as it stood then, put it in twice: that something parts the letters, and that it parts them into three and two. *Is there a kind of distinction that can part five letters in no other way?*

## What is put in

- B2087: a flat field on the two records of a closed odd history whose values commute; no place feels it.
- **Some of the letters carry a phase, all the same one, and the others none.** The letters' own integral is kept, so the phases multiply to one.
- *Not put in:* how many carry it.

## Seen first

- **Swept** (2026-12-26): `VERDICT topic-sweep /threefold|triality|order three|Z_?3 (charge|phase)/: 24 of 1833 arcs on main match (NEGATIVE 3, OPEN 1, PROVED 20); 5 register rows match (DONE 3, QUEUED 2)` (on other frames, but for B2087); `VERDICT topic-sweep /Georgi.Jarlskog|electric charge/: 8 of 1833 arcs on main match (NEGATIVE 3, OPEN 1, PROVED 4); 14 register rows match (DONE 11, QUEUED 3)` (none on the two scalars' law done twice).
- **B2087** (a sign does it where the trace is even, a phase of order three where three divides it; a function with a phase of order three leaves one doublet and no triplet, agy-exp's), **B2089** (the laws beside d), **B2088** (the scalars), **B2091** (the two distinctions).
- **Literature** (from memory): parting SU(5) by a flat field of finite order on a space that is not simply connected, Hosotani (1983), Witten (1985); that what the middle of SU(3) does to a thing is its triality is in every book. A 45 beside a 5, and its -3: Georgi and Jarlskog (1979).

## 1. Three of five

**Theorem 1. A phase of order n that m of the letters carry, all alike, and that keeps the letters' integral has n dividing m. For five letters: a sign can be carried by two or by four; a phase of order three by three and by no other number; one of order four by four; and none of a higher order that parts them (one of order five by all five).** *Proof.* The phase to the power m is one. QED

So a *twofold* distinction can part five letters as three and two or as four and one, and line 7 has to say which. **A *threefold* one can part them in one way, and that is three and two.** *The three that carry it are the letters of colour, and there are three of them because the distinction is threefold.*

**The work is done by the words 'alike, and the others not at all'** (sm3). Without them a phase of order three parts five letters in four ways, three and two, four and one, three and one and one, two and two and one, and a sign in two; so the sign is the narrower then. For a sign the words say nothing, for a threefold phase they are a choice. *So it is two lines as before: something parts the letters, and it is threefold and carried alike.*

*Where.* The records of a closed odd history can carry a phase of order three just where three divides its trace (B2087): on L L L P, whose trace is three, and which has no other phases than these (B2092); on L F F F, L F L F F and without end. **Not on three ticks,** whose trace is four. *On L L L P every phase that the records can carry is threefold, so there the history would say it; but that history comes apart along a sphere, and is not known to have the three waves of the argument's line 11 (now line 9). On the others that have a threefold phase and are known to have them a sign is mostly at hand too* (sm3).

## 2. What it leaves of a scalar that is a function (agy), and that it takes nothing off the lists (sm3)

**Theorem 2. If three letters carry a phase of order three, the phase of any thing made of letters and of their opposites is its number of colours, less that of opposite colours, modulo three.** *Proof.* That is what it counts. QED *(It is the middle of SU(3), and the number is the triality.)*

A scalar that is a function on the history has a constant only where it does not hear the field. So:

| the list of scalars | states | with a constant |
|---|---|---|
| B2088's, 24, 40-bar, three times 5, 10-bar and 1 | 112 | **34** |
| B2091's, 24, 40-bar, 5-bar, 45, 15-bar | 129 | **45** |
| as changes of the law, 5-bar, 45, 15-bar, three times 1, 10 and 5-bar | 113 | **35** |

**What has a constant has no colour, or eight.** *That is right for a scalar that is put in from outside, as a function;* there it is agy-exp's doublet without a triplet (B2087, section 4).

**It is not so for the scalars of this line's lists** (sm3). The lists hold every change that has no difference, in any degree along the history. The places' 5, 10-bar and 1 are no functions at all; they are waves with a direction like matter, and stand three times under every phase. And a letter's change that hears the phase loses its constant and gains a wave of degree one or two, one each. *So nothing goes from any of the three lists, and what could let matter decay is still there.* This page had said the opposite, in its title too; the numbers of the table are those of the constants alone.

## 3. The electric charge (agy)

Among the scalars that would change the law (B2088, section 6) two of the letters' can give mass: the 5-bar, that takes the one neutral letter to a number, and the 45, in which that letter turns the three colours by 1 and the charged weak letter by -3; *the measure allows no other numbers.* Each by itself is a law beside d (B2089).

**Theorem 3. With both at once the law done twice is, on the letters, -1, -1, -1, 3 and 0: three times the electric charge.** (`verification/threefold.py`; agy, on 256 states of eight anticommuting things; of all forty-five pairs of its nine neutral scalars this is the only one that is not nothing.)

*So the two cannot both have a value if the law is to stay one.* **That it is the electric charge had to be so** (sm3): the law done twice goes with everything that leaves both values alone, colour and the electric charge, and leaves the 5-bar's value alone; in the 24 that is one thing, and it is what the electric charge is. With six letters it is -1, -1, -1, -1, 4, 0. *What it does show is that the number is not nothing.* It belongs to the turn that leaves the letters; if the turn takes all five over, the two ride on the volume and cannot be added to the law.

## What stands against it

1. **Why threefold?** Nothing here says it. *(Since then, B2094: on a history closed with an axis of order three the turn itself is threefold, besides telling odd from even.)* It takes the place of *two and not four* by *three and not two.* Whether lines 6 and 7 become one is for a strict count.
2. *All the same phase* is put in. With a phase and its opposite both, five letters can be parted into three, one and one, into two, two and one, or into four and one.
3. That a scalar is a function on the history, and not a step, is a choice; as a step each stands once under every phase (B2092), and then nothing goes.
4. It asks for a history whose trace three divides, and leaves out three ticks.
5. **The quarks hear it and the leptons do not** (sm3); this page had said that matter does not hear it. How many families there are does not change, and nothing is felt at a place; how a quark lies on the history does change. *It is the only thing on this line that tells the two apart by the history.*

## Not claimed

That the second distinction is threefold. That these scalars are there. Any number of nature.
