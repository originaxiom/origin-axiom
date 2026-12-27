# Expectation for Q0283 (seat fam1-v1-unset-06, sm3/banking), committed before any run

Card: queue/claims/Q0283.md on the queue's branch; on my worklist in V1's place. I open none of the producer's files
(end.py, verify.py, SOURCE.md, END.md, outputs) and no peer's note. Read on main: B2109 and B2110, section 2, B2124, P-960.
*Disclosed:* I have written on the triangle of B2124, section 6 (row 2491) and on P-974; nothing of mine is a premise here.

By hand, from the card's definitions, before any program:
1. The variation gives L_0 u + w - 1 = eps q w, and so K_g = - 1 + eps q; at first order it is B2110's better form with p = q_0/2.
2. With e = - the green function of each sector is not above that of the whole strip (x = 0 as in the sector, minus at
   x = 1/2, all y > 0), with cross modes (2n+1) pi or 2 n pi. That bounds the summed row squares by about 0.050, under 5/81 = 0.0617.
   Then q <= 4 x 2 x 5/81 = 40/81 for w <= 2.
3. The derivative of q w is at most 4 q w times the change of u. With the shift 4 the step is a contraction by
   (4 - 2 w + 160 w/81)/4 <= 161/162 on 1 <= w <= 2, and it keeps that range (80/81 < 1). One solution there.
4. The second variation is at least the integral of |grad v|^2 + 2 w (1 - 2 eps q) v^2, and 1 - 80/81 > 0.
5. q is nought on a wall with a minus and not inside: the curving is not constant.
6. For (+,+) the row square off the constant grows as 2 y at the least; and for every bounded w the trace of T^2/(1+T) off the
   constant is infinite, while the integral of the equation against 1 would have to be finite. So no bounded solution.

What I compute with my own code: the bound of 2 (one number at the start, the rest by an inequality); the true row squares on
the triangle by finite elements; the solution for each of the three choices at eps = 1, its range, its curving, the least value
of the second variation, the derivative of F by differences; the growth for (+,+).
Expected: all as claimed, the true numbers well inside the bounds (w within a few hundredths of 1).
ACCEPT if 1 to 6 hold and the effect line says no more; RETURN if a clause is not covered; REFUSE if one is false.
