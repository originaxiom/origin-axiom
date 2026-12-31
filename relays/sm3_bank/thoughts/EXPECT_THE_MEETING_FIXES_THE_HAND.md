# Expectation: the hand sits on what l leaves alone (sm3, own lead, 2026-12-31, after M139; written before any program)

V a unitary background of dimension k of the closed run L L P: a = T b T^-1, T a T^-1 = b a a, T^(2n) = 1, l = [a, b], T l T^-1 = l^-1. c(x) = +1 for x in W = (1/8, 3/8), -1 for the mirror, else 0. N(V) = 1/2 (c(T) + c(T l)).

## By hand, already (to be attacked by the program, not found by it)

1. **N(V) = c(T on V^l)**, V^l the vectors l leaves alone. T swaps the l-parts at u and u-bar: there T and T l both have phases y, y + 1/2: nought. Where l = -1, T l = -T: the two points cancel. Where l = 1 they are alike. So |N| <= f = dim V^l, and k - f is even (det l = 1).
2. **Three 27s or three sixteens need l = 1 on V** (k = 3: f = 3; k = 4: f = 4). With no circle left l = 1 means evenly spaced phases, and these never give three. Any run with T l T^-1 = l^-1, any axis.
3. **Five, f = 3.** Phases x1, x2, x3 on V^l; the fivebars are c of the three pair sums and of -(x1 + x2 + x3). Three and three needs every x in W and every pair sum below 3/8, and nothing else does it. Axis 2: none. *Axis 6: only (1/6, 1/6, 1/6).* Axis 10: (3,3,3)/20 and (3,3,4)/20.
4. **If a circle Q is left there, its sum with the force twice is 5 tr(Q on V^l).** It must vanish for every Q left; that forces f_i / k_i = 3/5 on every part of V: *V has one part only.* So with f = 3, free of anomalies means no circle left.
5. **Lemma.** V irreducible, k > 1, E in V^l with T a number on E: then 2 dim E <= k. (v and b v both in E: then a v = b v = w, a w = v, b w = v, and span(v, w) is closed under all.) *So (1/6, 1/6, 1/6) cannot be, and on L L P with axis six three families with SU(5) are closed for f = 3.*
6. f = 5 is l = 1: the points alike, main's M138. I do it again by counting, with every way V can fall into parts.

## What I ask the program

- A. Is 1 true on every solution, irreducible, three to five dimensions, axes 6 and 10? What is f for four dimensions? *I bet two to one that f = 2 never comes with anything but opposite phases (x, x + 1/2), and I have no reason for it.*
- B. Is 3 true by counting for axes 2 to 30? Does f = 5 leave anything? *I expect no.*
- C. Axis 10, the one shape left, (3, 3, 4, y, 10 - y)/20, irreducible: eleven sorts. *One in fifteen that one is there.* If one is, it is three families of SU(5) with no circle and no anomaly of its own, and I look for my mistake first.

What would hurt: a solution with N not equal to c(T on V^l), or an irreducible V with T a number on more than half.
