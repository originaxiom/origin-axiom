# How the volume answers to three changes of a history at once (main, sealed 2026-12-25 evening, before the closed line's K10 had a number and without having seen the web seat's referee's table)

**The question (P-925).** The web seat's A168 and the closed line's plan K10, neither knowing of the other: if what gives mass is a change of the history as well, the volume couples it to matter. With x the size and y, z the two bendings, each normed,
the answer is x^3/(3 sqrt 3) - x (y^2 + z^2)/(2 sqrt 3) + C(y, z). C is the history's own. What is it?

**By hand.** With w = y + i z, C = Re(a w^3 + b w^2 w*). A turn of the two bendings turns a three times and b once. So |a|, |b| and the angle of a b*^3 are the history's own three numbers.
- *The sum of the three strengths, with their signs, is 8 Re(b w) of the giver.* So "the heaviest is the sum of the other two" (the web seat's, for a giver with one common phase) holds on a curved history for every giver just if b = 0.
- *A run that is its own reverse* has one motion more, and it mirrors the plane of the two bendings. So the angle is 0 or a half. On the others nothing asks for that.
- *A run and its reverse close to the same space,* so they have the same three numbers, the angle up to its sign, which nothing fixes.
- A run done five or seven times turns the bendings by a fifth or a seventh: a = b = 0. Done three times: b = 0.
- *Directions that return themselves* (the closed line's word): a cubic form in three unknowns has seven (2^3 - 1), if they are finite in number. One is the size alone, 2 : 1 : 1 on every history. So a curved history has six more, each with three strengths and nothing to turn.

**By machine** (B2080's waves, two orders of the expansion; floating point). The table is the program's own output, below, and below it the directions. The two orders agree to three or four places after the point.
What I had not expected: that a ratio of a hundred and more turns up among the directions (the closed line expects none beyond ten); and that the middle strength is never far below the heaviest: the least is 0.17.

**Not compared with anything measured.**

```
FFFFF: volume 4.686034, 20 faces, radius 1.383
  L = 14 | |a| = 0.00002  |b| = 0.00001  angle of a b*^3 = 0.3992 of a circle | even parts 9e-19, norm 3e-15, trace 2e-09, volume by the poi
  L = 18 | |a| = 0.00000  |b| = 0.00000  angle of a b*^3 = 0.4291 of a circle | even parts 1e-18, norm 2e-14, trace 2e-09, volume by the poi
FFFFFFF: volume 9.882283, 58 faces, radius 1.412
  L = 14 | |a| = 0.00002  |b| = 0.00003  angle of a b*^3 = 0.0803 of a circle | even parts 3e-19, norm 2e-13, trace 2e-09, volume by the poi
  L = 18 | |a| = 0.00001  |b| = 0.00001  angle of a b*^3 = 0.2815 of a circle | even parts 2e-19, norm 1e-13, trace 2e-09, volume by the poi
FFFFLFLL: volume 9.080799, 48 faces, radius 1.481
  L = 14 | |a| = 0.10074  |b| = 0.03229  angle of a b*^3 = 0.2059 of a circle | even parts 2e-17, norm 2e-14, trace 2e-09, volume by the poi
  L = 18 | |a| = 0.10080  |b| = 0.03220  angle of a b*^3 = -0.2062 of a circle | even parts 2e-17, norm 6e-14, trace 2e-09, volume by the po
LFFFFFFF: volume 11.404930, 58 faces, radius 1.545
  L = 14 | |a| = 0.04509  |b| = 0.04488  angle of a b*^3 = 0.0006 of a circle | even parts 1e-17, norm 1e-13, trace 3e-09, volume by the poi
  L = 18 | |a| = 0.04499  |b| = 0.04493  angle of a b*^3 = -0.0000 of a circle | even parts 1e-17, norm 2e-14, trace 3e-09, volume by the po
LFFLFFF: volume 7.433485, 48 faces, radius 1.343
  L = 14 | |a| = 0.02547  |b| = 0.11410  angle of a b*^3 = 0.4999 of a circle | even parts 1e-17, norm 6e-14, trace 2e-09, volume by the poi
  L = 18 | |a| = 0.02541  |b| = 0.11406  angle of a b*^3 = -0.5000 of a circle | even parts 1e-17, norm 1e-13, trace 2e-09, volume by the po
LFLFFFF: volume 8.260902, 52 faces, radius 1.500
  L = 14 | |a| = 0.08987  |b| = 0.03047  angle of a b*^3 = 0.4996 of a circle | even parts 2e-17, norm 2e-14, trace 2e-09, volume by the poi
  L = 18 | |a| = 0.08984  |b| = 0.03047  angle of a b*^3 = -0.4999 of a circle | even parts 2e-17, norm 1e-13, trace 2e-09, volume by the po
LFLFLF: volume 5.333490, 36 faces, radius 1.384
  L = 14 | |a| = 0.12105  |b| = 0.00000  angle of a b*^3 = -0.0876 of a circle | even parts 3e-17, norm 1e-13, trace 2e-09, volume by the po
  L = 18 | |a| = 0.12106  |b| = 0.00000  angle of a b*^3 = nan of a circle | even parts 3e-17, norm 1e-13, trace 2e-09, volume by the points
LFLFLFFF: volume 10.454666, 52 faces, radius 1.470
  L = 14 | |a| = 0.09213  |b| = 0.03570  angle of a b*^3 = 0.4987 of a circle | even parts 2e-17, norm 5e-14, trace 2e-09, volume by the poi
  L = 18 | |a| = 0.09223  |b| = 0.03560  angle of a b*^3 = 0.4997 of a circle | even parts 2e-17, norm 1e-13, trace 2e-09, volume by the poi
LFLLFLLLF: volume 8.002164, 50 faces, radius 1.515
  L = 14 | |a| = 0.08155  |b| = 0.08473  angle of a b*^3 = 0.4330 of a circle | even parts 2e-17, norm 1e-13, trace 1e-09, volume by the poi
  L = 18 | |a| = 0.08153  |b| = 0.08478  angle of a b*^3 = 0.4328 of a circle | even parts 2e-17, norm 8e-14, trace 2e-09, volume by the poi
LLFFFFF: volume 6.608600, 50 faces, radius 1.709
  L = 14 | |a| = 0.05016  |b| = 0.08377  angle of a b*^3 = 0.0001 of a circle | even parts 8e-18, norm 1e-13, trace 2e-09, volume by the poi
  L = 18 | |a| = 0.05021  |b| = 0.08371  angle of a b*^3 = -0.0000 of a circle | even parts 7e-18, norm 2e-13, trace 2e-09, volume by the po
LLFFLFFF: volume 7.962671, 50 faces, radius 1.451
  L = 14 | |a| = 0.03190  |b| = 0.12705  angle of a b*^3 = 0.4043 of a circle | even parts 1e-17, norm 1e-13, trace 2e-09, volume by the poi
  L = 18 | |a| = 0.03189  |b| = 0.12704  angle of a b*^3 = -0.4043 of a circle | even parts 1e-17, norm 1e-13, trace 2e-09, volume by the po
LLFLFFFF: volume 9.080799, 48 faces, radius 1.481
  L = 14 | |a| = 0.10074  |b| = 0.03227  angle of a b*^3 = -0.2054 of a circle | even parts 2e-17, norm 3e-14, trace 2e-09, volume by the po
  L = 18 | |a| = 0.10080  |b| = 0.03220  angle of a b*^3 = -0.2062 of a circle | even parts 2e-17, norm 1e-13, trace 2e-09, volume by the po
LLFLFLF: volume 6.312196, 42 faces, radius 1.492
  L = 14 | |a| = 0.10805  |b| = 0.02596  angle of a b*^3 = 0.0005 of a circle | even parts 1e-17, norm 9e-14, trace 2e-09, volume by the poi
  L = 18 | |a| = 0.10806  |b| = 0.02598  angle of a b*^3 = -0.0001 of a circle | even parts 2e-17, norm 8e-14, trace 2e-09, volume by the po
LLFLLFLF: volume 7.517690, 48 faces, radius 1.543
  L = 14 | |a| = 0.09286  |b| = 0.06011  angle of a b*^3 = 0.4998 of a circle | even parts 2e-17, norm 4e-14, trace 2e-09, volume by the poi
  L = 18 | |a| = 0.09287  |b| = 0.06007  angle of a b*^3 = 0.5000 of a circle | even parts 2e-17, norm 7e-14, trace 2e-09, volume by the poi
LLLFLFFFF: volume 9.464855, 52 faces, radius 1.570
  L = 14 | |a| = 0.10287  |b| = 0.03800  angle of a b*^3 = -0.0967 of a circle | even parts 2e-17, norm 9e-14, trace 2e-09, volume by the po
  L = 18 | |a| = 0.10287  |b| = 0.03793  angle of a b*^3 = -0.0973 of a circle | even parts 2e-17, norm 2e-13, trace 2e-09, volume by the po
LLLLFLFLF: volume 6.911754, 54 faces, radius 2.000
  L = 14 | |a| = 0.09075  |b| = 0.05526  angle of a b*^3 = 0.0017 of a circle | even parts 1e-17, norm 1e-13, trace 4e-09, volume by the poi
  L = 20 | |a| = 0.09075  |b| = 0.05528  angle of a b*^3 = 0.0001 of a circle | even parts 2e-17, norm 2e-13, trace 3e-09, volume by the poi

three ticks in these letters (a = 1/(3 sqrt 6), b = 0):
   N = 0.19245  v = (-0.333, 0.943, 0.000)  strengths 1 : 0.5000 : 0.5000   sum with signs -0.0000
   N = 0.19245  v = (-0.333, -0.471, 0.816)  strengths 1 : 0.5000 : 0.5000   sum with signs -0.0000
   N = 0.19245  v = (-0.333, -0.471, -0.816)  strengths 1 : 0.5000 : 0.5000   sum with signs -0.0000
   N = 0.19245  v = (1.000, -0.000, -0.000)  strengths 1 : 0.5000 : 0.5000   sum with signs -0.0000
   N = 0.00000  v = (-0.577, 0.408, -0.707)  strengths 1 : 1.0000 : 0.0000   sum with signs 0.0000
   N = 0.00000  v = (0.577, -0.408, 0.707)  strengths 1 : 1.0000 : 0.0000   sum with signs -0.0000
   N = 0.00000  v = (-0.577, 0.408, 0.707)  strengths 1 : 1.0000 : 0.0000   sum with signs 0.0000
   N = 0.00000  v = (0.577, -0.408, -0.707)  strengths 1 : 1.0000 : 0.0000   sum with signs -0.0000
   N = 0.00000  v = (-0.577, -0.816, -0.000)  strengths 1 : 1.0000 : 0.0000   sum with signs 0.0000
   N = 0.00000  v = (0.577, 0.816, 0.000)  strengths 1 : 1.0000 : 0.0000   sum with signs -0.0000
FFFFF: |a| = 0.0000, |b| = 0.0000, angle 0.4291
   nothing but the ring: 1 : 0.6667 : 0.3333 and the size alone 1 : 0.5 : 0.5
FFFFFFF: |a| = 0.0000, |b| = 0.0000, angle 0.2815
   nothing but the ring: 1 : 0.6667 : 0.3333 and the size alone 1 : 0.5 : 0.5
FFFFLFLL: |a| = 0.1008, |b| = 0.0322, angle 0.2062
   N = 0.19245  size part 1.000  strengths 1 : 0.5000 : 0.5000   sum with signs -0.0000
   N = 0.18748  size part -0.338  strengths 1 : 0.5199 : 0.2830   sum with signs 0.1970
   N = 0.16140  size part -0.362  strengths 1 : 0.6473 : 0.3666   sum with signs -0.0139
   N = 0.14242  size part -0.381  strengths 1 : 0.7726 : 0.4515   sum with signs -0.2241
   N = 0.03591  size part -0.518  strengths 1 : 0.9573 : 0.2399   sum with signs 0.1973
   N = 0.02145  size part -0.541  strengths 1 : 0.8758 : 0.1372   sum with signs 0.0130
   N = 0.00326  size part -0.572  strengths 1 : 0.7852 : 0.0197   sum with signs -0.1951
LFFFFFFF: |a| = 0.0450, |b| = 0.0449, angle 0.0000
   N = 0.19245  size part 1.000  strengths 1 : 0.5000 : 0.5000   sum with signs 0.0000
   N = 0.15454  size part -0.369  strengths 1 : 0.6887 : 0.0490   sum with signs 0.3603
   N = 0.10393  size part -0.425  strengths 1 : 0.8477 : 0.0283   sum with signs -0.1806
   N = 0.10393  size part -0.425  strengths 1 : 0.8477 : 0.0283   sum with signs -0.1806
   N = 0.06887  size part -0.470  strengths 1 : 0.6517 : 0.5073   sum with signs 0.1590
   N = 0.06887  size part -0.470  strengths 1 : 0.6517 : 0.5073   sum with signs 0.1590
   N = 0.02654  size part -0.533  strengths 1 : 0.4983 : 0.1724   sum with signs -0.3293
LFFLFFF: |a| = 0.0254, |b| = 0.1141, angle 0.5000
   N = 0.19245  size part 1.000  strengths 1 : 0.5000 : 0.5000   sum with signs -0.0000
   N = 0.16286  size part -0.360  strengths 1 : 0.6390 : 0.3271   sum with signs 0.6881
   N = 0.16286  size part -0.360  strengths 1 : 0.6390 : 0.3271   sum with signs 0.6881
   N = 0.15352  size part -0.370  strengths 1 : 0.6952 : 0.6156   sum with signs 0.9204
   N = 0.02731  size part -0.532  strengths 1 : 0.1779 : 0.0164   sum with signs -0.8386
   N = 0.02038  size part -0.543  strengths 1 : 0.2266 : 0.1300   sum with signs -0.6434
   N = 0.02038  size part -0.543  strengths 1 : 0.2266 : 0.1300   sum with signs -0.6434
LFLFFFF: |a| = 0.0898, |b| = 0.0305, angle 0.4999
   N = 0.19245  size part 1.000  strengths 1 : 0.5000 : 0.5000   sum with signs 0.0000
   N = 0.16716  size part -0.356  strengths 1 : 0.6154 : 0.2648   sum with signs 0.1198
   N = 0.16715  size part -0.356  strengths 1 : 0.6155 : 0.2648   sum with signs 0.1198
   N = 0.13041  size part -0.394  strengths 1 : 0.8724 : 0.4140   sum with signs -0.2863
   N = 0.04564  size part -0.504  strengths 1 : 0.9275 : 0.3139   sum with signs 0.2414
   N = 0.01727  size part -0.548  strengths 1 : 0.7776 : 0.1092   sum with signs -0.1132
   N = 0.01727  size part -0.548  strengths 1 : 0.7776 : 0.1091   sum with signs -0.1133
LFLFLF: |a| = 0.1211, |b| = 0.0000, angle 0.0000
   N = 0.19245  size part 1.000  strengths 1 : 0.5000 : 0.5000   sum with signs 0.0000
   N = 0.17994  size part -0.344  strengths 1 : 0.5526 : 0.4474   sum with signs -0.0000
   N = 0.17994  size part -0.344  strengths 1 : 0.5526 : 0.4474   sum with signs -0.0000
   N = 0.17994  size part -0.344  strengths 1 : 0.5526 : 0.4474   sum with signs -0.0000
   N = 0.00833  size part -0.563  strengths 1 : 0.9488 : 0.0512   sum with signs 0.0000
   N = 0.00833  size part -0.563  strengths 1 : 0.9488 : 0.0512   sum with signs 0.0000
   N = 0.00833  size part -0.563  strengths 1 : 0.9488 : 0.0512   sum with signs 0.0000
LFLFLFFF: |a| = 0.0922, |b| = 0.0356, angle 0.4997
   N = 0.19245  size part 1.000  strengths 1 : 0.5000 : 0.5000   sum with signs -0.0000
   N = 0.17133  size part -0.352  strengths 1 : 0.5937 : 0.2684   sum with signs 0.1379
   N = 0.17130  size part -0.352  strengths 1 : 0.5939 : 0.2685   sum with signs 0.1376
   N = 0.12828  size part -0.396  strengths 1 : 0.8921 : 0.4476   sum with signs -0.3397
   N = 0.04742  size part -0.501  strengths 1 : 0.9562 : 0.3278   sum with signs 0.2840
   N = 0.01432  size part -0.553  strengths 1 : 0.7789 : 0.0897   sum with signs -0.1314
   N = 0.01430  size part -0.553  strengths 1 : 0.7788 : 0.0895   sum with signs -0.1317
LFLLFLLLF: |a| = 0.0815, |b| = 0.0848, angle 0.4328
   N = 0.19292  size part -0.333  strengths 1 : 0.4982 : 0.1253   sum with signs 0.3765
   N = 0.19245  size part 1.000  strengths 1 : 0.5000 : 0.5000   sum with signs -0.0000
   N = 0.17680  size part -0.347  strengths 1 : 0.5671 : 0.1525   sum with signs 0.2804
   N = 0.08772  size part -0.445  strengths 1 : 0.9131 : 0.6234   sum with signs 0.7103
   N = 0.08442  size part -0.449  strengths 1 : 0.6508 : 0.4195   sum with signs -0.7687
   N = 0.01048  size part -0.559  strengths 1 : 0.6638 : 0.0649   sum with signs -0.2713
   N = 0.00030  size part 0.578  strengths 1 : 0.6249 : 0.0018   sum with signs 0.3769
LLFFFFF: |a| = 0.0502, |b| = 0.0837, angle 0.0000
   N = 0.19245  size part 1.000  strengths 1 : 0.5000 : 0.5000   sum with signs -0.0000
   N = 0.19064  size part -0.335  strengths 1 : 0.5071 : 0.0588   sum with signs 0.5517
   N = 0.09683  size part -0.434  strengths 1 : 0.7737 : 0.0416   sum with signs -0.2679
   N = 0.09683  size part -0.434  strengths 1 : 0.7737 : 0.0416   sum with signs -0.2679
   N = 0.07555  size part -0.461  strengths 1 : 0.6804 : 0.5676   sum with signs 0.2479
   N = 0.07555  size part -0.461  strengths 1 : 0.6804 : 0.5676   sum with signs 0.2479
   N = 0.00118  size part -0.575  strengths 1 : 0.4432 : 0.0071   sum with signs -0.5497
LLFFLFFF: |a| = 0.0319, |b| = 0.1270, angle 0.4043
   N = 0.19245  size part 1.000  strengths 1 : 0.5000 : 0.5000   sum with signs -0.0000
   N = 0.18610  size part -0.339  strengths 1 : 0.5257 : 0.2435   sum with signs 0.7178
   N = 0.15922  size part -0.364  strengths 1 : 0.6600 : 0.3410   sum with signs 0.6810
   N = 0.15508  size part -0.368  strengths 1 : 0.6853 : 0.6339   sum with signs 0.9486
   N = 0.02614  size part -0.534  strengths 1 : 0.1696 : 0.0378   sum with signs -0.8682
   N = 0.02305  size part -0.539  strengths 1 : 0.2213 : 0.1482   sum with signs -0.6305
   N = 0.00418  size part -0.570  strengths 1 : 0.2659 : 0.0254   sum with signs -0.7087
LLFLFFFF: |a| = 0.1008, |b| = 0.0322, angle 0.2062
   N = 0.19245  size part 1.000  strengths 1 : 0.5000 : 0.5000   sum with signs -0.0000
   N = 0.18748  size part -0.338  strengths 1 : 0.5199 : 0.2830   sum with signs 0.1970
   N = 0.16140  size part -0.362  strengths 1 : 0.6473 : 0.3666   sum with signs -0.0139
   N = 0.14242  size part -0.381  strengths 1 : 0.7726 : 0.4515   sum with signs -0.2241
   N = 0.03591  size part -0.518  strengths 1 : 0.9573 : 0.2399   sum with signs 0.1973
   N = 0.02145  size part -0.541  strengths 1 : 0.8758 : 0.1372   sum with signs 0.0130
   N = 0.00326  size part -0.572  strengths 1 : 0.7852 : 0.0197   sum with signs -0.1951
LLFLFLF: |a| = 0.1081, |b| = 0.0260, angle 0.0001
   N = 0.19245  size part 1.000  strengths 1 : 0.5000 : 0.5000   sum with signs -0.0000
   N = 0.19074  size part -0.335  strengths 1 : 0.5067 : 0.3221   sum with signs 0.1711
   N = 0.15891  size part -0.364  strengths 1 : 0.6619 : 0.4354   sum with signs -0.0973
   N = 0.15890  size part -0.364  strengths 1 : 0.6620 : 0.4354   sum with signs -0.0974
   N = 0.02329  size part -0.538  strengths 1 : 0.9403 : 0.1498   sum with signs 0.0901
   N = 0.02328  size part -0.538  strengths 1 : 0.9402 : 0.1498   sum with signs 0.0900
   N = 0.00111  size part -0.575  strengths 1 : 0.8227 : 0.0067   sum with signs -0.1706
LLFLLFLF: |a| = 0.0929, |b| = 0.0601, angle 0.5000
   N = 0.19245  size part 1.000  strengths 1 : 0.5000 : 0.5000   sum with signs 0.0000
   N = 0.18276  size part -0.342  strengths 1 : 0.5400 : 0.2330   sum with signs 0.2270
   N = 0.18276  size part -0.342  strengths 1 : 0.5400 : 0.2330   sum with signs 0.2270
   N = 0.11012  size part -0.417  strengths 1 : 0.9141 : 0.5183   sum with signs -0.6042
   N = 0.06321  size part -0.478  strengths 1 : 0.9509 : 0.4355   sum with signs 0.4846
   N = 0.00641  size part -0.566  strengths 1 : 0.7382 : 0.0392   sum with signs -0.2226
   N = 0.00641  size part -0.566  strengths 1 : 0.7382 : 0.0392   sum with signs -0.2226
LLLFLFFFF: |a| = 0.1029, |b| = 0.0379, angle 0.0973
   N = 0.19578  size part -0.330  strengths 1 : 0.4873 : 0.2736   sum with signs 0.2391
   N = 0.19245  size part 1.000  strengths 1 : 0.5000 : 0.5000   sum with signs 0.0000
   N = 0.15594  size part -0.367  strengths 1 : 0.6800 : 0.4035   sum with signs -0.0835
   N = 0.14510  size part -0.378  strengths 1 : 0.7527 : 0.4541   sum with signs -0.2068
   N = 0.03379  size part -0.522  strengths 1 : 0.9593 : 0.2244   sum with signs 0.1836
   N = 0.02550  size part -0.535  strengths 1 : 0.9115 : 0.1651   sum with signs 0.0766
   N = 0.00215  size part 0.581  strengths 1 : 0.7721 : 0.0128   sum with signs 0.2407
LLLLFLFLF: |a| = 0.0907, |b| = 0.0553, angle 0.0001
   N = 0.20082  size part -0.326  strengths 1 : 0.4689 : 0.1841   sum with signs 0.3470
   N = 0.19245  size part 1.000  strengths 1 : 0.5000 : 0.5000   sum with signs -0.0000
   N = 0.13446  size part -0.390  strengths 1 : 0.8366 : 0.3887   sum with signs -0.2252
   N = 0.13444  size part -0.390  strengths 1 : 0.8367 : 0.3888   sum with signs -0.2255
   N = 0.04232  size part -0.509  strengths 1 : 0.9048 : 0.2882   sum with signs 0.1930
   N = 0.04231  size part -0.509  strengths 1 : 0.9047 : 0.2881   sum with signs 0.1928
   N = 0.00535  size part 0.587  strengths 1 : 0.6791 : 0.0316   sum with signs 0.3524
```
