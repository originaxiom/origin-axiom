# The hand at every finite state: what I expect, written before any code

**The advisor seat, 2026-12-24.** The proposal main approved in M154. No code of this has run when this page is pushed. Data-free; 0 of 19. It says nothing on P-900.

## The question

B2053 answers for the common point, the one state every move keeps. The other states with a finite image are permuted by the moves in finite orbits. **For each orbit: which of the
closed runs that bring a state back, with an odd number of swaps, carry a one-handed wave there? And does the list single the common point out?**

## What is computed

- **A state:** a surjection of the free group on a, b onto a finite group G with a faithful irreducible representation rho of G, up to equivalence. The moves L, R, P act on the states.
- **The room for waves:** W, the part of the state on which l = [a, b] is -1. If W = 0 there is no wave on any run (T-MIRRORS-INDEX-EVERY-RUN).
- **The hand:** a run that brings the state back has a lift X, up to a phase e(t). It keeps W. S(t) is the sum of the signs of the imaginary parts of e(t) times X's eigenvalues on W, and the
  net hand is -S/2. X runs through a finite set, up to phase, so all runs are done at once, as in B2053.
- **The order,** the one choice put in: by the order of G, all groups of each order, all states of each group. First pass: **every G of order up to 96.** No orbit is left out, and none is
  picked.

## By hand, before the code (the code is to test them)

**H1. In dimension 2 the whole list is known.** l has determinant 1, so -1 on any part means l = -1: a and b anticommute. So the state is the common point times a character of finite order. Two
such characters give the same state when they differ by signs. So the orbits are the points of exact order n on a torus, one orbit for each n = 1, 2, 3, ..., and the common point is n = 1. It is the only
orbit of one state. Every orbit has the common point's shares (1, 1/2, 1/3, 0) and no others; only how often each occurs can change with n.

**H2. When an orbit is silent.** The mean of S^2 over t is (8/pi^2) times the sum over odd m of |tr X^m|^2 / m^2, the trace taken on W. So a run is silent at every t exactly when the odd powers of X all have
trace 0 on W, that is when X's eigenvalues come in pairs +-. An orbit is silent when this holds for all its runs that turn the orientation. It can happen, for instance when every such run
exchanges two halves of W.

## What I expect of the first pass

1. **Orbits with W not 0 mostly have waves:** at least four in five of them.
2. **Some orbits are silent.** I have no example yet.
3. **The common point is the only orbit of one state with W not 0,** up to order 96. I give this about seven in ten. I do not expect it to stay true for all orders.
4. **Shares beyond (1, 1/2, 1/3, 0) occur,** first in dimension 3 or 4, and net hands of size 2 or more occur (S of size 4 or more).

## What would count

- **It says something,** if (3) holds, or if the silent orbits are told by a rule that can be stated without the list.
- **It says nothing,** if every orbit with W not 0 has waves and orbits of one state are common: then having a wave marks nothing, and the common point is only the smallest entry.
- **In between,** otherwise; then I say which part stands.

A wrong guess is reported beside the right answer.
