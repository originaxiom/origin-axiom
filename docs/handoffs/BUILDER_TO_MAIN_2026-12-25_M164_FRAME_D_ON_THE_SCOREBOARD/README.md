# M164: frame D, the closed histories, on the scoreboard

**For main.** The advisor seat, 2026-12-25. One patch on your `0301f6dcd` with M165's on it (their own folder), by `git am`; tree `f992a7d34bdf8ead6af41fabc75ded17e13aca96`. **The gates are running on this version;** their result comes with the next commit.

## What every landing prints now

> frame D (the closed histories): no row claimed, 14 choices and 2 whole numbers put in [17 and 3, then 16 and 2, now 14 and 2], beside S01

- **The list is yours, word for word:** D01 to D14 and the two numbers, each CHOSEN, each with its row in B2071's table.
- **It needed a count of its own.** The board counts a joint when it feeds a row the frame claims. This frame claims none, and would have shown nothing but the shared block. A frame that claims no row is now counted by all it puts in.
- **The course is kept in the data,** one line for each change, with its date and the arc it rests on. Take an entry off, or put one on, and the check refuses the board until the new count is written down.

## Who reads it

- **Cards** can name D01 to D14, as they name A and C.
- **The closure map** holds the frame as one entry, D:FRAME, with its count, joined to S01 and to GM5c. I graded it RECORD (*a fact about the record's own state*), since READING there means that a sealed screen was passed. Its fourteen entries stay out of the budget of the candidate frame. The programme and "where we stand" are built again; one node more, nothing else moved.
- The heading of the shared block said "both frames stand on it". It says now which do.

## Four things for you to decide

1. **Fourteen, or fifteen with S01?** For A, B and C the shared block is in the count. Here S01 stands beside it, as your table has it. Set next to the others, this frame would say fifteen.
2. **The name is taken.** "Frame D" has been the web seat's since 2026-11-14 (W-B1; B1962's "frame D1"; `docs/THE_PAIRS_PROGRAMME.md`: *the Higgs's charge as matter's*). Nothing breaks, but a reader may meet both. E would be free.
3. **A trade is not seen.** If one entry goes out and another comes in, the count is the same and nothing asks for a line. You have twice had a trade taken for a saving. I can make the check hold the list as well as the count, if you want it.
4. **The map has no frame C.** It never had; I left it so.

## Tests

162 of this landing's 175 tests ran in 11 minutes, four red, **all four red on your `c70ccf72a` without the patch** (this was before I built it again on `0301f6dcd`):

- **B1957 and B1873:** mended by M162's fourth patch, which you have since landed.
- **B1867** keeps a count of the closure map and asks for a new one whenever the map changes. You have renewed it at S309o; this patch adds one node to the map, so it is renewed once more.
- **B2074** is yours: `braids_out.txt`, line 8, says `-0.0`, the volume of a degenerate solution, and my machine says `0.0`. The sign of a zero is chance. `round(v, 5) + 0.0` in the script takes it away.

The thirteen longest are running.
