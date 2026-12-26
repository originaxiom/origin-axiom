# B2109 — Disturb the sizes, and they come back by the tones of the surface

**Verdict: PROVED** for closed evenly curved surfaces, to first order, in three ways (sections 2 and 3, which share one step that is borrowed, and section 3a, which does without it), **and tried by counting on a closed surface** (section 3a), **and found blind by agy-exp,** by hand and before any run (M143, row 2390); **computed** for the rings of l and r, which live on a surface with a hole (section 4). *Its parts are known; main has not found the formula itself in print, in ten searches.* Data-free. No history is picked.

![Five parts of a disturbance that come back, going to one fifteenth, 1/28, 1/45 and 1/66 twice; and along nine rings what comes back lies on the forms of weight 12 and 16](figures/the-sizes-ring.svg)

*Why it was asked.* B2107 lets sizes find themselves: a size is how often one is met, and the large are rare. That one always gets there, and that there is one set only, was computed there and not proved. **What does the rule make of a small disturbance?**

## Seen first

- **Swept** (2026-12-26): `VERDICT topic-sweep /minus two over|given back|gives back|comes? back .{0,20}(multiple|times itself)/: 1 of 1849 arcs on main match (PROVED 1); 1 register rows match (QUEUED 1)`, the arc about something else and the row P-958, this question; `VERDICT topic-sweep /tones? of the surface|Maass|Selberg (zeta|trace)|holomorphic form/: 17 of 1849 arcs on main match (NEGATIVE 4, OPEN 2, PROVED 11); 7 register rows match (DONE 3, QUEUED 4)`, which are on the waves of the one knot's space and of the level-5 curve (B1912), none on sizes; `VERDICT topic-sweep /linear response|critical exponent|universality|irrelevant (operator|direction)/: 9 of 1849 arcs on main match (NEGATIVE 2, PROVED 7); 3 register rows match (DONE 2, QUEUED 1)`, none on this.
- **Literature** (searched on the web, 2026-12-26; extracts, but for the first). *Nearest,* and read: the crossings of two closed ways on the surface of all shapes are a sum over its waves and forms, of the products of their sums along the one and the other, with the shares of the turns as in section 3 and the odd ones left out (Jung and Talebizadeh Sardari, Algebra and Number Theory 17, 2023; their 4-3 and 5.8). They need bounds, and do not say what each wave weighs in the whole. How the measure that counts closed ways changes with the metric (Katok, Knieper and Weiss; Schapira and Tapie); the crossings of two metrics to second order (Fathi and Flaminio 1993); the sums of forms along closed ways by crossings and their angles (Katok 1985; so in arXiv:2203.08526); the waves and forms as what a certain rule for the letters l and r leaves alone (Mayer; Lewis and Zagier, arXiv:math/0101270). *That a disturbance comes back as - 2/L of itself was found in none; it may stand in one of them in other words.*
- *Disclosed:* main wrote formula and forecast down under seal before the first run (`verification/sealed/HOW_THE_SIZES_COME_BACK.md`, SHA-256 0f2cc08fab94f694e2c0622f1b75626ccc8f7de6f0757a03d7a2073dabcb9296). **One number in it is wrong** (section 4).

## 1. The question

On a closed surface that is curved the same everywhere, by -1, the lengths agree with themselves: the length of a ring c is how often all others cross it, each counting by e to the minus its length (B2107, section 2). Now let every ring be a little off: c gets its length and e times the integral of a function u along it. *The rule is applied once. What are the new sizes?*

## 2. The answer, by the chance to be met

**Theorem 1.** *Let the disturbance be a function u of the place, with mean nought. After one use of the rule the size of c is its length and e times the integral of w along c, where*

> **Laplace (w) = 2 u.** *A wave with the eigenvalue L comes back as - 2/L of itself.*

*Proof.* (a) *The crowd.* Ways that go where u is large have become larger, and count less. To first order the density of the crowd at a direction v changes by - e times the integral of u along the whole way through v, both ways to the end (linear response; Ruelle). *(At a single direction that integral need not settle, and the theorem speaks of what is smooth: it is meant for what is added up over the surface, as in (b). Section 3a does without this step.)* What is the same for all goes into the one number for all.

(b) *Who meets c.* So the size of c changes by - e pi/2 times the integral over the surface of u(x) N(x), where N(x) is how often, in the mean, a way through x in a direction taken at random meets c. *(The factor is the one with which the undisturbed crowd gives the length.)* Unroll the surface round c, so that c is the only closed way. There a way meets c once or never, and N(x) is the chance of it.

(c) **The chance to be met is harmonic.** A way through x misses c if both its ends lie on one side. The chance to end in a given piece of the edge is harmonic in x (known), and so N is, on either side of c. At the distance r it is 2/pi arctan(1/sinh r): it is one on c, and falls off on both sides with the slope 2/pi. So Laplace (N) is nought off c, and on c it is a kink, - 4/pi.

(d) By Green's rule the integral of u N is half that of w Laplace (N), and that is - 2/pi times the integral of w along c, *and besides there is what is left at the far edge.* N falls off no faster than the unrolled surface widens, so that this is, on either side, 1/pi times the length of c times the mean of w and of its slope along the line at the distance r, as r grows. **That mean dies out, and here it is needed that the surface is closed:** w is a sum of waves with L above nought, and what a wave becomes when it is made the same along c solves ((1 + x x) F')' = - L F, whose even solutions all go to nothing. With (b) the size of c changes by e times the integral of w along c. QED *[2026-12-26: the edge was left out here; sm2 found it, M62. On a surface with a hole nothing in this proof takes care of what goes out into it. (Here stood that the low waves are what is in the way. They are not: the mean dies out for every L above nought, and closed surfaces have low waves as well; Review 102.)]*

*So the answer to a disturbance is a potential, and the disturbance is its source.* *((b) to (d) are exact; main had done them by angles and distances first, and `verification/pull.py` has those numbers. (a) is a theorem of others for smooth disturbances on closed surfaces.)*

## 3. The answer, by turns

A disturbance may hang on the direction as well as on the place. It falls apart into kinds, and that list is known: what is the same everywhere; waves, with L above nought; forms of weight 2k, k = 1, 2, 3 and so on, with L = - k (k - 1).

**Theorem 2.** *What turns round with the direction, so that it changes its sign if the way is gone backwards, is gone after one use of the rule. Of all else each kind comes back as - 2/L of itself. For the forms this is*

> **2 / (k (k - 1)),** *and only k even are there.*

*Proof (agy-exp, by hand; the folding in (c) is main's).* (a) The rule does the same everywhere, so it gives each kind back as a multiple of itself, if a line can hear that kind in one way only. *And so it is.* Turn the direction round once on the spot, and count how often the disturbance turns, m times. A line goes on by itself, and therefore what it hears of m + 2 turns stands to what it hears of m turns as a(m+2) : a(m) = (L + m (m + 1)) : (L + (m + 1)(m + 2)); odd and even numbers of turns know nothing of each other; and a form begins with m = k.

(b) A meeting counts by |sin| of the angle. So it does not hear odd numbers of turns at all: *it does not matter to a meeting in which direction one goes.* Even numbers it weighs by 1/(1 - m m).

(c) Let T(m) = a(m) (L + m (m + 1))/(m + 1). By (a) T(m) - T(m-2) = 2 L a(m)/(1 - m m). *So the sum of all that the meeting hears folds up,* and only the ends are left: A/L for a wave with a(0) = 1, and A/(2 L) for a form with a(k) = 1, where A is what m a(m) goes to.

(d) The crowd answers by minus the time for which the disturbance goes with itself along the way. For a form that is the integral of cosh(t/2) to the power - 2k over all t, and it is 4/A; for a wave it is 2/A. The product is - 2/L both times. QED (`verification/by_turns.py`: six forms and four waves.)

**What comes back whole?** L = - 2, k = 2, and nothing else. *These are the changes of the surface's own shape.* Evenly curved shapes all agree with themselves, and so they have to come back whole; nobody had asked for this check.

> **What can be bent is what comes back whole.** *(sm2 had said it the other way round, of B2107: ask first what cannot be bent; M60.)*

*So near the evenly curved shapes there is no other set of sizes that agrees with itself by this rule, to first order.* *(By this rule: with a cost for each letter beside the size there is one for every such cost, M60.)* And if one goes a small part of the way at each step, all else dies out, each part at a pace of its own: at 1 + 2/L for a wave, at 1 for what only turns with the direction, at 1 - 2/(k (k - 1)) for a form. The low waves overshoot: with L₁ for the lowest the part has to be smaller than 2 over 1 + 2/L₁.

## 3a. A third way, which needs no borrowed answer of the crowd, and a trial by counting on a closed surface

*Both are a cold reader's (Review 102), who had been given the road to sizes whole and asked to break it.*

**A third way.** Take any surface that is curved the one way, even or not, and count each ring not by its length but by how much neighbouring ways part along it, the sum of U with U' = - K - U x U. Then the crowd meets every ring as often as that ring is long there (known: Bowen, Ruelle and Bonahon together; the SM seat had it as the reason behind B2110). *So the rule takes the sum of U to the length, exactly.* Now stretch the evenly curved surface by 1 + e w at each place. Its curving is - 1 + e (2 w - Laplace(w)), so U is 1 and e times something whose sum along a ring is half of Laplace(w) less w; and with the length, which has grown by the sum of w, **the sum of U has changed by e/2 times the sum of Laplace(w), and the length by e times the sum of w.** That is theorem 1: a stroke u = Laplace(w)/2 comes back as w. QED

**A trial by counting.** *Until then nobody had tried the theorem on a surface for which it is proved.* On the closed surface that is made of an octagon with angles of 45 degrees, its opposite sides joined, there are 23,764 closed ways up to the length 12.5. Disturb the sizes round one place, count who crosses whom, and use the rule once: what comes back is **1.015 +- 0.036** times what the theorem says, over sixty ways and six places, 1.017 +- 0.031 and 1.026 +- 0.046 in two other trials; and the ways cross one another as often as they should, to two in ten thousand (`verification/closed_surface.py`, the reader's program, gone through by main, put into one file and run again).

## 4. The rings of l and r

They live on the surface of all shapes, which has a hole and two points where it is folded, and there the theorems are not proved. *But they say numbers.*

**Nothing comes back whole.** This surface cannot be bent: it has no form of weight four that dies out toward the hole. *(There is one that does not. It would open the hole or close it to a point, and it gives a run of m letters something like m times m: no small disturbance.)*

**Make l dearer and r cheaper, and it is gone after one use.** agy-exp had said *nought* before it ran anything; and so it is, for all rings: *a ring gone backwards has as many r as it had l, is as large, and crosses every other as often, so that the two take each other away* (six by `verification/turned.py`; agy-exp on 3,818).

**What the order alone can hear comes back in tones.** Make l l r l r r dearer and its reverse cheaper: this is the least ring that can be told from its reverse (B2102). The forms of this surface begin at weight twelve, Ramanujan's; with k even there are those of weight 12, 16, 20 and two of 24. Among them are the waves that change their sign in a mirror, and they come back with the other sign; the first has L = 91.14 (`verification/come_back.py`):

| runs of up to | 7 | 9 | 11 | 13 | 15 | 17 | 19 | the formula |
|---|---|---|---|---|---|---|---|---|
| the first | 0.0795 | 0.0751 | 0.0715 | 0.0694 | 0.0682 | 0.0676 | 0.0673 | 1/15 = 0.0667 |
| the second | 0.0388 | 0.0405 | 0.0396 | 0.0384 | 0.0375 | 0.0369 | 0.0365 | 1/28 = 0.0357 |
| the third | 0.0221 | 0.0248 | 0.0248 | 0.0244 | 0.0240 | 0.0235 | 0.0232 | 1/45 = 0.0222 |
| the fourth | 0.0143 | 0.0180 | 0.0178 | 0.0170 | 0.0164 | 0.0162 | 0.0160 | 1/66 = 0.0152 |
| the fifth |  | 0.0160 | 0.0165 | 0.0164 | 0.0163 | 0.0159 | 0.0157 | 1/66 = 0.0152 |
| the first with the other sign | - 0.0152 | - 0.0151 | - 0.0174 | - 0.0190 | - 0.0200 | - 0.0206 | - 0.0209 | - 0.0219 |

*No tone stands at 1/36 or 1/55,* where k would be nine and eleven. **Main's sealed forecast had 1/36 in its list; it is wrong,** and theorem 2 says why: with k odd they turn round with the direction. agy-exp had it right before its run.

**And it is those forms.** Take the sum of the form of weight twelve along each ring, in the direction of the ring, *and of it the part that changes its sign when the ring is gone backwards* (the imaginary one; the real one belongs to the other side, what l and r have in common), and beside it what the rule gives back of the tone at one fifteenth, for nine rings (`verification/along_the_rings.py`):

| | llrlrr | lllrlrr | lllrrlr | llrlrrr | llrlrlrr | lllrlrrr | llllrlrr | lllrrlrr | llrrlrlr |
|---|---|---|---|---|---|---|---|---|---|
| the form of weight 12, along the ring | 1.0000 | 1.3960 | - 1.3960 | 1.3960 | 1.1746 | 1.7956 | 1.5866 | 0 | - 1.1746 |
| **what comes back as 0.0676** | **1.0000** | **1.3973** | **- 1.3973** | **1.3973** | **1.1788** | **1.7896** | **1.5902** | **0** | **- 1.1788** |
| the form of weight 16, along the ring | 1.0000 | 0.9889 | - 0.9889 | 0.9889 | 1.1864 | 0.6340 | 0.9121 | 0 | - 1.1864 |
| **what comes back as 0.0369** | **1.0000** | **0.9896** | **- 0.9896** | **0.9896** | **1.1905** | **0.6268** | **0.9093** | **0** | **- 1.1905** |

*(Runs of up to seventeen letters; the first ring is set to one. lllrrlr is the reverse of lllrlrr, and lllrrlrr is its own. The third tone is not at rest yet at seventeen, and is left out.)*

*What went in was which letters stand crosswise in two rings, and that the large are rare.* The surface is in the crossings (sm2, M60), and its forms are in the surface; two of them are read off here, a third nearly, and the others have their names from what one knew (sm2, M62).

**What l and r have in common** is the other side: there the forms are once more; the first comes back as much as its partner here, and the next is seen only where the runs are short. *But the most comes back with the other sign,* and more and more of it the longer the runs that are let in: - 0.25, - 0.31, - 0.37, - 0.43, - 0.48, - 0.53 for runs of up to 5, 6, ... 10. That is the hole. Waves go into it as low as L = 1/4, so that this has to end at - 8. If no run is cut one may therefore go only a part of the way that is smaller than two ninths (agy-exp). B2107 went a third; that does no harm as long as the runs are cut, by main's reckoning up to thousands of letters. *(sm2, M62: that is how a wave rings in a box as wide as the logarithm of half the longest run; with no free number that gives - 0.24, - 0.31, - 0.37, - 0.43, - 0.49, - 0.55, and says 3,700 letters.)*

## 5. Four kinds of size, and one question

*This is a reading.* B2108 sorts sizes into four kinds, and sm2 has said that the kind belongs to the theory and not to the size. One question stands behind the four: **disturb it a little; how much comes back?** *[2026-12-26: sm2 has gone through the table row by row (M62). **Only one row is sure, the one that says all of it.** Whether something is pulled or pushed is sure as well; how much is no property of the size, since it hangs on how a meeting is weighed (What stands against it, 3). And the first row was wrong: make l dearer and r cheaper, and nothing comes back, and yet those sizes are not locked, the rule has only not heard the stroke. So the question that carries is* does all of it come back, *that is, can it be bent.]*

| what comes back | | the kind (B2108) |
|---|---|---|
| nothing, at once | the rule has not heard it | *no kind of its own;* a locked size has no small disturbance at all |
| a part, or it overshoots and settles | it is pulled back | finds itself |
| all of it | nothing pulls | stands, at any value |
| all of it to first order, and a little more or less in the next | *at first order not to be told from the row above* | slides |
| more than there was | it runs away and has to be held | *a fifth, which B2108 has not;* a case of it is every bending, if a meeting counts (B2111) |

*In books on matter that changes its state disturbances are sorted just so* (Wilson; extracts in arXiv:hep-lat/9402020 and cond-mat/9309047), and there too the numbers that come out with nothing put in are of this sort: **not how large a thing is, but how much of a disturbance comes back.** Of the fifth kind is, in books, the size of the one thing that gives mass (from memory).

**And how many sizes stay free is then a count: in how many ways the thing can be bent.** In none for the surface of all shapes, in two for the surface with one handle and one hole (sm2 and the web seat), in 6 g - 6 for a closed one with g handles, g from two on.

## 6. What main hears in it

*This is a reading, too.*

1. B2107 stands more firmly: its sizes are not one set among many near by.
2. *The sizes and the tones of one surface are two sides of one thing.* That is old (Selberg). Here one sees it happen: push the sizes, and they ring.
3. *What comes back needs no unit,* and nothing has been put in for it: **one fifteenth** of the disturbance that dies last on the surface of all shapes. It is a number of mathematics.
4. *How strongly is it pulled back?* In books that is what a weight is: a wave weighs nothing where nothing pulls, and little where little pulls. *So what weighs nothing is what can be bent.* Whether what is light is what can *almost* be bent is asked in P-959; nothing here answers it, and *almost* is a word for how much.

## What stands against it

1. *First order only, and closed surfaces.* Section 4 is computed with runs that are cut off, and the last tones are still up to six in a hundred off with runs of up to nineteen. That one gets there from far away is not shown.
2. (a) of theorem 1, and with it (d) of theorem 2, is a theorem of others, for smooth disturbances.
3. **The multiples hang on each meeting counting one.** If a meeting is weighed by its angle the sizes stay the same (agy-exp, row 2386), and what comes back does not. *Only the bare count knows no shape beforehand.*
4. Both that have gone through it had the same books in their heads. *sm2 has read it hostilely (M62): the formula stands; a step was missing in the first proof, and the table of section 5 had promised too much; both are mended at the place.*
5. *(A push that stays, and not a stroke, has its own page: B2110.)* Section 5 sorts; it explains no size in nature. It is mathematics of surfaces, and that anything in nature rings in this way is not said.

## Not claimed

That the formula is new; that one fifteenth is a number of nature's, or that a pace is a mass.
