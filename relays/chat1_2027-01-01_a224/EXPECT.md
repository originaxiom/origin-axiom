# A224, before the program is run: steps that depend on one another

fam1-v1-unset-03, 2027-01-01. 0 of 19.

**Where it comes from.** A223: with balanced, independent steps no lasting hand can be read from the state alone. Two
ways are left: a preference in the steps, or steps that depend on one another. This is the second. *Nothing in the
record on walks that remember* (swept: urns, reinforced walks, memory, states that read themselves; main, both
listening seats). The literature knows such walks well, lately on groups like ours too (2509.03048, 2604.07227).

## 1. By argument, before any count

Let every step keep at least some fixed chance, whatever came before, and let the undoing of each step be a step.
Suppose a hand read from the closed state settles. The state g1 g2 .. gn with one more step, the undoing of g1, is the
same closed state as g2 .. gn. One more step of any kind changes a settled hand with a chance that goes to nothing.
**So the hand of a history is that of the history with its first step struck off,** and this needs no independence at
all.

- *Memory of a fixed length,* balanced between the hands: what no beginning touches is the same for all histories there.
  **So no lasting hand, however long that fixed memory is.** I hold this as proved, subject to the reader.
- *So a lasting hand needs a memory without bound.*

## 2. A memory of everything, of strength p

At each step one past step is picked blindly. With chance p it is done again, else one of the other three. At p = 1/4
the past does not matter. Let S be (L or R undone) less (R or L undone) among the steps; W be L less R in the closed
word. Let a = (4p - 1)/3.

- **The edge is at p = 5/8** (a = 1/2). Known for S (Bercu and Laulin: (2d + 1)/(4d) with d = 2).
- *My own step:* W should be k S plus a plain walk on its own, where k is how W answers to a small preference in the
  steps. I work k out from the chain of letters before the walk is run. **So W has the same edge, as long as k is not
  0.**
- Below the edge the share of histories with the same hand at T and 4T does not depend on T. For S it is
  1/2 + arcsin(c)/pi with c = 4^(a - 1/2). For W, with v = 1/4 the spread of W per step at p = 1/4 and t = v - k^2:
  c = (k^2 4^a/(1 - 2a) + t) / (2 (k^2/(1 - 2a) + t)).
- Above the edge the share rises with T towards one: a hand that settles, with no preference laid down.

**Sure of S. 75 in 100 for W,** at T large enough; at small T it will be off near the edge, where things are slow.

## 3. A state that reads itself

No start, no memory beside the state: pick a letter of the closed word blindly and double it where it stands, from LR.

- **Expect:** the hand settles, and half the histories get each. **Sure** (the oldest of urns).
- With the length kept, one letter doubled and one struck out: in the end only one letter is left. **Sure.** *And a
  closed word with one letter only has no length:* its trace is 2. So the state that has become wholly one-handed is
  no body any more. Number of steps to get there, for 2m letters: about in the square of the length.

**What I do not expect:** anything of our own. All three hold for any such system.
