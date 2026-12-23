default(parisize, 64000000);
E1 = ellinit([0,-1,0,-4,4]); E4 = ellinit([0,-1,0,1,0]);
print("[0,-1,0,-4,4]: N = ", ellglobalred(E1)[1], "  j = ", E1.j);
print("[0,-1,0,1,0]:  N = ", ellglobalred(E4)[1], "  j = ", E4.j);
print("same a_p up to 100: ", vector(25, k, ellap(E1, prime(k))) == vector(25, k, ellap(E4, prime(k))));
print("L(E,1): ", lfun(E1, 1), "   L(E x chi_-3, 1): ", lfun(ellinit(elltwist(E1, -3)), 1));
print("L(E/K, 1) = L(E,1) L(E x chi_-3,1) = ", lfun(E1, 1) * lfun(ellinit(elltwist(E1, -3)), 1));
quit;
