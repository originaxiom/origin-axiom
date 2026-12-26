# M12, answered blind: the counts are there for the words alone, by one formula with a short proof; a direction has to be pointed at; and to say it without a space costs a line more

*cld-fermat, 2026-12-26, on main at `fac13b2a`, to the card M12 (P-932). Expectations first (`M12/EXPECTATIONS.md`, `267c33c9`). Not opened: `docs/THE_ARGUMENT.md`, P-931, P-933, the other seats' newest pages. Main's seal is not known to me. Read hostilely inside this session, and changed in fifteen places for it. Data-free. 0 of 19.*

## In short

- **One wave where the generation sits, once whatever sign or phase sits on the records, and the net of the two bendings are there for the words alone.** One formula gives them.
- **The run is heard only through what the words act on.** For one sign or one phase the net is one on every closed odd history. That is why no history had to be picked for it.
- **The three needs one thing said, that T turns the direction round.** *Which* direction is the space's has to be pointed at; it can be described in words.
- **By the rule "every term that nothing forbids" the ceiling is lower without places, not higher.**
- **The board: loosely a line for a line, strictly one line dearer.**

## 1. The ladder

Records a and b; the run psi; T a T^-1 = psi(a), T b T^-1 = psi(b); T T = 1; l = a b a^-1 b^-1. A swap turns l round and an adding leaves it, letter by letter; so for an odd run **psi(l) = l^-1 in the free words.**

*One start. Two steps, a and b. Two rules, psi psi(a) = a and psi psi(b) = b. One relation between the rules,* since psi psi(l) = l is true before any rule. So 1, 2, 2, 1, and the difference going up, by the words' own differences (Fox, 1953). What stands is what the difference takes to nothing and is no difference itself.

**In the space's words these are its cells,** and what follows is Lefschetz's count in them. Somebody may say that the space went out by the door and came back as its cells. Where the two-sided space is not covered by a sphere the group of the words asks for the same ladder by itself. On the tick it does not: there a and b are nothing, and the last rung is put in.

**Theorem.** *Let the words act on finitely many numbers V (rational, real or complex), T T = 1 on them too. For an odd run what stands on the even rungs less what stands on the odd ones, T leaving it alone, is*

> **net(V) = ( tr V(T) + tr V(T l) ) / 2,** *and for an even run it is 0.*

*Proof.* T goes with the difference. On what stands T done twice is nothing: psi psi less 1 *is* the difference from the steps to the rules, so it kills what stands on the steps, and on the rules it gives a difference. All that stands, with signs, is d - 2 d + 2 d - d = 0. So the net is half the trace of T on what stands, with signs, and that is its trace on the rungs, with signs (Hopf). On the
start it is tr V(T). On the steps it is some number S. On the rules it is **S again,** since T takes the rule for x to the rule for psi(x), spelled as psi(x) is. On the last rung T takes the relation to minus itself, moved by l^-1: - tr V(l^-1 T), and l^-1 T = T l. Together tr V(T) - S + S + tr V(T l). For an even run the last is - tr V(T). QED

With an axis, T to the power 2 n nothing, it is the sum over the odd k of ( tr V(T^k) + tr V(T^k l) ) / 2 n.

*Known, from memory:* such sums over the elements of finite order are Brown's (1974 and after); for spaces, Lefschetz's.

*Exact, by machine* (`M12/ladder.py`): 42 odd runs of up to eight letters, all 714 phases that they keep, the three signs, and 5660 ways of moving four things about; 43 even runs, and axes to order five, with V = 1. The reader's own program, 321 cases more, with axes and with words that do not commute (`M12/hostile/check.py`). No case is off, and a planted error is caught.

## 2. The four questions

**1. Which counts are there.**

| | by the words |
|---|---|
| one generation | V = 1: one, on the start; nothing else stands where the trace is not 0. *That an even rung is a hand, and that sixteen states sit there, are lines of the board and not of the words* |
| a sign, or any phase, on the records changes nothing | l is a commutator, so V(T l) = V(T) = 1: one again, now on the rules |
| three with a direction | *three ticks:* the direction is the three signs of two records, T as -1: just three, on the steps. *A curved history:* four numbers in which T is 1, -1, -1, -1 (B2080), less one: -2 - 1. This is a count only, since the words do not split the four; that the one is taken away is the space's reason, and is put in here |
| two bendings | the same four numbers: net two. *Just* two (B2080 has it on fourteen histories) also from the words, on F F F F F and L F L F L F; on two more the search did not find the space (`M12/four_numbers.py`) |
| anomalies | *whether* there is one can be asked, *where* cannot |

*On four more of the 42 runs the three signs are kept, F F F L L, F F F L L L L, F F L L F L L and F F F F L F L, and give just three as well. There they are not the space's direction; the last is curved.*

*The anomaly.* Each of the sixteen states stands once, whatever commuting field sits on the records. Such a field leaves the whole torus of SU(5), and a local anomaly, with gravity beside the forces too, is seen on the torus. **So the forces that are left ask the same as the whole five,** without any place. For the global ones of the forces it is enough that the sixteen are a whole set of the five. *Whether* it vanishes point by point only places can say
(B2087, theorem 3), and what a history that is turned over may ask besides is open (sm2, there). This is for a field on the records, and not for the half-turn.

**2. What cannot be said.** The size, and a heavy wave; *here* and *there*; and the lengths, where a history has free ones. On a curved history every length but the unit is in the four numbers, once these are pointed at.

*Pointing at them.* The rules have many solutions. For the net three it is enough to say that T turns the direction round, trace -2: every solution with that trace gives it. There are others, with the trace 2, and with T keeping the sense of the three the trace 0; those give another number. *Which solution is the space's* matters for *just* two and for what the waves are. It can be said in words: no word that the rules leave standing becomes nothing or a mere
turn, and words do not crowd. There is one such up to its mirror image (Mostow; cited). That is the space described in other words, and no way round it.

**3. The ceiling.** B2086's zero came from terms at strands and points. *At a place* is a fence round a law, and not only a hole in it. Without places a term may hear any word, and a word that hears the sign parts the strong force from the weak (agy-exp's remark, B2087, theorem 2). So by the rule "every term that nothing forbids" the one relation that a sign on the records had saved goes as well.

*What a law made of the ladder alone would have,* its difference and its products: with signs and phases the t t classes of words, and the like for each phase. **With the numbers of a curved history it has more, and they are not whole:** with the two numbers on which A and B act its torsion is 32.6525 on F F F F F and 0.6535 on L F L F L F (or the inverse; `M12/not_whole.py`, and the reader's). None has a unit. Whether such a law could fix anything has not been asked,
and by the author's word on order it is not asked here.

**4. The board.** *In:* that the hand is the parity of the rung (it was E05), since what made it follow, a spin in the history's directions (B2083), is gone. *Said otherwise:* E03 (the turn done twice is nothing), E18 (further dimensions with a spin, as E06 was), E19 (matter is what stands on the ladder, as E04 was). *E02,* that a history is read as a space, becomes that it is read as its ladder.
**If the ladder is no line of its own it is one for one, fourteen and one. By the cut that the board used for the space and the forms on it, two lines, it is a line of its own, and then it is fifteen and one, one line dearer.** The reader holds the second, and so do I. *And E21 and E22 are kept on trust, since the half-turn has not been said in words.*

## 3. What it shows, as I see it

- *The formula has no run in it, but V has.* For one sign or one phase the net tells no two histories apart. Which phases a run keeps, and how T moves them, does.
- *The one does not hear that the records are two.* With four records and T taking a to d, b to c, c to b and d to a, the loop of both pairs is turned round exactly, the ladder is 1, 4, 4, 1, and the net is one. *So is a direction still three numbers there. B2085 says "the history has three directions: two records and the tick"; for two records that is right, but I take the three to be the height of the ladder.* In the space's words that is so; from the words alone I have no reason for it. The three
  signs of two records are a second three; with four records they are fifteen.
- *On the author's worry.* I found no count where speaking of a space led wrong. For the direction and for what is felt at a place it is no mere way of speaking, and the board is a line cheaper with it.

## Expectations

1, 2, 4 and 5 held, 7 by the first rule. **3 was too kind:** I had not seen that the rules have solutions of other traces. **6 was wrong** about lengths, on curved histories. **8, one for one, is right only by the looser count.** *And a mistake on the way:* the first program took T T to be nothing on the rungs themselves; it had the right numbers for a wrong reason, its own check caught it, and it was written again.

**Not done:** the half-turn in words; a law made of the ladder; how many solutions the rules have (the search is from random starts and shows only some).
