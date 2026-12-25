# K10, second computation: the binary cubic of the two waves

This is a blind computation. It uses only the task text. No script, plan or
result of the other computation was opened. Pure geometry; nothing is compared
with physical data.

## Method

1. `spaces.py`. The run gives the bundle word. The longitude is the slope whose
   filling has first Betti number 1. The filling slope meets it once and has a
   translation at a right angle to it (cosine below 1e-14). The volumes agree
   with the six given ones. Face pairings come from the high precision Dirichlet
   domain. Then a base point of our own is chosen: the outer radius of its
   domain is made small. The domain is rebuilt there.
2. The cocycle comes first, by linear algebra: a_(gh) = a_g + g a_h for all
   triples of face elements. The solutions have dimension 6 = 4 + 2. The largest
   "zero" singular value is 4e-13, the next one is about 1.
3. `waves.py`. The function f is a sum of exact solutions of Lap f = 3 f:
   plane waves u^-3 with u = -<x, xi>, xi null, spread evenly over the sphere at
   infinity, plus linear functions. No separation of variables. A second family
   is used as a cross-check: point sources exp(-2r)/sinh r, centres at distance 3.
   All second derivatives are analytic. The fit asks for
   V(gx) = g V(x) + a_g (V = f and its gradient as a 4-vector) and
   h(gx) = g h(x) at random points of the faces.
4. `main.py`. The integrals use a smooth partition of unity over the group,
   b/B with b = exp(-al cosh d), and a cubic lattice in normal coordinates,
   turned and shifted at random. Points are folded into the domain. The volume of
   N is recovered as a test.
5. `check.py`, `extra.py`. Tests, see below.

Conventions: |h|^2 = h_ij h^ij, c = sqrt(V) * integral of det,
delta = 3 beta - alpha mod 2 pi, defined up to sign.
W = V * integral |h|^4 / (integral |h|^2)^2.

## Table (best setting)

| run | V | \|A\| | \|B\| | delta | W min | W max |
|---|---|---|---|---|---|---|
| FFFFF | 4.686034 | 0 (< 1e-7) | 0 (< 1e-7) | not defined | 1.013648 | 1.013648 |
| LFLFLF | 5.333490 | 0.121059 | 0 (< 1e-7) | not defined | 1.111331 | 1.111331 |
| LLFLFLF | 6.312196 | 0.108058 | 0.025972 | 0 | 1.086428 | 1.298356 |
| LLFFFFF | 6.608600 | 0.050209 | 0.083721 | 0 | 1.023574 | 1.450542 |
| LFFLFFF | 7.433485 | 0.025405 | 0.114067 | pi | 1.024857 | 1.289894 |
| LLFLLFLF | 7.517690 | 0.092875 | 0.060064 | pi | 1.075071 | 1.333171 |
| FFFFFFF | 9.882283 | 0 (< 1e-7) | 0 (< 1e-7) | not defined | 1.089301 | 1.089301 |
| LLLLFLFLF | 6.911754 | 0.090742 | 0.055275 | 0 | 1.087414 | 1.826539 |

delta is 0 or pi within 1e-6 wherever both |A| and |B| are not zero. This was
not put in; it came out.

## Convergence (|A|, |B|)

s1: 400 plane waves, lattice step 0.25. s2: 800, step 0.2. s3: 1200 (1600 for
the last run), step 0.15. s4: 1000 point sources, step 0.2.
s5: another base point 0.6 to 0.9 away, 1400 plane waves, step 0.2.
"jump h" is the largest mismatch of h across the faces at 400 fresh points,
divided by the mean size of h, in s3.

| run | s1 | s2 | s3 | s4 | s5 | jump h |
|---|---|---|---|---|---|---|
| LFLFLF, \|A\| | 0.1210598 | 0.1210593 | 0.1210593 | 0.1210593 | 0.1210593 | 1e-6 |
| LLFLFLF, \|A\| | 0.1080589 | 0.1080582 | 0.1080582 | 0.1080582 | 0.1080581 | 4e-6 |
| LLFLFLF, \|B\| | 0.0259713 | 0.0259715 | 0.0259715 | 0.0259715 | 0.0259717 | |
| LLFFFFF, \|A\| | 0.0502112 | 0.0502087 | 0.0502087 | 0.0502086 | 0.0502089 | 2e-5 |
| LLFFFFF, \|B\| | 0.0837257 | 0.0837215 | 0.0837215 | 0.0837213 | 0.0837219 | |
| LFFLFFF, \|A\| | 0.0254063 | 0.0254047 | 0.0254047 | 0.0254047 | 0.0254047 | 7e-6 |
| LFFLFFF, \|B\| | 0.1140675 | 0.1140669 | 0.1140670 | 0.1140669 | 0.1140669 | |
| LLFLLFLF, \|A\| | 0.0928766 | 0.0928746 | 0.0928746 | 0.0928745 | 0.0928746 | 2e-5 |
| LLFLLFLF, \|B\| | 0.0600565 | 0.0600641 | 0.0600641 | 0.0600641 | 0.0600640 | |
| LLLLFLFLF, \|A\| | 0.0907539 | 0.0907423 | 0.0907424 | 0.0907425 | 0.0907423 | 3e-5 |
| LLLLFLFLF, \|B\| | 0.0552936 | 0.0552763 | 0.0552747 | 0.0552778 | 0.0552705 | |

For FFFFF and FFFFFFF both numbers fall with the setting: about 1e-6 and 1e-5
in s1, below 1e-7 in s3.
For LLLLFLFLF two more runs (1200 and 2000 waves, `extra_out.txt`) give
0.0907424 and 0.0552747 again.

Digits reached, by the spread of s2 to s5: about 6 decimals for |A| and |B| on
the first seven runs. For LLLLFLFLF the coarser settings spread by 7e-6 in |B|;
the three finest agree to 1e-7. W: 5 to 6 decimals (s5 is off by 1e-5 for
LLFFFFF and 1e-4 for LLLLFLFLF, where its domain is large).

## Tests

- Count of waves. From the cocycle: exactly 2. Without the cocycle, matching
  only h across the faces: two singular values between 4e-5 and 9e-4, the third
  at 0.23 to 0.62. So 2 comes out by itself, twice.
- Trace of h: below 1e-10 of its size. h x = 0: 1e-14 to 1e-13.
- Curl of h by central differences: below 1e-9 of its size.
- h against Hess f - f g by differences of f: 1e-4 at step 0.004, 4 times less at
  step 0.002, as expected for the error of the difference formula.
- Volume from the lattice: error below 1e-7 in s3.
- Plain quasi-random points in the domain (5e4 to 2e5 points): |A|, |B| within
  1e-4, volume within 1e-3 relative.
- The normal form: 3x3 determinants on 12 points of the circle for LLFFFFF give
  |A| 0.05021, |B| 0.08372, delta 0 (1e-4), and no other harmonics.

## Not done

- No interval bounds. All numbers are floating point, with errors judged from
  the spread of settings.
- That A and B vanish, and that delta is 0 or pi, is seen in numbers only. No
  symmetry argument is given here.
- Group matrices are used in double precision (products of faces close to 1e-11).
- The filling, its volume and the first list of group matrices rest on one
  library (SnapPy). The cocycle and the second domain are computed here.
