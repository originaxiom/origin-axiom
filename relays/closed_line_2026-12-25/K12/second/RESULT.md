# Second computation of E_{1/2} and E_{3/2} (blind)

Only spectral geometry. Nothing is compared with outside data. The other files of the parent folder were not opened.

## Numbers for the kept sign

E_j = (1/(3 pi)) int_0^inf dt/t S_j(t), S_j = K_chi - K_1, K = (1/2) Tr exp(-t D_j^2).

| case | run | volume | E_{1/2} | E_{3/2} |
|---|---|---|---|---|
| 1 | LFLFLF | 5.333490 | -0.08381(1) | +0.18516(1) |
| 2 | FLFLFLLL | 6.709880 | -0.71574(1) | -0.14970(1) |
| 3 | FFFFFL | 6.089650 | -0.21279(1) | +0.23661(1) |

The error in brackets is on the last digit. It covers the change with the splitting time T from 0.75 to 2, with the length cutoff (9, 8.5, 8), and with two ways to fit the low spectrum. Up to T = 1.5 those changes are below 4e-6. At T = 2 with the lowest cutoff they reach 1.1e-5.

S_j(t) for the kept sign, good to about 1e-6:

| case | j | 0.2 | 0.4 | 0.6 | 0.8 | 1.0 |
|---|---|---|---|---|---|---|
| 1 | 1/2 | -0.362707 | -0.210227 | -0.116693 | -0.063000 | -0.033110 |
| 1 | 3/2 | 0.765847 | 0.642390 | 0.447611 | 0.295298 | 0.190815 |
| 2 | 1/2 | -1.247593 | -0.995267 | -0.753664 | -0.571234 | -0.433513 |
| 2 | 3/2 | -0.030135 | 0.140762 | 0.181510 | 0.159966 | 0.121882 |
| 3 | 1/2 | -0.642870 | -0.516431 | -0.367874 | -0.258932 | -0.182317 |
| 3 | 3/2 | 0.635026 | 0.633765 | 0.567946 | 0.495121 | 0.431744 |

## The two other signs (mirror pair, equal numbers)

| case | j | 0.2 | 0.4 | 0.6 | 0.8 | 1.0 | S(inf) | finite part |
|---|---|---|---|---|---|---|---|---|
| 1 | 1/2 | -0.177174 | -0.060421 | -0.013647 | -0.032637 | -0.079665 | -1/2 | 0.0246 |
| 1 | 3/2 | 0.381503 | 0.211049 | -0.082312 | -0.334073 | -0.517650 | -1 | 0.1378 |
| 2 | 1/2 | -0.634972 | -0.577235 | -0.503886 | -0.429506 | -0.362312 | -1/2 | -0.2552 |
| 2 | 3/2 | -0.021231 | -0.062593 | -0.213368 | -0.374886 | -0.513638 | -1 | -0.0237 |
| 3 | 1/2 | -0.332952 | -0.268920 | -0.186777 | -0.125242 | -0.082703 | 0 | -0.1071 |
| 3 | 3/2 | 0.346932 | 0.254888 | 0.036168 | -0.173009 | -0.342705 | -1 | 0.1756 |

Where S(inf) is not 0 the integral E_j diverges for these signs. This happens for j = 3/2 in all three cases. It also happens for j = 1/2 in cases 1 and 2. The finite part is then -(1/(6 pi)) times the log of the ratio of the zeta-regularised determinants without zero modes. In case 3, j = 1/2, it is the integral itself.

## Zero modes (group cohomology, whole numbers)

| case | sign | b1(chi) | kernel of D_{3/2} |
|---|---|---|---|
| 1, 2, 3 | trivial | 0 | 2 |
| 1, 2, 3 | kept | 1 | 2 |
| 1, 2 | mirror pair | 0 | 0 |
| 3 | mirror pair | 1 | 0 |

At j = 1/2 the trivial sign has one zero mode, the constant function. The kept sign has one, a harmonic one-form. They cancel in S. At j = 3/2 the two and the two cancel.

## Formula

Classes of representations: n = 0 (functions), n = 1 (co-closed one-forms), n = 2 (transverse traceless symmetric tensors), spectral parameter nu.

The square of the operator is a shifted Casimir: D_j^2 = -C + (j+1/2)^2 - 1, and -C = 1 + nu^2 - n^2. So

    D_j^2 = (j+1/2)^2 - n^2 + nu^2.

The shift was found from the Lichnerowicz formula on each piece l = j + 1/2 and l = j - 1/2. For j = 3/2 it is 3 on both pieces. For j = 1/2 it is 0 and gives the Hodge Laplacian.

The weight of class n is the number of pieces l = j + 1/2, j - 1/2 with l >= n:

| j | n = 0 | n = 1 | n = 2 |
|---|---|---|---|
| 1/2 | 2, D^2 = 1 + nu^2 | 1, D^2 = nu^2 | - |
| 3/2 | 2, D^2 = 4 + nu^2 | 2, D^2 = 3 + nu^2 | 1, D^2 = nu^2 |

Trace formula, sum over all conjugacy classes c other than 1 (c and its inverse both count), length l, angle th, primitive length l0:

    S_j(t) = (1/2) sum_c (chi(c) - 1) l0 / (2 (cosh l - cos th)) * exp(-l^2/4t)/sqrt(4 pi t) * W_j(t, th)
    W_{1/2} = 2 exp(-t) + 2 cos th
    W_{3/2} = 2 exp(-4t) + 4 exp(-3t) cos th + 2 cos 2 th

The identity term, needed only for the checks, is V/(4 pi^2) int (nu^2 + n^2) dnu for n = 0 and twice that for n = 1, 2.

Conjugacy classes are never sorted. The sum of l0 F over classes equals the sum over all group elements g of F(g) times the length of the axis of g inside the Dirichlet domain. All such g with l <= 9 were listed (about 3e7 per case).

E = geodesic part up to T (closed form in erfc) + low spectrum beyond T. The low spectrum was fitted from the same trace formula with Gaussian windows.

## Checks

1. The volume of the own Dirichlet domain agrees with the volume to 8 digits. Element counts in balls follow the volume.
2. Axis pieces add up to whole multiples of the primitive lengths, powers included. This was looked at for case 1 up to l = 5.5. The kept output shows the first classes.
3. Without chi the function trace goes to 1, the n = 1 trace to -1, the n = 2 trace to 2. For the kept sign the limits are 0, 1, 2. These are the numbers from group cohomology. Nothing was tuned. In case 1 the limits are reached to about 1 percent by t = 2 (the n = 2 trace of the kept sign to 2.5 percent). In cases 2 and 3 some traces are still on the way at t = 3.5, at the rate of the lowest eigenvalue found.
4. Isolated low eigenvalues come out with multiplicities near whole numbers. Where two lie close together the fit shares the weight between them. Then only the sum is near a whole number.
5. Outside check, analytic against combinatorial torsion. It tests the n = 0, 1, 2 parts and the volume terms at once.

| case | sign, coefficients | from geodesics | combinatorial |
|---|---|---|---|
| 1 | trivial, R | 7.20822 | 7.20822 = 2 log(196/V) |
| 1 | a, R | 0.81094 | 0.81093 = 2 log(6/4) |
| 1 | a, R^{3,1} | 9.1289 | 9.1287 |
| 2 | trivial, R | 8.90510 | 8.90505 = 2 log(576/V) |
| 2 | a, R | 1.395 | 1.386 = 2 log(8/4) |
| 2 | a, R^{3,1} | 11.0289 | 11.0289 |
| 3 | trivial, R | 7.47718 | 7.47717 = 2 log(256/V) |
| 3 | a, R^{3,1} | 9.1306 | 9.1287 |

6. A plain numerical integral of S_j with an exponential tail and no fitted spectrum gives the same numbers: -0.08382, 0.18514 (case 1), -0.71578, -0.14969 (case 2), -0.21277, 0.2372 (case 3).

## Doubts

- The torsion check does not reach the kept sign itself, because it has zero modes. There the support is the T independence, the whole-number limits and the shared code.
- The low spectrum comes from the same geodesic list. It is not an independent source. At T = 1.5 it gives about 1 percent of the kept-sign E or less, but 9 percent for j = 3/2 in case 3.
- For the sign a the torsion check is off by 0.008 (case 2, R) and 0.002 (case 3, R^{3,1}). The likely cause is the fit of its low spectrum, where one or more eigenvalues are close to 0 or close together. The kept-sign E does not use that fit.
- The errors are read off from changes of T, cutoff and fit. They are not proved bounds.
- The holonomy matrices come from SnapPy in double precision.
- One earlier pass for case 3 used an unfinished list. Checks 1 to 3 failed at once, and it was redone.

## Files, in order of use

    python3 geom.py CASE
    python3 axes.py CASE 9 FOLDER      (compiles axes.c, about 1 GB of records in FOLDER, 2 to 4 minutes)
    python3 bins.py CASE FOLDER 9
    python3 zeromodes.py
    python3 table.py CASE ; python3 low.py CASE ; python3 final.py CASE ; python3 torsion_check.py CASE
    python3 weights_check.py 1 FOLDER6 6   (FOLDER6: a list made with cutoff 6)

lib.py holds the trace formula. In all outputs "ab" is the kept sign and "a", "b" the mirror pair.
