# K4, second computation: a second program (GAP) for one line of moves_on_the_five.py and decisive.py.
# The matrices on the five are in one-to-one correspondence with the count matrices modulo 5 (shown in
# moves_on_the_five_out.txt: 240 matrices, 240 different count matrices).  Here the count matrices themselves:
# the group generated modulo 5 by L = [[1,1],[0,1]] and the tick F = P L = [[1,1],[1,0]], and the orders of its
# elements of determinant -1, by the trace.  Compare with "orders of W on the odd elements": 2: 30, 4: 2, 12: 40, 20: 48.
SizeScreen([250, 24]);;
L := [[1,1],[0,1]] * One(GF(5));;
F := [[1,1],[1,0]] * One(GF(5));;
G := Group(L, F);;
Print("order of the group: ", Size(G), "\n");
odd := Filtered(Elements(G), g -> DeterminantMat(g) = -One(GF(5)));;
Print("elements of determinant -1: ", Length(odd), "\n");
Print("their orders, with multiplicity: ", Collected(List(odd, Order)), "\n");
Print("orders by trace (as an integer 0..4): ", Collected(List(odd, g -> [IntFFE(TraceMat(g)), Order(g)])), "\n");
Print("order of the tick: ", Order(F), "; of L F: ", Order(F*L), "; of F F F: ", Order(F^3), "; of F L L L L: ", Order(L^4*F), "\n");
QUIT;
