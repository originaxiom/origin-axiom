default(parisize, 2*10^8); default(realprecision, 30);
E = ellinit([0,-1,0,-4,4]);
\\ L(E (x) chi_D, 1) for the twist by Q(sqrt D); D = 1 means E itself
Ltw(D) = if(D == 1, lfun(E, 1), lfun(ellinit(elltwist(E, quaddisc(D))), 1));
M = [1,-11,13,-23,-35, 5,-7,17,-19,29, -1,11,-13,23,35, -5,7,-17,19,-29, 2,-2,-10,10,14,-14,22,-22,26,-26];
for(d = 1, 4, dd = [1,-1,2,-2][d]; print("twist class d = ", dd); \
  for(i = 1, #M, m = M[i]; a = Ltw(core(dd*m)); b = Ltw(core(-3*dd*m)); \
    printf("  m=%4d  %.8f  %.8f  |m|LL=%.8f\n", m, a, b, abs(m)*a*b)));
quit;
