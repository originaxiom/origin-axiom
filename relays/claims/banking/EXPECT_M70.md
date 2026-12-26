# EXPECT_M70 (sm3, 2026-12-26): which parting of the five letters is the cheapest? (P-966)

By hand, before any run and before any list is opened. Read: the card, my own M69, B2066 as I read it for M67. Main's sealed answer, the row P-966 and the notes on it not read. No data.

**How a parting enters.** Every letter has a sign on every way. Let t be the sum of the five signs on a way.
- *The force* counts t t - 1 there: 24 if all agree, 8 if t = 3 or -3, 0 if t = 1 or -1.
- *Matter,* all products of the letters, counts the product of (1 + sign) over the letters: **32 if all five are plus, and nothing otherwise.**

**1. The heaps.** A field that is its own opposite takes a product of letters into the product of the others. So on the records the five signs multiply to plus: an even number of letters carries a minus. One sign: 5, 4 + 1 (the four carry it), 3 + 2 (the two carry it). Two signs (then there are three): also 3 + 1 + 1, 2 + 2 + 1, 2 + 1 + 1 + 1. Six kinds in all, fourteen ways.

**2. The cost.** Sort the ways by their record: the even ones, and the three others. In each class a parting takes either everything (24 of the force and 32 of matter) or no matter and 8 or 0 of the force.

| | the three classes |
|---|---|
| 5 | all, all, all |
| 4 + 1 | all, 8, 8 |
| 3 + 2 | all, 0, 0 |
| 3 + 1 + 1 | 0, 8, 8 |
| 2 + 2 + 1 | 0, 0, 8 |
| 2 + 1 + 1 + 1 | 0, 0, 0 |

*So 3 + 2 and 4 + 1 rid themselves of the same matter, and 4 + 1 keeps more of the force.* **As long as the force pulls on the ways with a minus, 4 + 1 is cheaper than 3 + 2, on every history.** A short way of any turning pulls (3 + 2 cos is at least 1). So I expect:
- 3 + 2 is never the cheapest;
- 5 is the cheapest where matter does little on the ways with a minus;
- 4 + 1 (or 3 + 1 + 1, with three signs) where a very short way that turns little can be given a minus: there it pays to be rid of matter's push.

**3. For 3 + 2 to win** the force's part on the ways with a minus must come out below nothing. Matter in fives cannot do it, being all or nothing. What could: fermions that go as the force does (24 of them, with t t - 1), enough to outweigh the force; or scalars in fives, which count t and so tell 1 from -3: if their five is plain they favour 3 + 2; if it carries the sign so that its doublet alone is light, they favour 4 + 1.

**What would undo it:** a history on which the force pushes on the ways with a minus.
