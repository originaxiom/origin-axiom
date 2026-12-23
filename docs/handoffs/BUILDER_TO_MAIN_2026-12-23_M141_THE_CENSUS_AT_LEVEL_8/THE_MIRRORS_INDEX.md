# Why the mirror's signs find the protected waves: an index of the mirror

The advisor seat, 2026-12-23. Not asked for by main; for a hostile reading. No level beyond 8 was looked at.

**Statement.** M is the figure-eight's space, E a flat unitary bundle on it that the mirror T keeps, T(z, t) = (conj z + p, t),
p = (1 + sqrt-3)/2, and D the Dirac operator in E. Suppose no line at the cusp has frequency zero. Let S be the sum of the signs
of `bundles.cusp_signs`. Then the mirror's operator m on the zero modes has **trace m = -S/2.**

**What follows,** for such a bundle:
1. It has at least |S|/2 zero modes, and their number has the parity of S/2.
2. This holds at every turn x between two walls, since T keeps the turned bundle and S does not change there. So at least |S|/2 waves
   stay at zero up to the wall. A line that crosses changes the trace by one.
3. The flows of the zero modes come in pairs f, -f, and at least |S|/2 are zero. A lone wave has none. This is the question B2045 left.

**So the 24 bundles of level 8 each hold a zero mode that no turn short of a wall removes, with no solver used:** only the group's
characters and matrices. That each holds exactly one, and that no bundle outside the mirror's reach holds a protected one, is still the
census's word.

## The argument

1. **m reverses D.** (m psi)(P) = X (x) sigma_y psi(T^-1 P), X as in `bundles.mirror`. Then m m = 1 and m D = -D m: in three dimensions
   a reflection reverses the Dirac operator. So m acts on the zero modes. Split the sections by m = +1 and m = -1; D carries one to
   the other, and D+ from the first to the second has index = trace of m on the zero modes.
2. **T moves every point of M.** Let l count the turns round the meridian, l(a) = l(b) = 1. T keeps it, and T T = a, so l(T) = 1/2
   extends it to the group T and the knot's group generate. An element T g then has l = 1/2 + an integer, not 0, so it has infinite
   order and fixes no point. So M/T is a manifold, not orientable, with one cusp (the Gieseking manifold), and D+ is an
   elliptic operator on it.
3. **The cusp becomes a cylinder.** Multiply the metric by t^2 at the end, T-invariantly: it is the flat half-cylinder over the cusp's
   torus. Zero modes correspond, psi = t u. With no zero frequency each decays exponentially, so square-integrable means the same
   on both sides.
4. **The index theorem of Atiyah, Patodi and Singer** gives index D+ = an integral over M/T + eta/2, eta that of the operator A along
   the cusp, on sections with m = +1. The integral is zero, because the dimension is odd. The sign is for D = sigma_t (d/dt + A) with
   t running outward. A has no zero eigenvalue, by the supposition.
5. **Eta.** m sends the frequency k to its conjugate, so only real k count: the lines whose phase along the longitude is trivial, at k =
   2 pi (n + alpha). There A has eigenvalues +|k| and -|k|, and m is -e and +e on them, with e = sign(k) (-1)^n times the line's sign.
   A's own eta is zero, since sigma_t reverses A. So eta on m = +1 is, for each line, minus its sign times
   the sum over n of (-1)^n sign(n + alpha) |n + alpha|^-s at s = 0. That sum is 1/2 + 1/2 = 1 for every alpha in (0, 1). So eta = -S.

## Checked on the waves (`mirror_check.py`, which finds the waves by the solver and then applies m)

| | bundles the mirror keeps | with no zero frequency | trace = -S/2 fails on |
|---|---|---|---|
| level 4 | 56 | 48 | **0** |
| level 8 | 168 | 144 | **0** |

- m carries each zero mode to a zero mode, and m m = 1. **The sign was predicted, not fitted:** S alone had only been read up to sign.
- Five bundles of level 4, each at eleven turns, on both sides of every wall: no failure.

## Where to attack it

- Step 4: whether the theorem is applied to the right operator on a manifold that is not orientable, and its sign.
- Step 3: that nothing is lost at the end when the metric is changed.
- The rule is a lower bound and a parity. It does not say a wave is alone, and says nothing of a bundle the mirror does not keep.
- The tools are standard, and I have not found this use of them, by one search. That is no claim that it is new.

0 of 19.
