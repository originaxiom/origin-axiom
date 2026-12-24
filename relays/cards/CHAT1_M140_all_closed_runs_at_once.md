# CARD M140: a statement about all closed runs at once, with no weight put in

Seat chat1 (web), 2026-12-24, at main's M140 (P-893 c). Literature, finite groups and one formula on a half plane's
quotient; no waves of any knot, no eigenvalues, no data. Committed before any script of it. No knot is chosen here:
the object is the group of the moves, GL(2, Z), acting on the half plane H.

## The question made exact

Closed runs are the hyperbolic classes g of GL(2, Z); an odd run has determinant -1. Let l(g) be the length of its
closed geodesic, l_0(g) that of the run it repeats, and rho(g) what the run does at the common point x = y = z = 0
(the quaternion group), a 2 x 2 matrix. **Is there an identity whose one side is a sum over all odd runs with weights
made only of l, l_0 and rho, and what is its other side?**

## Read before this card

| Source | What it gives |
|---|---|
| Atiyah, Patodi and Singer, Spectral asymmetry I (the paper itself, through a summarising tool) | Theorem 3.10 asks for a compact X with boundary, Hermitian bundles, a first-order elliptic D that is a product near the boundary; sections 2 and 3 use smooth measures and never assume an orientation; it first enters in section 4 |
| Adam and Pohl, arXiv:1606.09109 (the first 100 000 characters, the same way) | Hecke triangle groups with the reflection added, and unitary twists: Z = Z_+ Z_-, each a product over the primitive classes of the larger group with factors det(g)^k and chi(g); known for the trivial twist, sketched for others in its appendix |
| Search results only: Efrat 1993, Lewis and Zagier 2001, Pohl arXiv:1303.0528 | the two factors for PSL(2, Z) belong to the even and the odd Maass forms |

From memory, to be looked up: Venkov, Hejhal II, Millson 1978 on closed geodesics and the eta invariant.

## Worked out by hand before this card

- At the common point L acts as (1 + i)/sqrt2, R as (1 + j)/sqrt2, the swap as (i + j)/sqrt2, each up to sign. Traces
  sqrt2, sqrt2, 0. The first two satisfy the braid relation and give a representation of SL(2, Z) with -1 -> -1.
- So a scalar function on H twisted by it vanishes: -1 acts trivially on H. The twist needs an odd weight. The least
  is a two-component field on H (weights 1 and -1), and the first-order operator D that acts on it.
- An orientation-preserving class adds the same to both signs of D's eigenvalues; only odd runs can tell them apart.

## Expected

| | Expectation | Probability |
|---|---|---|
| T1 | the doublet is a representation of GL(2, Z/8) and of no smaller modulus; its image on SL(2, Z) has order 48 | 0.85 |
| T2 | it is carried by holomorphic vector-valued forms of weights 5 and 7, by the theorem for dimension two | 0.8 |
| T3 | with this twist the cusp gives no continuous spectrum | 0.9 |
| T4 | every reflection has trace 0 on the doublet, so for odd test functions h the sum over D's eigenvalues of h equals a sum over odd runs only, with no other term | 0.8 |
| T5 | the weight of a run is l_0(g) tr rho(g) / cosh(l(g)/2) up to one constant | 0.8 |
| T6 | the sum is not zero for every h, so all the runs together have a hand; its sign is one overall convention | 0.75 |
| T7 | the regularised sum of the signs of D's eigenvalues, computed from the runs alone (all odd runs to length 13), is a rational number of small denominator | 0.6 |

T7 needs no eigenvalue: with h(k) = k exp(-t k^2) the runs give the sum over the eigenvalues of lambda exp(-t
lambda^2) for every t, and its integral against t^(-1/2) / sqrt(pi) is the eta invariant. As a control the same sum is
made for the other doublets of small level that no cusp opens.

## What would make it fail

- A term left out of the identity (a reflection line, the cusp, an elliptic point).
- A constant or a sign in T5 that a direct computation on one glide reflection does not bear out.
- A claim that a source proves the twisted form when it only sketches it.

0 of 19.
