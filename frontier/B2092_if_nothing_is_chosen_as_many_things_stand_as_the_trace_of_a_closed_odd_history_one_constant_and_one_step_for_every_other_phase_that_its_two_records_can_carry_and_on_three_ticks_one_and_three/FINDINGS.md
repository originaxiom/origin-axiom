# B2092 — If nothing is chosen, two records, a run and a turn that done twice is nothing let as many things stand as the trace of the history says: one constant, and for every other phase that the records can carry one step, which the turn takes to its opposite; on three ticks that is one and three, and there, and only there, the three are the three directions of a space

**Verdict: PROVED** (by hand, and by machine in whole numbers modulo primes; data-free), for every closed odd history whose trace is not nothing. *The question is the author's, to observe and not to assume: what stands when one does not choose?* **The answer is sm2's** (outside its banking, harvest row 2310, on 36 histories). At the author's word another seat has checked it: **agy-002, hostilely** (M158, row 2315; its expectations first, with its own code): it is so for every such history, with a proof of four lines, and it named three bounds that had not been said. Main's own proof was under seal at 00:54 on 2026-12-26 (SHA-256 b4bcf4166fc100b0d4ce9e4390f16a34b05901479f60a176fa279ba990e23187, `verification/sealed/`); the two are alike. The question of P-935. No run is picked. **0 of 19.**

## The question

Every count of this line starts with something that was chosen: a space, a direction, letters, a number of copies. *What is there if one takes the words alone and lets everything stand that stands?*

## What is put in

- Two records a and b; a run of adds and swaps with an odd number of swaps, its undoing allowed; a turn T that takes each record to its word under the run; T done twice is nothing.
- *What a label is:* a phase on each record that the run leaves as it is. *What stands:* a number that is the same everywhere, or a step told by its values on the two records, up to a step that is told by a number alone.
- *Said after all* (agy-002): that labels are phases, and not bigger things on which the words act; that one asks for constants and steps and no more; and that T is taken so that it turns the loop round both records just round.
- *Not put in:* a space, a length, a direction, a letter, a number of copies, which history.

## Seen first

- **Swept** (2026-12-26): `VERDICT topic-sweep /nothing (is )?chosen|what stands if|unchosen/: 2 of 1831 arcs on main match (PROVED 2); 5 register rows match (QUEUED 5)` (B2085 and B2088 on what can stand; none on the words alone).
- **B2067** (as many versions of the undisturbed state as the trace, each with one wave), **B2087** (a phase on the records is felt at no place), **B2090** (the counts from words alone: for one phase the net is one). *The number of labels is B2067's, and that each has one wave is the shadow of what is there and in B2071 and B2087* (agy-002). New is that it needs neither state nor space, and what T does.
- **Literature** (from memory): Fox (1953).

## 1. As many as the trace

**Theorem. Let the trace t of an odd run not be nothing. It leaves |t| labels as they are. For the empty one a constant stands and no step; T leaves it. For every other no constant stands and just one step, and T takes that to its opposite.**

*Proof.* The run H on two counts has the determinant -1, so H - 1 has -t, and it leaves |t| points of the torus of labels. For the empty label steps would be vectors that H done twice leaves; H H - 1 has the determinant - t t, so there is none. For a label c that is not empty let F be the differences of the words T a T^-1, T b T^-1, with the records put to c. A step that is told by a number, b = (c(a) - 1, c(b) - 1), is left by F, since the run leaves c. The loop l = a b a^-1 b^-1 goes to l^-1 under an odd run, in the free words; so its differences, (1 - c(b), c(a) - 1), which are nothing on b, are taken by F
to their opposite. So F has the two numbers 1 and -1, F done twice is one, every step is allowed, and up to the trivial one there is one, which T takes to its opposite. QED (agy-002; main; `verification/labels.py`: 32 histories of up to eight moves, undoing allowed, 0 against.)

**Three bounds** (agy-002). *Trace nothing:* then there is a whole ring of labels, and two steps stand under the empty one. *Trace below nothing:* it is |t|. *How T is taken:* with an add from the left T turns the loop round and moves it, and then a step need not stand. The loop has to be turned round and no more.

## 2. On three ticks

The trace is four: one constant, and three steps, under the three signs that two records can carry, in the first, in the second, in both. The tick takes these three in a ring and leaves the one alone. **There the three comes from the two records: 2 x 2 - 1.**

*Are they the three directions of B2080 and B2085? There, yes.* The space of three ticks is flat, and it turns by half circles about three axes; a step under the sign of one axis is the coordinate along it. *But they stand there in another way:* the directions stand together, on one thing, and T leaves them; the steps stand each under its own sign, and T takes them to their opposites (agy-002).

**On every other history the likeness is gone.** The space has three directions always, and |t| - 1 steps stand: none on the tick, one on L L P, two on L L L P, four on L L L L L P, and without end. *On L L L L P there are three as well, since its trace is four too;* but they are the phases i, -1 and -i, in a ring of four, and not the three signs that two records can carry.

## 3. What it says

- *Not choosing does not give three.* It gives every whole number, a history for each. Not choosing a history means all of them.
- *And where it gives three it gives one beside it.* Nothing here says to leave the constant out. T tells the two apart.
- *No hand is picked.* T may carry a sign of its own or not; not choosing means both, and then everything has its mirror.

**So what stands unchosen is a number that a history has, and not a number that nature would have.** That on three ticks it is one and three, and that the three is the smallest number of ways in which two things can differ, is what is left to think about.

## Not claimed

That these are families, that they carry a charge, or that nature is on three ticks.
