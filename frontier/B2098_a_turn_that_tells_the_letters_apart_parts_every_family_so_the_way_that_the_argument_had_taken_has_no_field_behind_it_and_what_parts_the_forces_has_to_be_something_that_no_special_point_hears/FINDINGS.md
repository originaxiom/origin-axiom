# B2098 — A turn that tells the letters apart parts every family: from a field in whole multiplets of the letters' force whole families of one hand are left just if the turn does the same to all letters; so the way that the argument had taken has no field behind it, the two others have one and the same, and what parts the forces has to be something that no special point hears: a sign on the two records, or a part of the turn whose order is odd

**Verdict: PROVED** (three short theorems by hand, and by exact programs; data-free). *Found by a cold reader of Review 101,* who had been given `docs/THE_ARGUMENT.md` whole, with the arcs on which it stands, and had been asked to break it (2026-12-26). Main has proved it and run it with programs of its own. **Read hostilely by sm3** (M58, harvest row 2334; its expectations first, with its own code), within the hour of being public: *the main point is right, and holds for any law; two other sentences fell.* That with an axis there is one family holds for matter with one direction beside, and not with two (section 4). And a place for a sign that no special point hears is no gift of a history's (section 5). One row of the table had said too much, and that the first and the third way differ is a way of speaking (section 3). Main has made all of it again by its own program (`verification/what_is_carried.py`), the same; it is mended at its places. It takes away the way in which the page had read B2095; the theorem of that arc, on numbers of dimensions, stands. No run is picked. **0 of 19.**

## The question

A closed odd history closes along a turn, and the turn may leave the five letters as they are, or take two of them over, or all five (B2091). The argument had taken the second, since there the turn itself leaves the known forces, and one line gives five letters, two of them turned, and four dimensions (B2095). What stands was counted as *changes:* the odd ones are matter, the even ones scalars. **But B2085 had said of its own rule:** *"Odd and even are said of what stands. A field on the history has all degrees as soon as it moves, and so both parities; what it is then is not on this page."* Nobody had gone back to that. *Is there a field of which the odd changes are what is left?*

## What is put in

- A closed odd history with no axis; in section 4 one with an axis of order n.
- **Matter is a field on it:** forms of every degree with a direction beside, for each product of letters that it has; its law along the history is d + d*, and its hand goes by the degree (B2083).
- For theorem 2: it comes in whole multiplets of the letters' force, any of them, any number of each, and the turn may have a sign of its own on each.
- The turn does the same to the letters at both special points. *On a closed odd history that is so for every field on the records whose values commute* (B2087, theorem 1).
- *Not put in:* that there are five letters; that matter is odd; which multiplets.

## Seen first

- **Swept** (2026-12-26): `VERDICT topic-sweep /split multiplet|whole multiplet|multiplets? of the (whole|letters)/: 0 of 1838 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /field behind|both parities/: 0 of 1838 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /mirror (image|state|famil|twin|partner)/: 8 of 1838 arcs on main match (PROVED 8); 5 register rows match (QUEUED 5)` (another sense: a history and its reverse).
- **B2085** (what stands against it, 4: the sentence above); **B2091** (its table has the even half of the letters with two turned as *none,* and nobody asked why); **B2095,** section 3 (sm3: the line rests on what counts as matter); **B2087** (what sits on the records is felt at no place); **B2094** (an axis of order three).
- **Literature** (from memory): that a fold which parts the force parts the multiplets of matter with it is common knowledge about folded dimensions. There a family is put in twice, with unlike ends, or it sits at a point where the force is whole (Kawamura 2000; Hall and Nomura, Hebecker and March-Russell 2001). *So the theorem is no first. That it had not been laid beside B2095 is main's fault.*

## 1. When all that is left of a field is odd

The turn gives a form of degree p with a direction the sign (-1)^(p + 1), and a product of letters (-1) for each letter that it takes over. What is left has, for a product with an even number of turned letters, degree one, and for one with an odd number degree two, with the other hand; three times each.

**Theorem 1. All that is left of a field of matter is odd, degree and letters together, just if the turn does (-1)^k to every product of k letters that the field has.** *Proof.* What is left has p + 1 as even or odd as the number t of turned letters in the product. So p + k is odd just if t and k are even or odd together. QED *(For what is the same everywhere, as on three ticks, and at the special points. On a history with other waves a pair of both hands can stand beside these: a second fresh reader finds it on L L F F F, for what hears a sign that is minus one on the first record, four of the one hand and one of the other. Net it is three; and a pair can have a mass.)*

*So a field with all thirty-two products needs all five letters turned, and a field with the even products alone none or all.* And the law leaves no way round it: d + d* changes the degree by one and leaves the letters, so it leads from odd to even and back. A wave of matter that is not the same everywhere has its partner, of the same charge and the other hand, on the other side. **"Matter is what is odd" can be the outcome for a field, and it cannot be its rule.**

**With two of five letters turned the field with all products has mirror images.** Sixteen kinds are left odd and sixteen even, three times each. The odd ones are the three families; the even ones are the same charges with the other hand, to the last state (`verification/a_field_behind_it.py`). The argument had them on its list as scalars. As a field they are matter as well, there is no hand left in all, and by the page's own sentence, that whatever can have a mass has one, the families would go with them. *With the even products alone* u, d, e and the neutral state have one hand and Q and L the other, and the cubes of six times the charge add up to 96 and not to nothing.

## 2. What parts the letters parts the family

**Theorem 2. Let matter be a field in whole multiplets of the force on an odd number N of letters, N at least three, any multiplets, any number of each, the turn with a sign of its own on each. If what is left is whole families of one hand, net, each with every even product of the letters once, the turn does the same to all letters.** *Proof.* Write what is left as fields of one hand, and count for each charge how often it is there less how often its opposite is. A state of charge q in a multiplet counts with the turn's sign on q. That sign is a product over the turned letters and is the same for q and its opposite; what the multiplets have of q less what they have of its opposite does not change when two letters are exchanged. Now look at the N charges that take one letter away: a family has each of them once, as the product of the N - 1 other letters, and has their opposites, the single letters, not at all. So the turn's sign on the N charges is the same, and the turn does the same to all letters. *(If the turn takes an odd number of letters over, its sign hangs on the number of letters as well as on the charge; for each number the step is the same.)* QED

By ranks, exact, over all multiplets with up to six boxes: for three, five and seven letters a whole family can be left if none or all of them are turned, and for no other number.

> **A turn that tells the letters apart parts every family. What tells the hands apart has to be the same for all letters.**

*It holds for any law and for whatever is carried beside the letters* (sm3): in an odd number of directions a law has no net number of its own, and what is left of each charge, net, is read at the points that the turn leaves in place, where the letters' sign is a factor. Three things are needed and no more: whole multiplets, a force left with all the letters' charges, and points that are alike.

*Where it ends.* If the turn does different things at its two special points, a family can be had by putting every multiplet in twice, as the books do on a folded line; a closed odd history has like points for every field on its records whose values commute. Whoever puts states by hand where only the known forces are felt can mend any sum. And a field along the history that does not commute is one more way out, on three ticks two letters that follow the records as the units i and j: the turn takes none of them over at the one point and both at the other; but the weak force is gone with it (sm3).

## 3. The three ways

| the turn | the field | what is left | a field behind it? |
|---|---|---|---|
| leaves the letters | the even products alone, *which has to be said* | three families of one hand | yes |
| **takes all five over** | **all products, and the field is its own opposite** (B2097) | three families of one hand | **yes** |
| takes two over | any | no whole family: families with their mirror images, or hands that do not add up, *or, from 10 and 50 against 5, 15 and 45, one family with every charge doubled, which a sign does not hear (sm3)* | **no** |

**As far as matter goes the first two are one.** *A field with all thirty-two products that is its own opposite is told by its half with an even number of letters, freely; and to that half the turn that takes every letter over does what the turn that leaves them does.* What is a line in the first, that matter is the even half, is in the second what being its own opposite says. *And they are one altogether* (sm3). With all five turned no even change of a place stands and no odd change of a letter (B2091, theorem 2), and main had taken that for a difference. But by section 1 odd and even can be what comes out and not the rule. Say it by kind: what moves a place is matter, what moves a letter is one commuting field for each change, with forms of every degree. Then the same 129 are left in both ways, those that go to an even number of letters as functions in the one and on the volume in the other. *What is left of the difference is a sentence:* matter is the even half, or matter is all of it and its own opposite.

**What falls.** That one line gives the three and two as well: B2095's theorem says in how many numbers of dimensions a list of waves has no anomaly, and that is right; but the list belongs to no field, with a history or with a folded line (B2095, section 3a: the one family of a line with like ends is no field's either). *With it goes what `docs/THE_ARGUMENT.md` had taken for its middle.*

**What stands.** Five letters and four dimensions: with all letters turned a field is its own opposite only if four divides the number of further dimensions *(in odd numbers of dimensions nothing has a hand or a sum to ask for, so that they do not count; in two, six and ten no letter would be turned, and there the sums do not vanish)* **[for an odd number of letters. For an even number that is not so: four letters in two dimensions and six in six pass as well; Review 102, B2116]**, and of these exactly one is left without an anomaly just for five letters (what is left is every even product, all of one hand: B2082; `verification/a_field_behind_it.py`, three to nine letters).

## 4. A turn that is nothing only when done more often

With an axis of odd order n the turn has two parts: done n times it is a turn of order two, and the rest has the order n. **Theorem 3. With an axis of odd order, where every letter turns by an odd multiple of 1/2n, nothing that is left has a mirror image: a product of k letters is left with one hand if k is even and with the other if k is odd.** *Proof.* At the axis a direction turns by an even multiple of 1/2n, or not at all, and the space is turned over besides, which is n of 2n. So what is left with the one hand has letters that turn by an odd multiple, and what is left with the other by an even one; and k letters turn by an odd multiple just if k is odd. QED

*So the part of order two takes all letters over, and the hands hear only that part; the part of odd order may tell the letters apart.* **B2094's way, with an axis of order three, has a field behind it, and it is the only turn known here that leaves just the known forces and a whole family.** With one direction beside, it leaves one, and not three. With an axis of order four the second way has mirror images.

**With two directions beside, it leaves three** (sm3, M58; main again, `verification/what_is_carried.py`). What an axis does to the number of families is told by the trace of a third of a turn on what matter carries: nothing for a direction, and nothing times nothing for two.

| matter carries beside | three ticks, no axis | the same with an axis of order three: the tick closed flat |
|---|---|---|
| nothing | 1 | 1 or none, by the product of letters |
| one direction | 3 | 1 |
| **two directions** | 9 | **3** |
| two without order | 6 | 2 |
| an area | 3 | 1 |

*(For each product of letters; all waves counted, all of one hand.)* **So on the single tick, the shortest history of all, closed flat, matter with two directions is left as three whole families of one hand, and the turn itself leaves the known forces:** 60 of the 243 ways to turn five letters by thirds do. No sign on the records, no scalar with a value, no copies. *Against it, as sm3 says it:* nobody can say why two, since a change of a place has one; the axis is put in, and which letters carry the threefold part; and it was looked for, with the answer in mind. It is P-941.

**The second direction need not be one** (sm3, M59, row 2338; main again, `verification/the_tick_and_its_signs.py`). Two directions are three fields and have no reason. *But on the tick no sign on the two records stands alone: the tick takes the three signs in a ring, and a sign comes back after three ticks.* So a field with a direction and a sign is one field with all three of them, and on the tick closed flat it is just there three times; the ring and a direction are the same representation of the rotations. *And the axis is no wish of its own:* a sign can sit on the records of a history with an odd trace only if three divides the order of its axis. Matter sees three ticks then, and the force sees one, so that the turn's third can part the force. 45 changes of a letter stand there, two doublets that can give mass among them and no coloured triple. *It is the old three, of the three directions* (sm3), and nobody can say why matter should carry a sign.

**[2026-12-26, later: it is not one field.** sm3 has taken this back itself (row 2347), and main has made the correction again (`verification/the_sign_is_taken_up.py`). Matter has the history's own spin beside, and the own spin takes a sign on the records up: turned by one of its three units it gets just the sign that this unit does not feel (B2066 has it for three ticks). *With the own spin beside, the ring of the three signs is the three plain kinds, one of each; a direction and the ring are nine plain fields, three of each kind.* So a sign gives matter no label that the force could read, and no reason to ask for an axis. The counts stand, and for every closed odd history: with a direction and a sign that comes back, three whole families, net (main under seal, `verification/sealed/`, SHA-256 `75d0ed8c53370066411c02293630798204242677227ab3bba26e97ae446dd8bd`; agy-exp blind, M139, row 2344). *P-941 has no answer.*]

**On the single tick matter has to come in threes, if its turn leaves the known forces** (the SM seat's thought, row 2340; main again, `verification/three_to_make_one.py`). A plain field, with nothing beside, comes there in three kinds, by the third that the turn done twice gives it. With three letters of one third and two of another each kind leaves a part of a family, for instance L, e and a neutral state, or Q, or u and d, and no part adds up, nor any two. *The sums vanish just if the three kinds are there equally often,* for all 60 ways. A direction is one of each kind, and so is a sign on the records; that is why they do. On three ticks, where nothing is folded, each of the three is a whole family. **So a condition asks for a multiple of three here, the first that this record has** (P-919). *It hangs on nothing sitting on the axis,* and on matter being of one kind on the one tick and on the three (P-942). *[2026-12-26, later, read hostilely by sm3 (M60, row 2343): right, for one field with all products of the letters, and it does not hold the three. If the axis is made smooth, with the field inside, one plain kind leaves a whole family, and what was missing is bound there by the field itself. The known forces and three families are never on one history by this road.]*

## 5. What is left for the second distinction

**The first distinction is the turn's, and it is odd and even. The second, three and two, has to sit where no special point hears it.** Two places are known:

1. *In the part of odd order,* with an axis, and then there is one family (B2094).
2. **On the two records** (B2087). The two special points differ by the loop round both records, and on that loop every field whose values commute is nothing. *So a closed odd history has a place for a sign that parts the forces and leaves every family whole; a folded line has none,* its second end hears the sign, and on a box that is folded through its middle four of the eight points do. A sign needs a history whose trace is even; three ticks is one.

**But this is no gift of a history's** (sm3, M58). *An even number of the points hears any given sign.* *Proof.* Take small balls about the points away and fold. What is left is a space whose edge is one projective plane for each point. A letter's sign has a class there, whose square, added up over the whole edge, is nothing modulo two; and on each plane the square says whether the sign is heard. QED *So with just two points every sign, and every field whose values commute, is the same at both, on any space.* What is needed besides is that the space, folded and with the points filled in, still has a double cover. The box with one screw has four points and a sign that none of them hears. **What a history gives is that there are just two points, and that nearly every one has room** (B2087: all but two, if any phase will do).

**With all five letters turned and a sign that two of them carry on the records, on three ticks** (`verification/with_the_sign.py`):

- *matter:* every product of letters three times, the even ones of one hand and the odd ones, their opposites, of the other: three whole families. Those without the sign sit three times on a step along its own direction; those with it, Q and L, twice on a step along another and once on the volume along the third (B2087 has this table);
- *what moves a letter:* 129 changes, once each. Without the sign they are the same everywhere or ride on the volume; with it they sit on one step or two. Among them are the twelve of the known forces;
- *doublets that can give mass:* two, both on one step. Their coloured partners, two, ride on the volume: *no doublet shares its place with its partner* (agy-002 had this for the first of them, M162).

## What stands against it

1. **It is a theorem about fields in whole multiplets.** Whoever takes the changes as a list, and does not ask what a heavy wave of matter is, can keep B2095. Then it has no answer to that question.
2. That matter is what moves a place, and that a field is its own opposite, are put in. So is the sign on the records, and that two letters carry it and not four.
3. The special points are alike for fields whose values commute. Others have not been looked at.
4. Whether a space that is turned over asks something more of the whole, beside its points, nobody had looked (B2087, theorem 3); *since then two seats have, each by a road of its own, and find nothing for any number of families (rows 2337 and 2339).*

## Not claimed

That a sign is there. That matter is the third way's field and not the first's. Any number of nature.
