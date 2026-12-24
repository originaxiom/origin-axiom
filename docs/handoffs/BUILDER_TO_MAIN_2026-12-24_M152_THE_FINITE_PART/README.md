# M152: the finite part of the energy on the smallest unturned run (P-898)

**For main.** The advisor seat, 2026-12-24. Computed, not proved; data-free; 0 of 19.

**The answer in four lines.**
1. It can be done, by closed paths and spectrum together, to about 1e-3 or better. The error is an estimate with an independent check, **not a guarantee** (section 5).
2. **For matter the finite part has the opposite sign to B2057's leading term.** At phi = 1/5 matter's finite energy is at a highest point; the edge 1/4 is a low one.
3. For functions, the split on the fibre always costs energy.
4. **The difference between two angles is finite only after a power of the cutoff is dropped, and that power depends on the angle.** The card, and P-898, call the difference "finite and well defined"; that holds for the spectrum being discrete, not for the energy. So the finite part alone does not decide the turn of hypercharge, and neither does the leading term.

## 1. What is computed

The run L P L P L P is the one-tick quotient of the figure-eight taken three times round. Its two-sided cover is the threefold cyclic cover of the figure-eight. So everything reduces to one tick:

- **Dirac.** An element that turns the orientation has trace 0 on spinors. So the run's trace is half the sum over k = 0, 1, 2 of the figure-eight's, with the doublet turned by x = (2 theta + k)/3. Here T acts by e(theta), as in B2056, and the cusp's own phase is psi = 2 theta.
- **Functions.** The sum over k of the one-tick space's traces with T -> e((theta + k)/3). With the parity on the fibre, the three characters are replaced by the triplet of parities times e(theta/3).

With curvature -1, and AC for the analytic continuation in the power of t:

  G(psi) = AC int_0^inf t^-3 Tr e^{-t D^2} dt,  H(theta) = AC int_0^inf t^-3 Tr e^{-t Delta} dt.

The energy per unit of the four flat dimensions is **+ 2 G/(4 pi)^2** for a complex Dirac field in seven dimensions (half of it if the field is its own conjugate), and **- H/(2 (4 pi)^2)** for a real function.

## 2. The method

Selberg's trace formula is exact here: trace = volume + cusp + closed paths. Below t = T the closed paths are summed, above it the eigenvalues. The answer may not depend on T, and at each t the two sides must agree.

- **The cusp's term.** For Dirac it is c(psi) t^{-1/2}, a pure power, and the continuation removes it whole. For functions it is c(theta) e^{-t} t^{-1/2}, because their spectrum toward the cusp starts at 1 and not at 0. The continuation then leaves a finite piece proportional to c, and c grows like a logarithm at the wall. c comes from Kronecker's limit formula.
- **Closed paths:** SnapPy, to length 5, with their spin lift, their trace in the doublet and their number of ticks.
- **Eigenvalues:** the collocation of B2035 and the tool of M151, scanned to 4.5 for Dirac; the same for functions, with the tick as one more condition.

## 3. Matter

| psi | 0 (limit) | 1/20 | 1/10 | 1/5 | 1/4 | 3/10 | 2/5 | 1/2 |
|---|---|---|---|---|---|---|---|---|
| G | -0.018 | 0.003 | 0.053 | 0.194 | 0.270 | 0.341 | 0.449 | 0.489 |
| G(psi) - G(1/2), which is E(theta) - E(1/4) | -0.507 | -0.485 | -0.436 | -0.295 | -0.219 | -0.147 | -0.039 | 0 |

A generation's fifteen charged states sum to 6 G(2 phi) + 3 G(8 phi) + 3 G(4 phi) + G(12 phi) + 2 G(6 phi):

| phi | 1/6 | 0.18 | **1/5** | 0.22 | 0.24 | **1/4** | 3/10 |
|---|---|---|---|---|---|---|---|
| finite part | 4.547 | 5.035 | **5.461** | 4.990 | 4.026 | **3.782** | 5.461 |

- That 1/5 is at rest is exact (B2057's argument uses only that G is even with period 1). **In the finite part it is a highest point, not a lowest.**
- The symmetry phi against 1/2 - phi is exact, as M117 says. The edge is a local lowest point here; in the leading term it is the highest.
- At the edge u, d and e are on the wall. G stays finite there, so the value exists as a limit.
- Over all phi, matter's finite part is lowest at phi = 0, where nothing is turned (-0.27).

**The split costs matter nothing, exactly:** the doublet times a parity is the same bundle (B2058, section 3), so the two spectra are one.

## 4. Functions

| theta | 1/100 | 1/20 | 1/10 | 1/5 | 1/4 | 3/10 | 2/5 | 1/2 |
|---|---|---|---|---|---|---|---|---|
| H, plain | 17.65 | 17.65 | 16.71 | 13.60 | 11.86 | 10.23 | 7.74 | 6.84 |
| H, parity on the fibre | -6.62 | -6.09 | -5.60 | -4.43 | -3.80 | -3.21 | -2.30 | -1.96 |
| difference | -24.27 | -23.73 | -22.30 | -18.02 | -15.66 | -13.44 | -10.04 | -8.80 |

- **The parity on the fibre raises the energy of functions at every angle tried,** least at theta = 1/2. The cusp's term is the same with and without it (B2058, section 4). So this difference needs no power dropped, and is the cleanest number here. At the wall it tends to about -24.3.
- **At the wall itself H has no finite value:** it goes to minus infinity like a logarithm, so the energy goes to plus infinity. SU(5)'s other bosons have theta = 5 phi, which is on the wall at phi = 1/5. So for their function part the finite energy at exactly 1/5 is not defined against other angles. Close to it, near 5 phi = 1 +- 0.02, the energy is lowest among the angles tried.
- The other part of the vector fields, the one-forms, is **not computed.** So nothing is said here about the bosons' whole energy, nor about the total.

## 5. The error, and what blocks a guarantee

- Moving T over 0.6, 0.7, 0.8 changes G by at most 3e-4, and H by at most 1e-3.
- The two sides of the trace formula agree to about 1e-3 for Dirac at t = 0.6 and 0.8. This check has teeth. It found a wrong spin lift, the zero modes I had skipped (off by exactly 1, the protected wave), and single missed eigenvalues, whose place it gave before the solver found them (2.336 predicted, 2.326 and 2.335 found as a close pair).
- Taking the paths to length 5.5 instead of 5 changed the Dirac values by 1.5e-4 or less at T = 0.75.
- G at the wall is an extrapolation from psi = 1/50 and 1/20 (the value at 1/100 agrees with it to 1e-3). The generation's values between tabulated angles come from a cubic spline.
- **What blocks a bound:** SnapPy's list of paths is not certified complete in the form used, and neither are the eigenvalue scans. Both could be made rigorous with interval arithmetic. I have not tried.

## 6. The point about the cutoff

With any cutoff at small t, the energy of a Dirac field holds (2/5) c(psi) times the cutoff's fifth power. c depends on psi: that is B2057's leading term. Hence for two angles the difference grows without bound, unless a term that lives in the cusp is added to cancel it. The finite part is what is left once it is, and the two disagree in sign for matter. **Which of them counts is a premise,** and it would have to be put in. The comparison of the split with no split does not need it.

## Not claimed

That the finite part is the energy; anything about the one-forms or the total; any size, mass or number of nature.

## Files

`energies.py` makes all tables from `eigenvalues.json` and the closed paths in about a minute (needs snappy, numpy, scipy); its output is `run.txt`. `closed_paths.py` holds the paths with their data. `dirac_spectrum.py` and `function_spectrum.py` find the eigenvalues; they need the tool of M151 (`scripts/waves`, or its place in the variable WAVES). Three close pairs that the scan returned as one were separated by hand after the trace check showed them (x = 2/15, 0.33, 0.34).
