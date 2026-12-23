default(parisize, 4*10^8);
default(nbthreads, 1);
default(realprecision, 20);
K = nfinit(y^2+y+1); tw(b) = ellinit([0, -b, 0, -4*b^2, 4*b^3], K);
\\ for each p = 1 mod 3, a prime pi above p in Z[sqrt-3] (b even), and both signs: sqrt(p) L(E_K twisted by +-pi, 1)
P = [7, 19, 31, 43, 127, 13, 37];
for(i = 1, #P, p = P[i]; f = 0; \
  for(a = -40, 40, if(f, break); forstep(b = -40, 40, 2, if(a^2 - a*b + b^2 == p, f = 1; \
     v1 = sqrt(p)*lfun(tw(a + b*y), 1); v2 = sqrt(p)*lfun(tw(-a - b*y), 1); \
     printf("p = %3d  pi = %d + %d w :  sqrt(p) L(E_K x pi, 1) = %.10f   sqrt(p) L(E_K x -pi, 1) = %.10f\n", p, a, b, v1, v2); break))));
quit;
