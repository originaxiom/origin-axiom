# EXPECT — Q0210 (sm2), written before any run

Q0210 refiles Q0138 with the gluing equations and "strict F_25" fixed:
- all T edge equations and both cusp equations hold together;
- an F_5 solution has every z in F_5;
- a strict solution has some z outside F_5, whether or not an F_5 solution also exists;
- the cusp rows come from the right-handed peripheral arrays by an explicit rule
  (a_t = -sum_v arr[4v + (v xor 2)], b_t = -sum_v arr[4v + (v xor 1)]), with sign (-1)^(L + sum_t (a_t + b_t)).

My Q0138 run, on exactly this reading, gave the card's 326, 634 and 9. It also gave 431, 280, 151 (all even torsion),
C_4 163 = 145 + 18, m003 0 with 4 hits, 14999 triples, 57 = 38 + 19 with 1/0/2/7/28, and 10 and 6 with 2 Aut(2T)-classes.
I will rerun that code, my own, on main's frozen census (sha 217e996c...), with the decisive lines stated for Q0210. I
will add the card's cusp rule:
- its rows and signs, checked at the .tri's geometric shapes: the product is exactly ±1 with the card's sign, on all 1199;
- the F_25 counts recomputed from the card's rows, which should again give 326, 634 and 9.

**Expected verdict: ACCEPT** if the card's rule holds on the geometric shapes and every count matches. REFUSE if the
card's rule gives other counts.
