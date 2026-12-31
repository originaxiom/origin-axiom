# B2144 — All side by side: ten properties of every closed odd run up to a trace of sixty, and nothing goes together that is not the same in other words or plain arithmetic; and the shorter run with every piece is a line times a surface, with a pair beside its three

**Verdict: NEGATIVE, PROVISIONAL until a second hand has counted it,** for the question as it was put (sections 1 to 3: an exact table, with the shapes by number), **and one count that is PROVED** (section 4, by hand from B2080 and Riemann and Roch, exact). *Expected beforehand:* `verification/EXPECT_FIRST.md` (SHA-256 `d114b542a9f80aaf66e35259a43a5f1425d11507ecd82d05825b310daf2f6bba`, in P-1002 before any count) *and `verification/EXPECT.md`* (`66d6f5c8cdef72af91c7064b109caf7ebcde5e02443d6e981d45c8ebfeaa8b5c`, with the whole list and the three questions, before the table was made). **Section 4 read hostilely by the SM seat (M191, row 2733): it stands, by another way.** **The table of sections 1 and 2 has been counted a second time by main, by another way, and nothing differs** (section 5). *No other seat has counted the whole of it.* Data-free. **0 of 19.**

## The question

The builder's (row 2717): *is it there too, on the neighbours?* And the author's, on the same night: **is it looked at alone, or together with the rest of our mathematics, which might have what is missing?** One property at a time, nearly everything is common. So every run gets one and the same list, old things and new, and it is asked what goes together, and what shuts what out.

## What is put in

- The runs: all 199 closed runs of adds and exchanges with an odd number of exchanges and a trace up to 60, each once, up to turning round and reading backwards. Rows are the adds between exchanges: three ticks are 1, 1, 1; the run of B2142 is 3, 3, 3.
- The list of ten, fixed before: the three signs in a ring, or each kept; room for a sign; for a cube root; reads the same backwards; one step repeated; evenly curved when closed with the turn done twice nothing; what is left of the open shape after closing, and the way along which it is closed; the shortest ring; plain numbers (the runs that books call arithmetic); how often it meets itself and a fixed company.
- *One thing of the ten was let go for time and is said here:* the shortest ring in the closed shape was found up to a trace of 15 only, and is used nowhere below.

## Seen first

- **Swept** (2026-12-31): `VERDICT topic-sweep /(neighbour|other (knots|runs)).{0,60}(have|has|too)/: 0 of 1884 arcs on main match (none); 2 register rows match (DONE 1, QUEUED 1)`; `VERDICT topic-sweep /line times a surface/: 1 of 1884 arcs on main match (PROVED 1); 0 register rows match (none)`; `VERDICT topic-sweep /(reads? the same backwards|palindrom).{0,80}(three|cube|third)/: 0 of 1884 arcs on main match (none); 0 register rows match (none)`.
- *On record:* which closed odd runs are evenly curved can be read off the letters (B2080): one exchange never; three only if every row has two adds or more; five and more always. *All 199 obey it.* That exactly two are flat (B2068). What a run keeps (B2141 to B2143). How two runs meet (B2106; the physical seat's REGISTER, whose count is written again here).
- **Literature,** from memory: that a closed shape is smaller than the open one by pi^2 A / 2 l^2 and further terms, l the closing way and A the size of the end, is Neumann and Zagier (1985); which such bundles are arithmetic is Bowditch, Maclachlan and Reid (1995).

## 1. How common is what we use?

| | of the 199 |
|---|---|
| one hand | all (it is why they are odd) |
| the three signs in one ring | 70 |
| room for a sign | 129 *(the rest: it is the same as no ring)* |
| each of the three signs kept | 32 |
| room for a cube root | 88 |
| each sign and a cube root | 14 |
| the same, and evenly curved when closed | **4:** rows 1, 1, 1, 2, 2; 1, 1, 2, 2, 3; 1, 1, 1, 1, 2, 1, 2; and 3, 3, 3 |

*So 3, 3, 3 is not the shortest of its kind: 1, 1, 1, 2, 2 has seven adds and no ring.* The SM seat had both on its list (row 2712).

## 2. What goes together? Nothing that is news

Of 21 pairs of two-valued properties three are rarer than chance allows by the rule fixed before, and each has a plain reason:

1. *A ring and each sign kept* never go together: the one says that the signs are moved, the other that they are not.
2. *One step repeated and plain numbers* go together: both mean that all rows are alike.
3. *Room for a cube root is rarer on runs that read the same backwards:* 47 of 136, and 41 of 63 of the others. **It is arithmetic by threes:** of the 24 tables that turn over 12 have trace nothing, and of the 12 symmetric ones 4 (`two_checks.py`). A run that reads the same backwards is a symmetric one. *One in three is 45, and 47 are there.*

**Three ticks** are at the edge in four of five amounts (size for each add, size and way for each exchange, how often it meets the company for its length). *So is every run with all rows one, for each of them is the tick over again;* it is the edge of the simplest. That it is flat when closed was known. **3, 3, 3 is at the edge of nothing.**

## 3. What does closing cost?

*The closed line's question (P-1003), a first look, by number.*

- **134 of the 199 have no evenly curved shape at all when closed;** in that reading they pay all. *Three ticks are one of these and not an exception.*
- For the 65 others the first term of the books makes up some 69 parts in 100 of the spread between runs, and is never wrong by more than about a fifth (0.201 at the most).
- The rest is not said by the length of the way alone. *Books have further terms, with numbers of the open shape; whether these are all of it has not been tried.* **So nothing here says yet that the closing knows more than the open shape and the way.**

## 4. Yesterday's shorter run is an acquaintance from Christmas

The SM seat found that whoever does not ask for a ring has every other piece on a shorter run, rows 1, 1, 5 (row 2712); *with a true direction it was not counted, since three searches had not found its shape.* **There is none to be found.** The run is three ticks with four further adds at one place, L^4 F F F, and B2080 has its space since 25 December: **a line times a surface.** So the old theorem can be asked.

**Theorem.** *On rows 1, 1, m - 1, let a thing with a true direction hear a phase k/m, the same on both records. Then it has three light things of the one hand more than of the other, for every m from three on and every k. With no phase there are three and none. With a cube root, for m = 6, 12, 18, there are four and one.*

*Proof.* On the round picture the surface has two half-turns, which turn the line round, and two m-th turns, one the other's opposite, and a mirror that changes the two halves. Light is what stands still under the law on the product: still functions; bendings of the surface, sections of K K; and steps of the surface, sections of K, once as a direction of the surface and once with the line's direction. Each is counted by Riemann and Roch with its phase at the m-th turns and with or without a sign at the half-turns; the mirror takes one half; and the half-turn keeps it alone or with a step along the line, which settles the hand. The program goes through m = 3 to 24 and all phases (`a_line_times_a_surface.py`, exact). *For every m (Review 105):* K K has the degree 2 - 4/m and K the degree 1 - 2/m; at the two m-th turns a wave has to vanish, together, to the order 1 - 4/m for K K if 2 <= k <= m - 2, 2 - 4/m if k is next to nought, 2 - 4/m for no phase, and 1 - 2/m for K, 2 - 2/m for no phase; a sign at the half-turns takes one more from K K and gives one to K. So there are 2 and 1 bendings in the first case, 1 and 0 in the two others, and steps 1 with the sign and none without, none at all for no phase. That is four and one, three and none, three and none. QED

| rows 1, 1, 5 | of the one hand | of the other |
|---|---|---|
| no phase (L, e) | 3: the line, the surface's size, a bending | 0 |
| a cube root (Q; u, d) | 4 | **1** |

*That the difference is three for every phase is a test of the count and not news: it is said by the two special points alone (B2064).*

> **So with a true direction the shorter run has a light pair beside the three for every kind that hears the root, and 3, 3, 3 has none** (rows 2711, 2712). *With a sign in the place of the direction the shorter run is as clean as the SM seat has it.*

And its space has three free lengths (B2080), so three light things more that nobody asked for.

**All twelve phases, and the least run that is clean** *(the SM seat, row 2733, from the run's two words and by matrices, without Riemann and Roch)*. On rows 1, 1, 5 there is a pair beside the three just where the cone point carries 2, 3 or 4 sixths of a round: at a cube root alone, at a cube root with the sign that turns the line over, and at the two other signs; four phases with a cube root and another sign are clean. **On rows 1, 1, 2 every phase has three and none,** *main's program the same.* Its trace is six, it has room for a cube root, and whoever takes a true direction for the label needs no more: *it is the least run on which one hand, three whole families and the known parting stand together with nothing light beside them.* It is a line times a surface too, so that the three are of three sorts; it has three free lengths and no ring, and it does not rest alone (B2134). *And the evenly curved 1, 1, 1, 2, 2 is clean for all 24 phases that it keeps* (the SM seat).

*What the seat would add to the list of ten: is a run clean?* It parts runs that the ten do not. **And that each of the ten asks one run about itself.**

## What it comes to

*What the argument uses is common,* and in this list the pieces do not call for each other. **It is a no for ten properties of the runs, taken one run at a time.** Not in it: what a run does in the company of the others beyond a bare count (the physical seat's road); laws; anything that has a price.

*And one thing for how we work:* a question of last night had its answer on our own shelf, under another name.

## What the wall teaches

A run does not become ours by what it has. All that we have asked of runs so far are answers that countless runs share, and laying ten such answers side by side does not make them rarer than they are. *So either the choice of a run is no question that a list of properties can answer, or what counts is what runs do together.* And before a run is called new its name is looked up under every way in which we have written runs.

## What speaks against it

1. The list was main's. A property that nobody thought of is not in it.
2. Up to a trace of 60 there are few long runs. The shapes are by number and not proved.
3. *(Here stood that the phases with a sign more are not counted. The SM seat has counted them, below.)*
4. *Main had said that it expected no news, at three to one, and none came.* That is agreeable too, and no reason to believe it more.

## 5. Counted a second time, by another way (2026-12-31)

*The first count writes down words of adds and exchanges. The second writes down none.*

- **Which runs there are, and what each keeps:** a closed odd run of trace t is a table of whole numbers with determinant minus one, up to a change of the two records and up to reading backwards; and such tables are quadratic forms of discriminant t^2 + 4, which Gauss put into rings. *There are 199,* and the list of trace, signs, cube root, reading backwards and how often a step is repeated is the same, run for run (`second_count.py`). How often a step is repeated comes there from the units of the number field and not from the word.
- **The open sizes:** the greatest size over all ways to give angles to the layers (Casson and Rivin, with the angles of Gueritaud), without the first count's library. *All 199 agree to the last digit that the table keeps* (`second_sizes.py`).
- **How often a run meets itself and the company:** with the physical seat's own counter, `density.py` of its branch, copied here; *two of its functions have another name here since S315a, `check_` for `test_`, and nothing else is changed.* Its own controls are run by our test now, and its planted fault is caught. The same for all 199; *itself* for all with up to 24 adds (`second_meetings.py`).
- **Plain numbers:** not from a list in books but from the shapes, to 60 digits: just the six runs of the table have all their shapes in one field of the simplest kind (`second_plain_numbers.py`).
- *Which runs are evenly curved when closed* had two ways already, the number and the rule of B2080.

**Not counted again:** section 3, the way along which a run is closed and the size of the end. *And the same hand has done both counts.*

## 6. An eleventh property, and it does part them (2026-12-31)

*The SM seat had missed one thing in the list of ten: is a run clean, that is, has it nothing light beside its three, with a true direction for the label?* It has now counted it for the fourteen runs that keep each sign and a cube root, over all phases that each keeps (M196, row 2749).

| the room | of the fourteen | nothing beside the three |
|---|---|---|
| **evenly curved** (3, 3, 3; 1, 1, 1, 2, 2; 1, 1, 2, 2, 3; 1, 1, 1, 1, 2, 1, 2) | 4 | **for every phase,** 24, 36, 48 and 60 of them |
| a line times a surface (1, 1, m - 1) | 5 | for 6 phases of each; for the others a pair |
| two pieces along a torus | 5 | for some; *counted for one shape, the pieces far apart* |

**The pair is a change of shape of a surface in the room, and a room without one has none.** *So here two properties do go together.* It is by number for the curved ones, and for fourteen runs. The other way round it is not so: 1, 1, 2 is a line times a surface and clean (section 4). Whether every run is clean that is evenly curved like a saddle was asked then (P-1008): **with no phase always, with a phase on all 65 of the table, but by no law** (B2149).

*And a thing to mind for every count that asks for matter:* **a run and the same run read backwards have one room and two turns,** and on four of the rooms of two pieces their lists differ. The table above has each run once, up to reading backwards; what it lists does not change with that, and matter can.
