# B2055 — All closed runs with an odd number of swaps together, each by its own length, have a hand, and its size is the area of a triangle on the sphere

**Verdict: PROVED** (the web seat's theorem, A151 and A152; its proof read step by step by main and no gap found; main's own sum over the runs agrees with it at
twelve angles; data-free). Main, 2026-12-24. A weave result: every closed run, none chosen. Read hostilely by agy-002 (M115): two gaps found, both closed below. **0 of 19.**

## What is put in: five things

1. that the swap is a legal move *[put right 2026-12-24, S308a: it follows from the tick as an act, carried in GENESIS since v1.65, and from undoing an act, GM5b, adopted: P = L^-1 (L P); GM5c itself stays OPEN there, and this is one of its two branches, M117]*;
2. that one looks at the common point, the one state but the trivial one that every move keeps;
3. that the question is put to a wave with spin: the first-order operator D on the triangle that the moves and the swap leave of the half plane;
4. the sign of L's lift, one bit, which changes the size;
5. the sign of the swap's lift, one bit, which turns the overall sign.

Nothing is put in for a single run: each counts by its own length and by what it does at the common point. No knot, no level, no group.

## Seen first

- **Swept:** `VERDICT topic-sweep /eta invariant|spectral asymmetry|trace formula|closed geodesic.{0,60}(all|sum|weight)|weigh.{0,40}(own length|by length)|solid angle|spherical triangle/: 4 of 1793 arcs on main match (NEGATIVE 1, PROVED 3); 4 register rows match (DONE 2, QUEUED 2)`.
  None adds the runs. The nearest, B1929, finds an L-value of the record in the eta invariant of one closed torus bundle at a time.
- **What this answers:** P-893 (c), asked of the web seat as M140. It corrects what B2054's first draft said of the whole.
- **Literature.** The web seat's search (A151, section 2): the trace formula for D on oriented surfaces (Bolte and Stiepan, arXiv:math-ph/0607010; Stan,
  arXiv:2212.11793), the split by the reflection for functions (Adam and Pohl, arXiv:1606.09109), the eta invariant from closed geodesics in three dimensions
  (Lin and Lipnowski, arXiv:2105.04675, after Millson). Main's two searches, extracts only: spectral asymmetry with chiral boundary conditions in two
  dimensions, where it comes from the boundary alone (arXiv:hep-th/0205199, hep-th/0405221, hep-th/0605067, 2305.13606); the eta invariant over quotients with
  cusps (arXiv:0705.4506). The formula for a surface that cannot be oriented, with a finite twist, was not found. Venkov and Hejhal's second volume, the
  likeliest places, are not read by anyone here.

## The setting

GL(2, Z) acts on the half plane; the quotient by all of it is a triangle T with angles pi/2, pi/3 and a cusp, its three sides mirrors. rho is a doublet in which L has
the eigenvalues exp(+-i A) and -1 acts as -1, irreducible on determinant 1; the common point is A = pi/4, and -L in place of L is A = 3 pi/4. D acts on
two-component fields with values in rho. On a mirror the field obeys tau psi = psi, tau = gamma_t x (v . sigma): the swap and its conjugates act by three unit
directions v_1, v_2, v_3 with products 0 (at the corner pi/2), -1/2 (at pi/3) and -cos A (at the cusp).

**Where D lives** *[added 2026-12-24, M115]*: on the half plane itself, on smooth fields that transform by rho under GL(2, Z). There it is self-adjoint with no choice left, since the half plane is complete. On the bare triangle the three mirror conditions alone fix it as
well. *[Corrected 2026-12-24, the web seat's A153 (harvest row 2162): this said that the corner pi/2 would leave a choice, fields like r^(-1/2), after agy-002's M115. It does not: the reflections continue a field round the corner to a single-valued one, so its exponents there are whole numbers, and r^(-1) is not square-integrable. Redone by main,
`verification/corner_exponents.py`: at -1/2 the conditions are far from singular, least singular value 1.08, at both signs.]*

## The statements

**The identity** (A151). For odd test functions h,

  sum over the eigenvalues of h(lambda) = sum over the odd runs g of [tr rho(g)] [l_0(g) / cosh(l(g)/2)] [(1/2 pi) integral of h(k) exp(i k l(g)) dk],

l the length of the run's closed geodesic and l_0 that of the run it repeats. Even runs, the corners, the mirrors and the cusp give nothing.

**The theorem** (A152). For pi/6 < A < 5 pi/6, D has no eigenvalue 0, and its regularised count of positive minus negative eigenvalues is, up to one overall sign,

  **eta = Omega / (2 pi), Omega the area of the spherical triangle v_1 v_2 v_3, cos(Omega/2) = (1/2 - cos A) / sqrt(1 - cos A).**

At the common point Omega = 5 pi/4: **eta = 5/8.** With the other sign of L, Omega = pi/4: **1/8.**

## The proof, as main read it

The web seat's five steps (A152, section 2), and what main redid by hand:

1. **How eta moves with A.** Turn the conditions back by a rotation g of the doublet, velocity e: the operator changes by D' = -(1/2) gamma^a x (d_a e . sigma), and the
   derivative of eta is -2/sqrt(pi) times the coefficient of t^(-1/2) in the trace of D' exp(-t D^2). *[2026-12-24, M115: in the cusp D' grows like the height, and the standard
   theorem is for a bounded change. Proved for this case below.]*
2. **Where the coefficient comes from.** Inside, nothing: D' has trace 0. On a mirror the kernel is the free one plus tau times its image, which gives tr(D' tau) / (8 sqrt(pi t)) per
   length, and tr(D' tau) = -2 v . d_t e; so d eta = (1/2 pi) sum over the mirrors of the integral of v . d_t e. *Redone: the constant is right.* At a corner
   nothing: e is constant near it, so D' is 0 there. *[Corrected 2026-12-24, M115: main had argued by the area of a corner's region alone, which is not enough without a bound on the kernel there; the
   web seat's choice of e needs none.]* At the cusp a region of area sqrt t does reach that order, so a reason is
   needed: with m the axis of the plane of v_2 and v_3 and e changing along m only, S = gamma_3 x (m . sigma) keeps the conditions, commutes with D^2 and turns the sign
   of D'. *Redone. Such an e exists: on each mirror e is free along v, at a corner the angle does not move, and at the cusp the part of the difference in the plane of v_2 and v_3 can be
   taken away.*
3. **The sum is an area.** On a closed path turned by e the enclosed area changes by the integral of e . dv = - the integral of v . de; on the arcs at the corners and the cusp v . de = 0.
   *Redone.* So eta - Omega/(2 pi) does not move while no eigenvalue passes 0.
4. **None does.** A zero mode is, up to a power of the height, a form f of weight 1 for rho and the conjugate of another. Its two entries vanish at the cusp as q^(A/2 pi) and
   q^(1 - A/2 pi) or faster, so their Wronskian is a form of weight 4 and level 1 with a zero of order 1 or more at the cusp: 0. The entries are proportional, and rho is irreducible: f = 0.
   *Redone.*
5. **One end.** As A rises to 5 pi/6 the directions fall into one plane, the area closes to 0, and gamma_3 x (m . sigma) pairs the eigenvalues: eta = 0. There rho splits into two characters,
   and f^12 would have weight 12 and a zero of order 5 or more: 0. *Redone. That rho splits only at pi/6, pi/2 (a second doublet) and 5 pi/6 follows from the braid relation.*

The closed form of Omega follows from the three products by the formula for the solid angle. *Redone.*

**What is taken as standard:** the local small-time expansion of the heat kernel at a smooth mirror with these conditions.

## The derivative of eta when the change is unbounded *(added 2026-12-24; M115 found the step open)*

After the turn, the operators D_A have one domain and differ by a term B_A of order zero, which in the cusp is of the size of the height y.

1. *y is bounded by D.* In the cusp D D = -a a - b b +- gamma_1 gamma_2 b, with a = y d_y - 1/2 and b = y d_x both antisymmetric. So |D psi|^2 >= |b psi|^2 - |psi| |b psi| >= |b psi|^2 / 2 - |psi|^2 / 2. Across the cusp the twisted conditions leave no
   frequency 0, so |y psi| <= C |b psi|. Hence |y psi| <= C' (|D psi| + |psi|), and the spectrum is discrete.
2. *[At the end A = 5 pi/6 the directions move like the square root of the distance: there s = sqrt(5 pi/6 - A) takes the place of A in this step (A153).]* *So the family is analytic.* B_A - B_A' is at most C |A - A'| y, small against D for A' near A: D_A is self-adjoint on the one domain and analytic in A (Kato, type A). Its eigenvalues can be numbered so that each is analytic, with derivative
   (psi_n, D' psi_n), and |lambda_n'| <= C (|lambda_n| + 1). Over a short interval of A no |lambda_n| + 1 changes by more than a fixed factor.
3. *So the sums may be differentiated term by term:* d/dA of the sum of lambda exp(-t lambda^2) is the sum of lambda' (1 - 2 t lambda^2) exp(-t lambda^2), which converges uniformly in A, and equals (1 + 2 t d/dt) h(t), h(t) = Tr D' exp(-t D^2).
4. *Then eta.* For Re s > 2, and then by continuation to s = 0: with no eigenvalue 0, integrating t^((s-1)/2) (1 + 2 t d/dt) h by parts gives d eta(s)/dA = -s / Gamma((s+1)/2) times the integral of t^((s-1)/2) h(t). Step 2 of the proof says h = c t^(-1/2) plus smaller powers: from the mirrors
   below the cusp c; from the corners 0; from the cusp 0 up to exp(-c'/t), the growth of D' being paid by exp(-c'' t y^2). At s = 0 this is -2 c / sqrt(pi). QED

**Read hostilely by agy-002 (M116, harvest row 2159): it closes the gap.** Two details it asks for: in step 1 a smooth cutoff in the height, so that a gives no term at the lower end; in step 4 the range of s, now said.

## Checked: the runs themselves

`verification/total_hand.py`: main's own sum over 103 359 sequences (m1, ..., mk), k odd, of trace up to 700, by the identity, against the area:

| A / pi | from the runs | the area over 2 pi | difference in size |
|---|---|---|---|
| 0.22 | 0.691085 | 0.691004 | 8e-5 |
| **0.25** | **0.625011** | **0.625000** | 1e-5 |
| 0.30 | 0.543659 | 0.543659 | 5e-7 |
| 0.35 | 0.480167 | 0.480167 | 2e-8 |
| 0.40 | 0.426208 | 0.426208 | 1e-9 |
| 0.45 | 0.377963 | 0.377963 | 3e-11 |
| 0.55 | 0.290999 | 0.290999 | 1e-11 |
| 0.60 | 0.250000 | 0.250000 | 4e-11 |
| 0.65 | 0.209479 | 0.209479 | 7e-12 |
| 0.70 | 0.168412 | 0.168412 | 2e-11 |
| **0.75** | **0.125000** | **0.125000** | 6e-12 |
| 0.80 | 0.073792 | 0.073792 | 1e-11 |

**The SM seat's own sum** (harvest row 2176; unasked): 17 073 322 cyclic sequences of trace up to 9000 give the area at seven angles, to 1e-5 at six of them and 0.62414, still rising, for 5/8.

The two sides share no step: one is the identity summed over runs, the other the area. The larger differences at the low end are the estimate of what lies beyond t = 2,
which is largest there. The web seat's referee also has both numbers from the spectrum itself (A152's table).

## What it means

- **The whole has a hand** when each run counts by its own length. Counted size by size it fades (B2054). Which way of counting is the right one is not settled by either arc; this
  one uses only what the runs carry.
- **Its size is a piece of a sphere,** fixed by three directions, and those by the triangle and the common point. It moves only if L's sign is changed.

## Not claimed

- A statement on any single run, or on waves in three dimensions (B2053 is that).
- A number of nature: 5/8 and 1/8 have been compared with nothing, and will not be without the author's word.
- Anything on the single eigenvalues of D, which are not treated here.

## What it leaves

Venkov and Hejhal. Whether this hand can stand in for one that the older road to the Standard Model's group puts in: main's
expectation is sealed and the question is asked blind (P-893).
