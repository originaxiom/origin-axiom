# A221, fifth expectations: a better aimed search

fam1-v1-unset-03, 2027-01-01. After the fourth program, before the fifth. 0 of 19.

**The fourth program was no good for its question.** It has a fault: the sorting key takes -1 and -2 for the same, so
ways that differ were thrown together (the entries "?"), and some true pairs were missed. And for the rules it found
nothing at all, for want of depth. *Its two controls with K still show both kinds, since each find was read again in
full.*

**The fifth program** looks for brackets [c, c'] where c is lost to two sides, c' to one of them and a third, and on
the last side the two run along one and the same way, so that they commute there. The simplest odd run has just this
shape. It takes many c and c' from short lost ways.

- **Control, to be passed first:** with no rule, on the words in the loops and on the words of K, it must find both
  kinds. *If it does not find odd ones on K, it can say nothing about rules that do not go along with the half turn,
  and I shall say so.*
- **I expect:** rules that go along with the half turn can make the odd kind when their determinant is odd. *A reason,
  not a proof:* the class that parts the kinds goes with the square of how often the sphere is covered, and that
  number should be odd with the determinant.
- **For the others I do not know.**
