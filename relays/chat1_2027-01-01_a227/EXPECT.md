# A227, before the program is run: histories that answer to one another

fam1-v1-unset-03, 2027-01-01. 0 of 19.

**Where it comes from.** A226 ends with "nothing acts": the histories were independent. Here a step answers to how a
history stands to another. *The answer is put in by hand, in the plainest form I know:* of the four steps exactly one
brings a history nearer to a given other one (by one letter), one leaves the distance as it is, two lead away. The step
that brings it nearer gets weight w, the others 1. At w = 1 nothing is answered. Left and right are treated alike.
One history, picked blindly, moves at a time.

**1. Two, answering at any distance.** By hand: the distance goes out with chance 2/(3 + w), back with w/(3 + w).

- **They stay together just if w is above 2,** that is, if the step nearer comes more often than 2 times in 5. *Two is
  the number of ways onward at each place, against one way back.* (Known: Lyons, for walks with a pull on trees.)
- Above it the pair has a size: with q = 2/w and s = (3 + w)/w the mean distance is (s/(1-q)^2)/(1 + s/(1-q)):
  4.58 letters at w = 2.5, 2.57 at 3, 1.56 at 4. It grows without bound toward w = 2. **Sure.**

**2. Two, answering only up to a distance r.** Beyond it they are free, and free histories part. **So every pair parts
in the end,** and how long it lasts grows by about w/2 with each letter of r. **Sure.**

**3. Many, each answering to the one that is nearest to it,** at any distance. By argument:

- Two that are each other's nearest hold for w above 2. Two pairs far apart do not answer to each other, so they part.
- A pair and a third: the third answers to the pair and the pair does not answer to it. The pair drifts. So the third
  catches up only if w is above some second edge w3 > 2. *A guess: between 3 and 5.*
- **A group of four or more can always fall into parts of two or more, each of which needs nobody outside. A group of
  two or three cannot.** So above w3 what lasts are groups of two and of three, and nothing else; between 2 and w3 pairs
  and single ones. *85 in 100.*
- Then there are at once groups that hold and places where the groups have parted.

**To be counted:** the mean distances of 1; the lasting of 2 for w = 4, r = 2 to 7; w3; and the groups left of 4, 5,
6, 7.
