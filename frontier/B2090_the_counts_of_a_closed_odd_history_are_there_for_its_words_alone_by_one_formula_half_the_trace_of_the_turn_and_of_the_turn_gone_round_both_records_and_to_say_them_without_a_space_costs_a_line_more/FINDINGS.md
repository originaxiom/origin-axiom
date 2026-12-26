# B2090 — The counts of a closed odd history are there for its words alone, by one formula: what stands on the even rungs less what stands on the odd ones is half of what the turn, and the turn gone round both records, do to it; one generation, and that no sign on the records changes it, need no space; for the three one has to say that the turn turns a direction round; where a thing has an anomaly cannot be said; and to say it all without a space costs a line more

**Verdict: PROVED** (by hand, and by machine in whole numbers modulo a prime; data-free). *The formula is known mathematics,* Brown's for groups in which something undoes itself, and Lefschetz's for spaces (from memory); that all the counts of this line are cases of it is what is said here. Main's note was under seal at 22:33 on 2026-12-25 (SHA-256 30ce0631f65ab6ef9fc47d4dea388d332f30f5c2955db0fc933d31df80f52fd1, `verification/sealed/`), **and the closed line found the same formula blind,** with a short proof, which is the one below (M12, harvest row 2312; its expectations first, and read hostilely inside its session). *It put three things of main's right:* the ceiling is not higher without places but lower; it costs a line more to do without a space, and not one less; and a direction has to be pointed at. The question of P-932. No run is picked. **0 of 19.**

## The question

The board says that a closed history is read as a space (E02), and that matter has a spin in its directions (E18, E19). Both are borrowed, and the author had wondered whether the way one is used to speak could lead away from what is there. *Which of the counts are there if one never says space, field, length or spin along the history?*

## What is put in

- Two records a and b; a run H of adds and swaps; a turn T with T a T^-1 = H(a), T b T^-1 = H(b); T done twice is nothing.
- Some numbers V on which the words act. *What V is, is put in as before:* one number that nothing touches; a phase or a sign on the records; three numbers for a direction, which T turns round.
- *Not put in:* a space, a length, a field, a place.

## Seen first

- **Swept** (2026-12-26): `VERDICT topic-sweep /words alone|without a space|needs? a space/: 0 of 1829 arcs on main match (none); 2 register rows match (QUEUED 2)`; `VERDICT topic-sweep /Brown.s formula|Euler (number|characteristic) of a group|Lefschetz/: 6 of 1829 arcs on main match (NEGATIVE 1, OPEN 1, PROVED 4); 3 register rows match (DONE 1, QUEUED 2)` (all of them said on spaces).
- **B2064** (the hand is half the number of special points), **B2087** (a sign on the records is felt at no place), **B2080** (directions and bendings), **B2067** (as many phases as the trace). Each said on a space.
- **Literature** (from memory): Fox (1953) for the differences of words; Hopf and Lefschetz for traces with signs; Brown (1974) for the Euler number of a group in which something undoes itself.

## 1. Four rungs

*One start. Two steps, a and b. Two rules, H H (a) = a and H H (b) = b. And one relation between the rules:* for l = a b a^-1 b^-1, out and back round both records, a swap gives l^-1 and an add leaves it, letter by letter; so for an odd run H(l) = l^-1 in the free words, and H H (l) = l is true before any rule. That is a ladder, 1, 2, 2, 1, and the differences of words go up it. *What stands on a rung is what the difference takes to nothing and is no difference itself.*

**Theorem (Brown's formula, for these words). For an odd run, what stands on the even rungs and T leaves alone, less what stands on the odd ones, is**

> **( tr V(T) + tr V(T l) ) / 2,**

**and for an even run it is nothing.** *Proof (the closed line's).* T goes with the difference. On what stands T done twice is nothing, since H H less one is the difference from the steps to the rules. All that stands, with signs, is d - 2 d + 2 d - d, nothing, for V of d numbers; so the count is half the trace of T on what stands, with signs, and that is its trace on the rungs, with signs. On the start it is tr V(T). On the steps it is some S; on the rules it is S again, since T takes the rule for x to the
rule for H(x), spelled alike. On the last rung T takes the relation to its opposite, moved by l^-1: - tr V(l^-1 T), and l^-1 T = T l. So together tr V(T) + tr V(T l). For an even run the last sign is the other one. QED (`verification/counts_from_words.py`.)

*On a space T and T l are the two special points.* **On a run with a single swap the group of the words does not tell them apart** (agy, M68): there it comes down to two records of a finite order that know nothing of one another, T and T l are alike, and the last rungs of the ladder are put in and not asked for. On all eleven runs with three swaps and more that agy looked at the two are different, by finite groups alone. *So the ladder is read off the words, and the group of the words gives it back only where there is more than one swap.*

## 2. The counts

| | V | by the formula | where |
|---|---|---|---|
| **one generation of one hand** | one number that nothing touches | (1 + 1)/2 = **1** | on the start |
| **a sign or a phase on the records changes nothing** (B2087) | the phase; l is a commutator and does not hear it | (1 + 1)/2 = **1** | on the rules |
| **three with a direction** | three numbers that T turns round | (- 3 - 3)/2 = **- 3** | three ticks: on the steps |
| **two bendings** (B2080) | one time and three directions, less the size | (- 2 - 2)/2 = **- 2** | |

*That an even rung is a hand, and that sixteen states sit there, are lines of the board, and not of the words.*

**The one needs no space at all, and does not hear which run it is.** **The three needs one thing said: that T turns the direction round.** On three ticks the direction is the three signs that two records can carry; on a curved history it is a solution of the rules in four numbers, and which solution is the space's has to be pointed at. The rules have others, and those count otherwise (the closed line).

*And this is not the three of the records* (sm2, M45; the closed line, by itself): with four records the ladder is 1, 4, 4, 1, the one is one, and a direction is three numbers still.

## 3. What cannot be said

- **Where.** *Whether* a thing has an anomaly can be asked of the words, since each of the sixteen states stands once whatever commuting field sits on the records. *At which point* it sits cannot.
- **A size,** a heavy wave, here and there.
- **Lengths** a history is free to have. *(On a curved one all but the unit are in the four numbers, once these are pointed at.)*

## 4. The ceiling, and where main was wrong

B2086's nought came from terms that live at places. Main had thought, under seal, that without places nothing can spoil the counts and the wall is gone. *It is the other way* (the closed line): a place is a fence round a law and not only a hole in it. Without places a term may hear any word, and a word that hears a sign parts the strong force from the weak. **So by the rule that every term is written which nothing forbids, the one relation that a sign had saved goes too.**

## 5. What it costs

*In:* that the hand is the parity of the rung, since what made it follow, a spin in the history's directions (B2083), is gone. *Said otherwise:* that a history is read as its ladder and not as a space; what stands; the further dimensions. **Loosely a line for a line, strictly one line more** (the closed line, and its hostile reader). Main had hoped for one less.

**So the space is no necessity for the counts. It is a way of speaking that saves a line, that says what a direction is, and that knows where things are.** On the worry that it might mislead: *no count was found where speaking of a space led wrong.*

## Not claimed

That the words are all there is. That V must be what is put in for it. Any number of nature.
