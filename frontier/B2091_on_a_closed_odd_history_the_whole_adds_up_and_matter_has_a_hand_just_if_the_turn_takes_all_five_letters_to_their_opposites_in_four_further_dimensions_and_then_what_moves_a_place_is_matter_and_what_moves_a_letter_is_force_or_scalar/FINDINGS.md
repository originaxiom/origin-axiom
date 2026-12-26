# B2091 — If the measure is to stand on a closed odd history itself, with no anomaly and matter of one hand, then the turn takes all five letters to their opposites, and there are four further dimensions; then one sign, odd and even, sorts all changes: what moves a place is matter, what moves a letter is the force or a scalar, no thing can be matter, and three families stand with no clause about sorts, if a wave and its opposite are one; what parts three letters from two is another distinction, and cannot be the same

**Verdict: PROVED** for its theorems, given B2085 and what is put in (by hand, and by machine; data-free). The question is the author's, whether what is missing could be the distinction with which everything began, and so whether the distinctions that are put in at separate places are one (P-934). Main's three notes were under seal on 2026-12-26 between 00:14 and 00:24, and their numbers stood on main before anybody answered (SHA-256 56827a7a6e0a01d19299ce5a95807d6597e9f7de585b0d8c4f0096b9123d6d5d, c91bf87e5193702c723441b33573ebe769c8ad2a21b8c4eae105afff81f85d0d, 70145b11ce05a2a19dec3f71907ed3244a44cbfaf24be57775a31902cfad586c, `verification/sealed/`). *A fourth, of 01:03, that no thing can be matter, had not been announced* (SHA-256 c6ee906a6425802a31c99fa4319769895ae75ab58ae3f20a8c76587cfd2f989e); so when it was written is not shown, and what it says stands in section 2 as main's own. **sm3 found sections 1 to 3 blind** (M51, harvest row 2313; its expectations first, with its own code), *and more than main had:* the second case of the table, that the turn cannot do both, that three families need one sentence more, and that it is two for two and no saving. **agy-exp found section 4 blind** (M127, row 2314). **Read hostilely by the closed line (M14; in, row 2358): the theorems stand, with a short proof for the last of them; what falls is marked where it stands, most of it undone by B2098, which came after.** And the strict count is agy-002's (M159; in, row 2320). No run is picked. **0 of 19.**

![What does the turn do to the five letters?](figures/what-the-turn-does.svg)

## The question

A closed odd history closes along a turn T, which takes its space over and leaves two places where they are. B2085 has the forms on that space and five letters in one algebra, and says in a bracket that there are two ways: T leaves the letters, and then there is a measure only up to a sign; or it takes them to their opposites. It took the first. sm3 (M50) saw that the list of scalars hangs on it. *Which ways are there at all? And how many of the distinctions that the argument puts in are left, if one of them is taken at its word?*

## What is put in

- B2085's algebra, five letters, its law and its measure; a closed odd history with no axis on which just three waves with a direction stand.
- Any flat field of the letters along the history. *At each of the two special points T then takes some number m of the letters over, and T done twice is nothing.*
- *Matter is what is odd and stands;* it has a net hand; nothing has an anomaly at a special point.
- **For the main case: that the measure stands on the history itself,** and not only up to a sign. *This is a wish and no theorem* (sm3).
- *Not put in:* that nothing runs along the history; that a sort is there whole; that matter is a change and not a thing; which of the two hands.

## Seen first

- **Swept** (2026-12-26): `VERDICT topic-sweep /turn(s)? the letters|letters? (over|to (its|their) opposite)/: 0 of 1831 arcs on main match (none); 1 register rows match (QUEUED 1)` (P-934); `VERDICT topic-sweep /distinction/: 15 of 1831 arcs on main match (NEGATIVE 1, OPEN 2, PROVED 12); 6 register rows match (DONE 2, QUEUED 4)` (none on this question; P-784 has main's opinion of 2026-11-11, that distinction appears as inputs and selects nothing).
- **B2085,** section "What is put in" (the bracket) and section 3 (the clauses); **B2088,** section 6 (sm3's M50); **B2087** (a sign on the records, no place feels it); **B2074** (the half-turn that parts two letters from three, there put in by hand); **B2082,** theorem 2 (no field along the turn in more than two further dimensions).
- **Literature** (from memory): that a spin in seven directions is its own opposite only up to a sign, and that a product of two such is so truly, is in every book; that an anticommuting algebra has odd and even for its one built-in sign is Grassmann's.

## 1. What the turn may do

**The measure stands on the history itself just if m is odd.** T takes the volume of the space to its opposite, so the letters' integral has to change its sign as well, and it does so once for each letter that is turned.

**Theorem 1. For five letters, with the odd changes of places that stand as matter, a net hand and no anomaly at a special point:**

| letters turned, m | 0 | 1 | **2** | 3 | 4 | **5** |
|---|---|---|---|---|---|---|
| the measure | up to a sign | stands | up to a sign | stands | up to a sign | **stands** |
| further dimensions | 4 | none | 4 | none | 2, 4 | **4** |
| the force left | SU(5) | | the Standard Model's | | SU(4) and a charge | SU(5) |

*(Since then, B2098: as fields only the two ends of this table are there, none turned and all five. In between a field in whole multiplets leaves mirror images, or hands that do not add up.)*

**So with a measure on the history there is one way: all five letters are turned, and there are four further dimensions.** *Proof.* What stands is even in the letters where T leaves the product, on a form of degree one, and odd where it takes it over, on a form of degree two, with the other hand. The sum of the exponentials of the charges, with the hands as signs, is half of a product over all letters of (1 - e^x) and a product of (1 - e^x) over the letters turned with (1 + e^x) over the others. With charges that add up to nothing these are products of sinh and cosh of x/2. In four dimensions the parts
of degree one and three have to vanish. The first product begins with degree five. The second has m factors sinh, so its odd parts begin with degree m if m is odd, and there are none if m is even. So m is even or five. QED (`verification/one_turn.py`, to twelve dimensions, three to seven letters; sm3's program to sixteen, one to nine.)

*With the even half of the letters as matter, as the board has it, and the measure standing, it is the same but for two dimensions,* which one letter turned allows. (Where the measure does not stand the two differ: with two letters turned the even half has no number of dimensions, and with four turned only two.) *And five is the least number of letters that T has to turn for four dimensions, however many letters there are* (sm3).

**Then the turn once round both records does nothing, and what is left free is a field on the two records whose values commute,** B2087's, which no place feels.

## 2. One sign for all changes

**Theorem 2. Let the turn take everything to its opposite, every place, every difference and every letter. Then of the changes with constant numbers it leaves, at a point that it does not move, those that move a place just if they are odd, and those that move a letter just if they are even; and of the things, the products themselves, the even ones.** *Proof.* A change sends one generator to a product of k things that anticommute. The turn gives (-1)^k for the product and -1 for what is moved. So k is odd. A place is even, so the change is odd; a letter is odd, so the change is even. A thing with k factors gets (-1)^k. QED

> **What moves a place is matter. What moves a letter is the force, or a scalar. No thing can be matter.**

*[2026-12-26, M14: the last sentence does not stand. It rests on the rule that matter is what is odd, and B2098 has taken that down: it can be the outcome for a field and not its rule. The things, taken as a field with the history's own spin beside, are one whole family (B2083). So it takes the direction to have three, and no rule shuts the things out.]*

*So "matter is the changes, and not the things" is no separate choice here:* a thing with an odd number of letters is taken to its opposite and does not stand. (With m = 0 it does stand, and would be a fourth family; sm2, M45.)

## 3. What stands, and the price

*Odd:* the places' changes to 0, 2 and 4 letters, three times 1, 10 and 5-bar, of the one hand; and to 1, 3 and 5 letters, three times 5, 10-bar and 1, of the other. *Even:* the letters' 24 and 40-bar, and on the volume 5-bar, 45 and 15-bar, once each. **No odd change of a letter stands.** So the set of 43 states of B2085 is gone with the clause that kept it out, and there is one greatest set, everything.

**Three families or six.** The second half of the odd ones are the opposites of the first, in charge and in hand. As waves of their own they make six families. **To have three one has to say that a field is its own opposite** (sm3).

- *It can be said only here.* The opposite takes degree p to 3 - p and k letters to 5 - k, and T lets that through just if the measure stands.
- *The spins allow it:* seven directions and the history's own spin are each their own opposite up to a sign, and together truly.
- *It takes a half off the list:* matter is one field with all thirty-two products of the letters, and no even half has to be chosen.
- *Main's reason, for what it is worth:* a law of motion pairs a field with its opposite, and the measure pairs just degree one with degree two.

*(Since then, B2097: that all letters are turned is what a turn of three directions does, if letters are directions of a spin like the others; and what is its own opposite asks the turn to take an odd number of them over.)*

## 4. Without that wish: groups of changes

If T leaves the letters, B2085's clause can go in another way. *Changes can be done one after the other, and that is a change again;* so a list of changes that are there is a group.

**Theorem 3. Of the groups of changes, even and odd together, that leave the law and the measure standing, hold SU(5), and whose odd part has no anomaly as matter in four dimensions, one contains all the others: all the even changes and all the odd changes of the places, B2088's list.** *Proof.* The letters' odd pieces have the cubes 1, 6 and 9, and a 10 and a 5-bar on a direction one with opposite signs. So of the letters' at most the 5-bar can be made good, by one direction more with a 5-bar than with a 10. But that change takes a letter away, and done twice it leads from four letters on a direction to two; so every direction with a 5-bar has a 10. So no letter's odd change is there, and all the rest is one group. QED (`verification/greatest_group.py`: 10,280 kinds, 1,664 without an anomaly. The 43 closed up are 53 states with an anomaly, agy-exp.)

*The same for four and six letters, and not for three. Without the measure there are four greatest kinds and none that contains the others* (agy-exp).

## 5. Are the distinctions one?

| put in at its own place | with all five letters turned |
|---|---|
| the letters and the differences anticommute | this is the distinction itself |
| matter is odd, the force is even | the same |
| the turn done twice is nothing | the same at the two points; for the whole history it is still put in |
| the measure stands | three directions and five letters are eight odd things, an even number |
| matter has one hand | told by whether its number of letters is even or odd |
| a sort is there whole | follows |
| nothing runs along the turn | follows |
| matter is a change, and no thing | does not follow *(M14)* |
| **three letters and two** | **not the same, and it cannot be** |

**The turn can do either of two jobs.** *If it treats all five letters alike,* the whole adds up, and most of the list is one distinction. *If it turns two of them,* the Standard Model's force is there at once, and the odd changes that stand are one whole generation, three times, each state once *(but no field leaves just these, B2098)*: u, d, e and the neutral one with an even number of letters, Q and L with an odd one. That is what B2074 had put in by hand. But then the measure is lost, and the clause is needed again. **It cannot do both.** So what parts the strong force from the weak is a second distinction, and not the first one over again (sm3).

> **Two distinctions, and not seven or eight: odd and even, and three and two. Of the second nobody knows where it comes from.** *(M14: as a count of lines it saves one or none. What is one and the same is this: where all five letters are turned, the turn at a point is odd and even itself, and three lines come from that. That the measure stands and that a field is its own opposite are one line in two names. And that a still field cannot do both has a proof in one line: what leaves the known forces whole commutes with them, so that all its values commute and the two points hear the same.)* *(Two answers since. A turn that is nothing only when done six times makes both, with one family: B2094. And if a turn that is nothing when done twice does something to the letters, the line that gives five letters and four dimensions gives three and two as well: B2095.)*

## 6. What it costs

*Out:* that nothing runs along the turn (line 12 of `docs/THE_ARGUMENT.md` as it stood then), and that a sort is there whole (its line 15). *In:* that matter has a net hand, and that a field is its own opposite. *Said more strongly:* that the measure stands, on the history itself. **By sm3's rough count two for two, and nothing is saved.** What is won is that the lines hang together. **Strictly counted (agy-002, M159; in, row 2320): fifteen lines as before, or fourteen,** since that a field is its own opposite already shuts out two, six and ten dimensions, and that matter has a net hand need not be said. *The same count found that with two letters turned the two need not be chosen: B2095.* (It had it as the shortest of all as well; that has been taken down there.)

## What stands against it

1. That the measure has to stand on the history itself is a wish. Elsewhere one does with a measure up to a sign (sm3).
2. Six families, unless the one sentence is said.
3. *The one distinction is so rich because odd was put into the letters, the differences and the spins from the start.* That is one language used well, and no evidence that the world speaks it (sm3).
4. A turn that takes a letter to the opposite of another letter, in the other sense, has not been looked at; nor have fields whose values do not commute.

## Not claimed

That the measure must stand so. That there are three families and not six. Any number of nature.
