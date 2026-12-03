# Listening 37 — post hoc 2, committed before it ran (main, 2026-12-03)

**Why.** H69: the orbits that share a spectrum across leaves are one and the same action of the moves. In the one case
read (48 points, leaves 1 and 4 at mod 27), the move-preserving bijection fixed the coordinates divisible by 3 and
multiplied the units by -2. What is the map in general?

**The run** (`posthoc2.py`): for every class that crosses leaves, compare each orbit with the class's first and find
every move-preserving bijection between them. For each bijection, ask:
- (a) does it act coordinatewise by one function f of Z/N, the same for all three coordinates?
- (b) if so, is f multiplication by a single unit u on the units of Z/N, and the identity on the non-units?
- (c) which u occur?

**Expectations:**
- **PH3:** in every crossing class, every orbit has at least one move-preserving bijection to the class's first that
  acts coordinatewise by one function, as in the case read.
- **PH4:** each such f is a unit on the units and the identity on the non-units, as in the case read.

Both are guesses from one case, and either can fail.

0 of 19.
