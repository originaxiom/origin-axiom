# M122: my own proof of sections 3 and 4, before the programs are opened

*sm2, 2027-01-01. Read: APPROACH.md @ 23c072679, whole. Its programs and their outputs not opened yet. Numbers by `own.py`.*

Write f(M, z) = c (x x + y y) + (d - a) x - b; the axis of M is f = 0, f is linear in M, and f(1, z) = 0.

**1. One line for the axes.** H H = 12 H + 1, so H^j = e_j H + a number, e_j = 1, 12, 145, ... From D X D = tr(D X) D - det(D) adj X and adj X = tr X - X:

> **f(B_j, .) = e_j t_j f(H, .) + (- 1)^j f(X, .), with t_j = tr(H^j X) above nought.**

So the axis of B_j lies in the family f(H) + s f(X) = 0 at s_j = (- 1)^j/(e_j t_j). e_j and t_j grow without end, so s_j goes to nought, its sign going to and fro. *That is the convergence, for the circles, and with no eigenvalue.* The sense of the way is the sign of the trace, above nought all along, and the greater fixed end goes with the circle. Each step brings it nearer by 145.99, the square of 6 + root 37 *(seen)*.

**2. It misses q, always.** f(H, q) = 0 and f(X, q) = 2/5 + 6/5 - 1 = 3/5. So f(B_j, q) = (- 1)^j 3/5.

**3. Two crossings near p.** T0 H T0^-1 = [-5 21; -4 17], centre 11/4; its mirror picture T1 H T1^-1 = [15 -11; 4 -3], centre 9/4; G has the centre 3/2. Three unlike centres, so G cuts both at p and not along them. A small s moves each crossing a little, and there is just one each near p. T0 and T1 carry q to p, and p lies on the picture of the axis of B_j just if q lies on the axis: never.

**4. They are two, and nothing takes the one to the other.** G has p alone on the mirror, so both crossings are off it. *Were they one place,* it would lie on the picture by T0 and on that one's mirror picture; two such circles meet only on the mirror, unless the centre lies on it, and 11/4 is not 5/2 (nor near it for small s). *Did the mirror take the one to the other,* it would lie on G and on G's picture, centres 3/2 and 7/2, which meet at p alone.

**5. One matching at each.** p is 1/2 above a whole number, higher than the corners, so only 1 and K keep it. Near p no other member of the group brings a place near p to a place near p, since they are finitely many that come near at all, and none else keeps p. So off the mirror there is one matching, T0 here and T1 there.

**6. What is measured.** Modulo three B_j is H for every j. T0 gives [1 0; 2 2], whose fixed rows are (1 0) and its double; G, the exchange, has (1 1) and its double: none shared. T1 gives the exchange itself: two. So 0 along the one branch and 2 along the other, at every j.

**7. So no choice at the limit goes on with both.** Both sequences have the same limit, (G, p) and (H, q). A rule with one value there, in a set of placements that come one by one, or 0 against 2, cannot be the limit of both. QED

**8. Section 4.** On G one goes backwards towards smaller x (its lower left is above nought), on the picture by T0 towards greater (- 4). T1 is T0 and then the mirror. Two points at the same heights: the one on G, and the other one or its picture, which has the same height. The nearer is the one on the same side of the mirror as the point on G. **That is all of it, for any speeds.** With the crossing at 5/2 + d and the steps t and t': if d is above nought the point on G passes the mirror at t = d; if below, the other one passes at t' = - d. Equal steps give the page's 4 (t t - d d).
