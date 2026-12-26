# M71: a crowd asked with a history's own sizes (sm3, hostile, 2026-12-26, on B2114, P-967)

**The theorem stands, for rings that cross themselves and for a surface with a hole. But it says less about the history than its title does. It never uses the history's space: any count that the run does not change comes down to the same two weavings, also one made with no space at all. The table is the theorem, seen through a way of counting letters, and not covered by it as written, since there ever more rings are let in. On my closed histories the crowds lean toward the weavings of their own runs and do not settle.**

Expectation first: EXPECT_M71.md, c715fc81f, public before any run. Read: B2114's FINDINGS on main; its programs and outputs not opened. My own programs: `two_weavings_asked.py` (rings up to 12 letters), `closed_asked.py`, and `crossings.py` for both. Both exit 1 under `--control`. No measured number. 0 of 19.

**Wrong in my expectation:** I expected nothing like it on the closed histories. There is a lean (section 3). And with b counted as three letters I had named the steps 4, 7, 11; those of the forward runs, 5 and 9, are there as well.

## 1. Is the theorem right?

**Yes, for finitely many rings.** Tried on the ring a and on three that cross themselves (a a b b, a b a B B, a a b A b; a great letter is the way back), on the surface with a hole. With one to eight runs each way the crowd of the ring a is off by 17, 8.8, 4.7, 2.8, 1.6, 1.0, 0.6, 0.4 in a hundred, and the others go the same way. *Each run takes off a factor K.*

*The hole does no harm.* The ring round it crosses nothing and counts for nothing. And a run keeps that ring, so it never winds another ring round the hole more often than it was.

**Three things are narrower than the page says.**

**a. The space of the history is not in the proof.** What is used is that a ring and what the run makes of it count alike. I counted each ring by 9 to the minus the fewest letters that any number of runs can bring it to. *That is made of words alone, with no space and no size:*

| letters let in | 2 | 3 | 5 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|
| counted by the tick's sizes | 11.9 | 7.2 | 4.5 | 3.0 | 2.8 | 2.8 |
| **counted with no space** | 11.9 | 7.1 | 4.2 | **2.6** | 2.4 | 2.4 |
| counted by an even surface's sizes | 17.2 | 16.9 | 16.9 | 16.9 | 16.9 | 16.9 |

So *"asked with a history's own sizes"* is one way of counting alike. What brings the two weavings is that runs are let in and are not told apart. **The run is put in, by the rule that it changes nothing.** That is a circle, if a small one, and section 6 should say so beside "that was not put in, but for the asking".

**b. "The rest is small beside it" is true of the whole and not of the second weaving.** On a surface with more handles a run has slower ways of growing beside K. If n is much greater than m, what is left over of the first weaving can be larger than all of B K^m. *The second is seen only if m keeps step with n.* On the surface with one handle and one hole there is no slower way, and nothing to mend. *(By hand.)*

**c. A ring with no crossing of the weavings has to be left out by name,** the ring round the hole and its like. On a closed surface there is none.

## 2. The table: the theorem, or the letters?

**Both: it is the theorem, and the steps are the letters'.** The runs of the first record have 1, 2, 3, 5, 8, 13 letters, forwards and backwards alike. So at these numbers one run more is let in on both sides. My numbers step there as well. *And they are nearly those of the ring a alone,* with as many runs: 8.8, 4.7, 2.8 against 7.2, 4.5, 3.0.

**Another way of letting in: b counts as three letters.** The steps move, to 4, 5, 7, 9 and 11, and the crowd comes down to the same two all the same: off by 11.9, 10.1, 7.2, 5.6, 4.4. The proportion jumps between about 1.05 and 1.7, as one side or the other gets a run ahead. *So the two weavings belong to the run, and the steps and the proportion to whoever counts.*

**The proportion one is no finding.** A quarter turn takes a to b and b to the way back of a. It keeps the number of letters, and it turns the tick into its way back, so it keeps the tick's sizes and exchanges the two weavings. *Therefore the two are equally strong for every number of letters, exactly.* With twelve rings taken in pairs, each with its quarter turn, I get 1 to six places at every number of letters. The page's 0.93 to 0.98 is a trace of which twelve rings were asked, and *"goes to one"* should go.

**What is missing: the table is not under the theorem.** There ever more rings are let in, and not finitely many. For it to hold in the end, the sum over all rings, each counted once for its whole row of runs, has to have an end. Rings of a surface in the space of its history grow in number like e^(2 size) / size^(3/2) (from memory; with a hole I have not checked it). So e^(-2 size) is *just* enough, and anything weaker is not:

| letters | 5 | 8 | 10 | 12 |
|---|---|---|---|---|
| e^(-3 size) | 3.8 | 2.3 | 2.3 | 2.3 |
| **e^(-2 size), the page's** | 4.5 | 3.0 | 2.8 | 2.8 |
| e^(-1.5 size) | 5.5 | 4.3 | 4.3 | **4.5** |
| e^(-size) | 7.4 | 7.2 | 7.6 | **8.0** |

*The two lower rows turn round and get worse.* So the page's two is no free choice, and it may say why.

**In its favour:** nobody has to say which two. Of all pairs of lines, by whole degrees, the best for the crowd of 12 letters are at 31 and 121; the tick's are at 31.7 and 121.7.

## 3. On the closed histories

*Tried on four of the fifteen:* F F F F F, L F L F L F, L F F L F F F, L L F L F L F.

**The theorem holds there word for word on the open surface,** by 1a: it does not know which space the count is from.

**But there the run done twice is nothing.** It is the turn of space, and space turned over twice is back. So the ring a and the ring of 144 letters that two runs make of it on F F F F F are *one motion*. In the history itself a run makes nothing longer and nothing new, and there are no weavings in it. Only its spellings go on. *And each ring of the history has endlessly many spellings that all count alike, so by letters the sum has no end* (by hand).

**With few letters there is a lean all the same.** Off its own two weavings, by letters:

| letters | 2 | 5 | 8 | 11 |
|---|---|---|---|---|
| F F F F F | 11.9 | 5.0 | 4.6 | **6.4** |
| L F L F L F | 8.6 | 3.5 | 4.6 | 3.9 |
| L F F L F F F | 61.8 | 12.4 | 10.0 | 6.9 |
| L L F L F L F | 45.5 | 24.1 | 16.8 | 10.2 |

*That is not the theorem.* Eleven letters are fewer than one whole run makes there (13 to 30 letters of the ring a). On F F F F F it is something plain: the tick is a symmetry of that history, so its crowd is the tick's for a while; at 11 letters it gets worse. On the others I read it so: the short ways of a history are rings that lie along the way of its run. Three of the four are nearest to the weavings of their own run, among these four; L F F L F F F is nearer to those of another. **I would tell none of it as a result.**

## 4. What may be told, in one sentence

> **If a ring and all that a run makes of it are counted alike, by whatever count, then letting in more and more runs leaves two weavings, which are the run's own, and how much there is of each is how far one has let them in, forwards and backwards.**

## What would undo this

- A count that the run does not change and that comes to something else, for finitely many rings.
- A count of rings in the tick's space that grows faster than I remember. Then two would not be enough, and the table would turn round later on.

## What I would change on the page

1. The title and section 2: "a crowd in which a run is not told apart from what it makes", and the history's sizes as the example.
2. Section 4: that one is exact and comes from the quarter turn.
3. Section 4: that the table asks for more than the theorem, and that e^(-2 size) is the weakest that will do.
4. Section 2: for the second weaving, m has to keep step with n.

**What I would keep:** that nobody has to say which two; and section 5 as it stands.

## Not checked

Section 3 of the page: the place of rest, and the slope with its number. The two facts that I have from memory: how rings grow in number, and the slower growths on surfaces with more handles.
