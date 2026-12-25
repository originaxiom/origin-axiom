# K1, first computation: the search for a certificate of infinity at k = 9 and k = 11 (GAP; exploration).
# A certificate would be a subgroup of finite index whose abelianisation is infinite. None is found here.
# What is searched, and no more:
#   1. every subgroup of index at most 22, up to conjugacy;
#   2. the derived series of F(2, k), the normal subgroup A and B generate, as far as the index stays small;
#   3. homomorphisms onto groups that are not solvable inside the projective semilinear groups of the line over a
#      small field (for k = 8 and 10 the certificates of decisive.py come from solvable quotients; here those give none).
# Run in this folder:   gap -q search_odd.g > search_odd_out.txt      (about four minutes)
F := FreeGroup("B", "T");;
Tick := function(k)
  return F / [F.2^k, F.2^2*F.1*F.2^-2*(F.1*F.2*F.1*F.2^-1)^-1];
end;;
Low := function(k, bound)
  local G, L, H, ai, n;
  G := Tick(k);
  L := LowIndexSubgroupsFpGroup(G, bound);
  n := 0;
  Print("1. k = ", k, ": ", Length(L), " classes of subgroups of index at most ", bound, "\n");
  for H in L do
    ai := AbelianInvariants(H);
    if 0 in ai then n := n + 1; fi;
    Print("      index ", Index(G, H), ", abelian invariants ", ai, "\n");
  od;
  Print("      with infinite abelianisation: ", n, "\n");
end;;
Derived := function(k, depth)
  local G, N, i;
  G := Tick(k);
  N := Subgroup(G, List([0 .. k - 1], i -> G.2^i*G.1*G.2^-i));
  Print("2. k = ", k, ": F(2, k) has index ", Index(G, N), " and abelian invariants ", Collected(AbelianInvariants(N)), "\n");
  for i in [1 .. depth] do
    N := DerivedSubgroup(N);
    Print("      derived subgroup number ", i, ": index ", Index(G, N), " in G_k, abelian invariants ",
          Collected(AbelianInvariants(N)), "\n");
  od;
end;;
Semilinear := function(k, q)
  local G, P, c, t, b, img, n, m;
  G := Tick(k);
  P := PGammaL(2, q);
  n := 0; m := 0;
  for c in ConjugacyClasses(P) do
    t := Representative(c);
    if Order(t) = 1 or k mod Order(t) <> 0 then continue; fi;
    for b in P do
      if t^2*b*t^-2 = b*t*b*t^-1 then
        n := n + 1;
        img := Group(b, t);
        if not IsSolvableGroup(img) then m := m + 1; fi;
      fi;
    od;
  od;
  Print("3. k = ", k, ", the semilinear group of the line over the field of ", q, " elements (order ", Size(P),
        "): ", n, " pairs (B, T) up to conjugacy of T, T not 1; images that are not solvable: ", m, "\n");
end;;
SizeScreen([4096, 24]);;
Low(9, 22);
Low(11, 22);
Derived(9, 2);
Derived(11, 1);
Semilinear(9, 8);
Semilinear(9, 27);
Semilinear(9, 64);
Semilinear(11, 11);
Semilinear(11, 23);
Semilinear(11, 32);
QUIT;
