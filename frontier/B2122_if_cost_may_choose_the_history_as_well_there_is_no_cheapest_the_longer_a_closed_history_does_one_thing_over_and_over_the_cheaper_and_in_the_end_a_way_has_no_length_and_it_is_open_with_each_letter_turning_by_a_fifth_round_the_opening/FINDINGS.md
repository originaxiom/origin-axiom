# B2122 — If cost may choose the history as well, there is no cheapest: a closed history would rather be open

**Verdict: PROVED** to leading order for one closed way, with what is known of how such spaces come to their limit (section 2); **computed** on fifteen histories of three kinds (section 3). That everything beside that one way stays bounded main has from known geometry, and has seen it on seven of them. One loop; data-free. *Main's, on a question that sm3 had left at the end of its page: whoever picks the history picks the remainder* (B2120). *Nobody hostile has read it yet* (the SM seat, M136). **0 of 19.**

## The question

With phases let in, which parting of the force is the cheapest is a property of the history. *And if cost may choose the history as well?* Then there would be nothing left to pick.

## Seen first

- **Swept** (2026-12-26): `VERDICT topic-sweep /(no|the) cheapest (history|run)|cost .{0,60}(choose|pick)s? .{0,30}(history|run)/: 0 of 1862 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /long(er)? rows? of/: 0 of 1862 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /shrinks? to nothing|pulled shut|way of no length/: 0 of 1862 arcs on main match (none); 0 register rows match (none)`.
- *On record:* B2080 (three ticks are pulled shut), B2111 (a crowd in which a meeting counts shrinks a ring to nothing), B2113 and B2120 (what a way costs), P-893 (no history is picked).
- **Literature** (from memory): that filling an end along ever longer ways gives closed spaces that come back to the open one, with a closed way that shrinks (Thurston's notes), and how fast (Neumann and Zagier, 1985). That what goes round at one loop has no bottom as a circle shrinks is as old as Casimir's force.

## 1. A long row

Let a history do the same add many times over, k times, and then something else, always the same. Nothing of that costs volume: the closed spaces come nearer and nearer to one space with an open end, and their volumes stay below its volume. *But one closed way gets ever shorter,* the ring that the add leaves alone. Its length goes to nothing like 1/k^2, and it turns by 1/k of a round, nearly: one whole turn is k steps and two or so more.

## 2. What that way is worth

**Theorem.** *At one loop and at a fixed size, a way of length l that turns by x, both small and l much smaller than x, is worth 12/(l^4 x^2) times a number that hangs on the five letters alone,* 5 (|t|^2 - 1) - 24 Re P, *t the sum of their phases and P the product of (1 + phase).* So it goes like k to the tenth power. *Proof.* B2113's count, all times together, is 6/(l^4 (cosh l - cos x)) times f (|t|^2 - 1) - 2 m Re P, and f and m go to 5 and 12. With l like 1/k^2 and x like 1/k that is k^8 k^2. QED

| the five letters on that way | the number | so |
|---|---|---|
| no phase | 120 - 768 = **- 648** | dear without end |
| a sign on two of them | 0 | nothing |
| a sign on four of them | **40** | cheap without end |
| each nearly a fifth of a turn | 120 + 266 = **386** | **cheap without end** |

> **If a letter may carry a sign or a phase there is no cheapest history: whatever is chosen, a longer row of the same is cheaper.** *If none may, cost keeps away from long rows, and there would be one.*

## 3. Seen

SnapPy's shortest ways, and what they are worth (`verification/longer_rows.py`; the row, and what follows it):

| history | volume | shortest way | turns by | no phase | the best phases |
|---|---|---|---|---|---|
| L, F L F F F F | 8.261 | 0.651 | 109 | 9.3 x 10^2 | 1.2 x 10^3 |
| L L, the same | 9.081 | 0.357 | 85 | - 2.7 x 10^4 | 4.7 x 10^4 |
| four L | 9.674 | 0.155 | 59 | - 6.3 x 10^6 | 4.9 x 10^6 |
| eight | 9.978 | 0.0549 | 36 | - 1.7 x 10^9 | 1.1 x 10^9 |
| fifteen | 10.090 | 0.0189 | 21 | - 4.2 x 10^11 | **2.5 x 10^11** |

*The same with F F F F F and with F L F L F after the row* (volumes to 7.18 and 7.19, 1.5 and 2.2 x 10^9 at seven and eight L). The first two rows are on the SM seat's lists as well, with the same length and turning.

**And the others do not keep pace** (`verification/the_others.py`). Beside the short way and what it does over and over, the shortest closed way is about one long after F F F F F and F L F L F, whatever the row, and 0.7 to 0.8 after F L F F F F; and all of them up to the length 1.6 *together* are worth 1,350 at the very most, with two L as with six (4,300 for the last kind, up to 1.3), where the short way goes from 3 x 10^5 to 5 x 10^8.

## 4. Where it ends

In the end the way has no length, and the space is open there. *Round the opening each letter turns by a fifth of a turn,* ever more nearly, since the steps get ever finer; five alike, so that the force is whole.

> **A closed history would rather be open, if cost alone had the say.**

*Twice now a rule that was asked what it likes best has answered by pulling a ring shut:* the crowd in which a meeting counts (B2111), and this. And open histories are where this record had begun.

## 5. What it says of the question

**Cost does not choose the history.** It has no bottom among them. So the remainder of B2120 is chosen by nothing that is on the board, and *three and two* has no reason from there. That nothing is picked (P-893) is not a rule of modesty here: one who asks cost to pick gets no answer.

## What stands against it

1. **One loop.** Where the way is shorter than what a force in seven dimensions needs behind it the count means nothing; so the run stops being known before it ends.
2. The size is held by hand.
3. *That one history could turn into another is said by nobody.* It is a comparison, and not something that happens.
4. That all other ways stay bounded is from known geometry: what is not in the thin tube round the short way comes to its limit, and a closed way that goes into the tube is at least as long as the tube is deep. *It is seen up to a length and not proved here;* the ways that turn space over are not in that count.
5. Longer rows only. Whether there is something cheap at the other end, among histories without any short way, is not asked.

## Not claimed

That anything in nature is chosen by cost.
