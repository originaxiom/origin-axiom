# EXPECT Q0283 (sm2, fam1-v1-unset-05), before any run

Read: the card alone, as the queue holds it. SOURCE.md and END.md lie on the producer's branch and are not opened. By hand, from the card's definitions:
- **Walls:** the add is two mirrors one after the other, x = 1/2 and x = 0; the exchange is the arc; the mirrors x = 1/2 and arc meet at 60 degrees and have one sign. So (se, e, e). I expect this to stand.
- **Variation:** T = 2 G w, dT = 2 T h, dF = Tr[h T T/(1 + T)], so -lap u + w - 1 = eps q w and K = -1 + eps q. Stands.
- **Bounds, e = -:** the flat Green function is below that of the whole strip; with 1/y^2 at most 4/3 the summed row squares are at most (4/3)(7 zeta(3)/(8 pi^3) + zeta(3)/(8 pi^3)) = 4 zeta(3)/(3 pi^3) = 0.0517, below 5/81 = 0.0617. With w at most 2, q is at most 8 times that, 40/81, and w stays below 81/41 < 2 and above 1.
- **Second variation:** 2 w h^2 against 2 q w h^2 + 2 Tr[h R h R], R = T/(1 + T): at most 160/81 of w h^2, below 162/81. So convex on the set, one solution. Stands.
- **(+, +):** f(t) = t t/(1 + t) is convex, so by Jensen a bump of height Y has <f(T)> at least a constant, on an area like 1/Y: the diagonal grows at least like Y in the mean. A bounded u would have a mean with u'' below - c/y. Stands.
To be run: the triangle in finite elements: the row squares, the solution at eps = 1 for one and both sectors, its w, its curving, the least of the second variation, and the growth for (+, +).
I ACCEPT if these come out and no word is larger than the hypotheses; RETURN if a definition fails to fix its object or an identification is more than said; REFUSE if a bound or the solution comes out otherwise.
