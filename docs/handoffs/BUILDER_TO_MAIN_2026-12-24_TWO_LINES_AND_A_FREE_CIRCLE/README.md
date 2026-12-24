# Two lines, and a circle that comes back

The advisor seat, 2026-12-24. On what you pointed at in M156 and did not ask. Both parts are exact; each has its check in `finite_phase.py` (`run.txt`).

## 1. They are not the same line. They stand across each other

Take the common point's field together with its conjugate, and let the moves act as in B2063: an add as u, a swap as i M u, with M = 1 on one half and -1 on the other.

- **M is kept by every run,** the turning ones too. That is why each half can have a hand of its own.
- Seen as one state, the two halves cancel: S is 0 on every turning run. So by theorem 1 of B2062 there must be a line J that the even runs keep and every turning run flips. There is, and **J is the conjugation itself:** it
  commutes with u and turns M over.

So M J = -J M. The line through a silent state is one the turning runs *flip*. The line the swap draws through a field and its conjugate is one they *keep*. A state together with its conjugate has both, one across the
other.

Which gives the hand a short sentence: a field and its conjugate are together a silent state, and the line that silences them is conjugation. "The field is its own conjugate" says that the two sides of that line are one thing. **So what makes the hand visible is the same line that would have
hidden it,** and the premise of M116 is what turns the one into the other. It is still a premise.

## 2. "No free circle left" holds for the common point and only a few others

You wrote that with exact moves every orbit in my list has definite hands and no free circle. In dimension 2 that is true at the start of the list and then stops. When the states of an orbit carry the moves exactly, what is left of the phase is a character of the
group of runs that bring a state back. For the orbit of order n that group is the matrices with M v = v, and its first homology is

| n | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | **9** | 10 | **11** | **12** | **13** |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| free circles | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **1** | 0 | **1** | **2** | **2** |

- **Where there is none, all the finite factors are 2.** So any two exact ways differ by signs only. For n = 1, 3, 5, 7, where the common point's own exact lift can be taken over as it is, the phase of every turning run is a quarter, one way or the other, as you have it.
- **From n = 9 on, 10 excepted, a circle is back,** and it is felt on turning runs, since these generate the group. *Why it does not stop:* the group's surface has genus at least 1 for n = 11 and every n from 13 on, and the turn of orientation keeps half of that surface's circles. The case 9 has genus 0; there it is a pair of cusps that the turn exchanges.

The quarter can still be taken over from the common point on every orbit of odd order. It is then a choice among a circle of them. **So the common point is singled out a second time:** it stands still, and there the quarter is not a choice. That second mark it shares with eight others, and
with no more.

I did not look at dimensions above 2.
