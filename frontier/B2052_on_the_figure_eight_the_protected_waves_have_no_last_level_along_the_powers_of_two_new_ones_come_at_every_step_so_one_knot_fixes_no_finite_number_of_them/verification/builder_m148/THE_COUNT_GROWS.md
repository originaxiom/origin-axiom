# The protected count grows without bound along the levels 2^k

The advisor seat, 2026-12-24, on main's M148 (P-891, P-892). Character theory and T-MIRRORS-INDEX (B2050). No solver, no data.

## The answer

**Yes: it grows without bound, and this is proved.** At every level N = 2^k from 8 on, new bundles appear with a zero mode that the mirror protects. So
the object with this tower fixes no finite number of them. A finite number needs a selection put in from outside.

## The theorem

Notation as in B2050: a, b, l, the mirror T, T T = a, the lift X. G is the group's image in SL(2, Z[w]/N), N = 2^k with **N >= 8**. A representation rho
of G is kept if rho(T . T^-1) is equivalent to it; it then has a lift X, unique up to sign. 1' is 2T's character with 1'(a) = w. Its bundle turned by x is
1'_x, with 1'_x(a) = e(1/3 + x). S is the sum of the signs at the cusp.

1. **The sum of S(1' x rho)^2 over the kept rho of level N is exactly 2N.**
2. **S(1'_x x rho) is one number for all x in (-1/12, 1/6)** but the finitely many at which a line stands at frequency zero.
3. **So the kept rho with S(1' x rho) not 0 are infinitely many, and at every N >= 16 at least one is new.** Each such bundle has |S| >= 2 and holds at
   least one zero mode at every x of 2, so at every |x| <= 0.04 but finitely many. The conjugates give the same for 1''.

**On the card's words.** They ask for S = +-2. What is proved is S not 0, which is what protects. Larger values do occur: see level 32.

## The proof

**1. G holds every matrix that is right modulo 4.** Let H be G at N = 4, of order 320. *Every g in SL(2, Z[w]/N) that is in H modulo 4 is in G.* At N = 8
this is a count: |G| = 20480 = 64 x 320, and only 64 matrices of SL(2, Z[w]/8) are 1 modulo 4. Suppose that the words of a and b give 1 + 2^m Y modulo
2^(m+1) for every Y of trace 0 modulo 2, m >= 2. Squares give 1 + 2^(m+1) Y modulo 2^(m+2). So it goes on for all m. Also -1 is in H (a finite check), so in G.

**2. T^(c+8) l^i is conjugate to T^c l^i, for odd c.** G' is the group of G and T. An element M T is z -> M(conj z + p), written by the matrix M P, P =
[[1, p], [0, 1]], p = 1 + w; g carries the matrix Y to g Y conj(g)^-1. Let j = 1 + 8m. Take d in Z_2 with d d = j, d = 1 modulo 4, and D = diag(d, 1/d). Then
D T D^-1 has the matrix [[1, j p], [0, 1]], and T^j has [[1, p + 4m], [0, 1]]. They differ by 4m(2p - 1) = 4m sqrt-3. The translation U by s = -2m sqrt-3 adds
s - conj s = -4m sqrt-3. So U D carries T to T^j. It is U modulo 4, and U = (-1)^m l^m, so U D is in G by step 1. It carries l to l^j. For odd c, take j = 1
modulo 8 with c j = c + 8 modulo 2N, and raise to the power c: T^c goes to T^(c+8), and T^c l to T^(c+8) l^j. Last, l (T^c l^i) l^-1 = T^c l^(i-2), as T^c inverts l; so
only the parity of the power of l matters.

**3. The eight elements T^c l^i, c = 1, 3, 5, 7, i = 0, 1, are not conjugate to one another in G', and each commutes with exactly 8N elements of G'.**
Let g carry T^c l^i to T^c' l^i'. We may take g in G, since T itself carries T^c l^i to T^c l^-i.
- The squares are a^c and a^c'. So g = [[e, x], [0, 1/e]] with e e c = c' modulo N. Modulo 2, e e = 1 gives e = 1, so e = 1 + 2y and e e = 1 + 4y(1 + y). Modulo 8 that
  is 1 when y is 0 or 1 modulo 2, and 5 when y is w or w^2. So c' = c, or c' = 5c modulo 8.
- T^c l^i has the matrix (-1)^i [[1, q], [0, 1]], q = (c - 1)/2 + p + 2i sqrt-3. The matrix of g T^c l^i g^-1 has e/conj e, times (-1)^i, in the corner.
- **c' = 5c is impossible.** Then e = +-(1 + 2w) modulo 4, so e/conj e = -1 modulo 4, so i' is not i and conj e = -e. The upper right entries give q' = e e q +
  e(x + conj x). Read the coefficient of w modulo 8. In q' - e e q it is (1 + 4i') - 5(1 + 4i) = 0. In H the matrices with this e have x + conj x = 2 modulo
  4 (a finite check, eight matrices), and the coefficient of w in e is 2 modulo 4, so on the right it is 4. Contradiction.
- **c' = c.** Then e e = 1 modulo N, so e = +-1 modulo N/2, and e/conj e is 1 modulo 4. So i' = i: the eight are apart. For the centraliser, e = conj e
  leaves the four values +-1 and +-1 + N/2. The upper right entries give e(x - conj x) = 0, so x is one of the N whole numbers modulo N. All these g are +- a power
  of a modulo 4, so they are in G: 4N of them. T^c l^i commutes with itself and is not in G, which doubles it.

**4. Pairs that cancel.** Let rho be kept, with X; W the space where rho(l) = -1; m(t) how often t is an eigenvalue of X on W. X^(2N) = 1. For odd j,
tr(X^j on W) = F_j / 2 with F_j = tr X^j - tr X^j rho(l), since the projection to W is the mean of (-1)^i rho(l)^i and only the parity of i matters (step 2). Then

    m(t) - m(-t) = (1/2N) (sum over odd j modulo 2N of F_j t^-j).

By step 2, F_j depends on j modulo 8 only. The sum over j in one class modulo 8 holds the factor sum over i < N/4 of t^(-8i), which is 0 unless t^8 = 1. **So t
and -t occur equally often on W, unless t is an eighth root of 1.** For t = e(r/8), r = 0, 1, 2, 3, put

    n_r = m(t) - m(-t) = (1/8) (sum over c = 1, 3, 5, 7 of F_c e(-rc/8)),       a whole number.

**5. S in a turned bundle.** On W the lift of 1'_x x rho has the eigenvalues t e(y/2), y = 1/3 + x. The sign of a line is the sign of the imaginary part of its
eigenvalue: that is what e(alpha/2), 0 < alpha < 1, means. t and -t have opposite signs. So by step 4 only the n_r count, and for 0 < y < 1 the r-th comes with +
when y < 1 - r/4 and with - when y > 1 - r/4. For 1/4 < y < 1/2, which is -1/12 < x < 1/6:

    S = n_0 + n_1 + n_2 - n_3.

It does not depend on x. That is 2. (Lines do cross frequency zero inside the window. They do so in pairs t, -t, at one x, and change nothing.)

**6. The sum.** The irreducible representations of G' with a character that is not 0 outside G are the pairs of lifts, X and -X, of the kept rho. So by the
orthogonality of characters and step 3, the sum over the kept rho of F_c conj(F_c') is half of 8N + 8N when c = c', and 0 when not. Then the sum of n_r n_s
is (1/64) 8N times the sum over c of e(-(r - s)c/8), which is **N/2 for r = s and 0 for r - s = 1, 2, 3.** So the sum of S^2 is 4 x N/2 = 2N. That is 1.

**7. The end.** A kept rho of level N is one of level 2N too, with the same S. If only finitely many rho had S not 0, the sum would stay bounded. It is 2N. From N to
2N it grows by 2N, so something is new. No line of 1' x rho stands at frequency zero at x = 0: 1'(a) rho(a) has eigenvalues w times a root of 1 of order 2^m. So
T-MIRRORS-INDEX holds, trace m = -S/2 is a whole number, and S not 0 gives |S| >= 2 and a zero mode. The same at each x of 2. That is 3.

## Level 32, by group theory (`run.txt`)

My expectations were pushed first, in `c3dfbc161`.

| level | kept rho | bundles with S = +-2 / +-4 | sum of S^2 over 1' |
|---|---|---|---|
| 8 | 24 | 24 / 0 | 16 |
| 16 | 48 | 48 / 0 | 32 |
| 32 | 96 | **80 / 6** | **64** |

- **The theorem's 64 is met,** and the 96 kept representations.
- **One guess was wrong.** I expected 96 bundles with S = +-2 and none larger. There are 80, and six with S = +-4, two each in the families 2, 2' and 2''. Such a bundle
  holds at least two protected waves at once, which no lower level has. **So the count of bundles does not go on doubling; the sum of S^2 does.**
- **Waves at level 32:** at least 44 in the families 1', 1'' and 2, where no line can stand at frequency zero. At least 92 in all, if none of the bundles
  with S = +-2 or +-4 in the other four stands at a wall. That I did not check.
- The sums in the other families are 2N for 1'' and 2, 2.5 N for 2' and 2'', 1.5 N for 1 and 3 at all three levels: computed, not proved.

## Checked

- `tower_check.py`: the finite facts of steps 1 and 3; steps 2 and 3 at N = 8 over the whole group; steps 4 to 6 on level 8's matrices, at 480 turns.
- `twisted.c` and `signs_from_classes.py`: another route to S, from classes and not from matrices. It gives the census's 24 and 48, family by family.

## Not claimed

- Anything about levels that are not powers of 2, or about how fast the number of bundles grows. Proved is one new at each step, for 1' and for 1''.
- That |S| stays bounded. It does not look so.
- What selects a level. This says that along 2^k the object's own mirror does not.

**Where to attack it:** step 3, the case c' = 5c, where the image being smaller than SL(2) is what decides; and step 1, on which steps 2 and 3 rest.

0 of 19.
