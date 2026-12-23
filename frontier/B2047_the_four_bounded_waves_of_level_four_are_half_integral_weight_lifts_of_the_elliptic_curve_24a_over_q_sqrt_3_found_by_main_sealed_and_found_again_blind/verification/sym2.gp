default(parisize, 2*10^8);
default(realprecision, 25);
E = ellinit([0,-1,0,-4,4]); K = nfinit(y^2+y+1); EK = ellinit([0,-1,0,-4,4], K);
L2 = lfunsympow(E, 2);
print("L(Sym2 24a, s) at s = 1, 2, 3: ", lfun(L2, 1), "  ", lfun(L2, 2), "  ", lfun(L2, 3));
print("L(24a, 1) = ", lfun(E, 1), "   L(24a x chi_-3, 1) = ", lfun(ellinit(elltwist(E, -3)), 1), "   L(E over K, 1) = ", lfun(EK, 1));
print("periods of 24a: ", E.omega, "   area ", ellperiods(E)[1]*0 + abs(imag(conj(E.omega[1])*E.omega[2])));
print("Petersson-type: L(Sym2,2)/(pi * area) = ", lfun(L2, 2)/(Pi*abs(imag(conj(E.omega[1])*E.omega[2]))));
quit;
