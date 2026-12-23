default(parisize, 4*10^8);
default(nbthreads, 2);
\\ weight-2 newforms with rational coefficients at levels 2^a 3^b; compare |a_p| at p = 7, 13, 19, 31 and a_5^2 - 10
L = [];
for(a = 0, 8, for(b = 0, 5, N = 2^a*3^b; if(N >= 11 && N <= 2000, L = concat(L, N))));
L = vecsort(L);
for(i = 1, #L, N = L[i]; mf = mfinit([N, 2], 0); if(mfdim(mf) == 0, next); B = mfeigenbasis(mf); \
  for(j = 1, #B, f = B[j]; P = mfparams(f)[4]; if(poldegree(P) != 1, next); c = mfcoefs(f, 31); \
    a5 = c[6]; a7 = c[8]; a13 = c[14]; a19 = c[20]; a31 = c[32]; \
    ok = (a7 == 0) && (abs(a13) == 2) && (abs(a19) == 4) && (abs(a31) == 6 || abs(a31) == 8) && (abs(a5^2 - 10) == 6); \
    if(ok, print("MATCH  N=", N, " j=", j, "  a2..a31: ", vector(11, k, c[prime(k)+1])))));
print("done, levels scanned: ", #L);
quit;
