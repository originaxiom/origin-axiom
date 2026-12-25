# K1, second computation. GAP is the engine here (a second program beside decisive.py, which needs no GAP).
# Run from this folder:   gap -q find_tables.g > gap_tables_out.txt
# G = < A, B, T | T A T^-1 = B A, T B T^-1 = A >,  G_k = G / << T^k >>,  k = 1 .. 12.
# For each k it prints either the order with coset tables (over the group T generates, and over the trivial group),
# or a subgroup of least index whose abelian invariants contain a 0, by its coset table.
# Every table is three lines "A ...", "B ...", "T ...": entry c is the coset that coset c goes to under the generator.
SizeScreen([4096, 24]);;
F := FreeGroup("A", "B", "T");; A := F.1;; B := F.2;; T := F.3;;
rels := [T*A*T^-1*(B*A)^-1, T*B*T^-1*A^-1];;
PrintRow := function(name, row)
  local x;
  Print(name);
  for x in row do Print(" ", x); od;
  Print("\n");
end;;
PrintTable := function(k, over, G, H)
  local tab;
  tab := CosetTableInWholeGroup(H);
  Print("TABLE k=", k, " over=", over, " index=", Length(tab[1]), "\n");
  PrintRow("A", tab[1]); PrintRow("B", tab[3]); PrintRow("T", tab[5]);
end;;
NoSpace := function(l) return ReplacedString(String(l), " ", ""); end;;
bound := 14;;
G := 0;; H := 0;; L := 0;; inf := 0;; m := 0;; hom := 0;; Fib := 0;;
for k in [1 .. 12] do
  G := F / Concatenation(rels, [T^k]);
  hom := GroupHomomorphismByImages(G, CyclicGroup(IsPermGroup, k), GeneratorsOfGroup(G), [(), (), PermList(Concatenation([2 .. k], [1]))]);
  Fib := Kernel(hom);
  Print("K ", k, " abelian invariants of G_k ", NoSpace(AbelianInvariants(G)), " ; of the kernel of G_k -> Z/k (the Fibonacci group) ", NoSpace(AbelianInvariants(Fib)), "\n");
  if k in [1, 2, 3, 4, 5, 7] then
    H := Subgroup(G, [G.3]);
    Print("K ", k, " FINITE order ", Size(G), " structure ", StructureDescription(G), " small group id ", NoSpace(IdGroup(G)),
          " cosets of <T> ", Index(G, H), " conjugates of T ", Size(ConjugacyClass(G, G.3)), " centre ", Size(Centre(G)), "\n");
    PrintTable(k, "T", G, H);
    PrintTable(k, "1", G, TrivialSubgroup(G));
  else
    L := LowIndexSubgroupsFpGroup(G, bound);
    inf := Filtered(L, h -> 0 in AbelianInvariants(h));
    Print("K ", k, " classes of subgroups of index at most ", bound, ": ", Length(L), " ; with a 0 among the abelian invariants: ", Length(inf), "\n");
    Print("K ", k, " [index, abelian invariants] of every class: ", NoSpace(List(L, h -> [Index(G, h), AbelianInvariants(h)])), "\n");
    if Length(inf) > 0 then
      m := Minimum(List(inf, h -> Index(G, h)));
      H := First(inf, h -> Index(G, h) = m);
      Print("K ", k, " WITNESS index ", m, " abelian invariants ", NoSpace(AbelianInvariants(H)), "\n");
      PrintTable(k, "H", G, H);
    else
      Print("K ", k, " NO WITNESS of index at most ", bound, "\n");
    fi;
  fi;
od;
# the crystal at k = 6: the kernel of the map to the 24 linear parts
G := F / Concatenation(rels, [T^6]);;
mats := [DiagonalMat([-1, 1, -1]), DiagonalMat([1, -1, -1]), -[[0, 0, 1], [1, 0, 0], [0, 1, 0]]];;
P := Group(mats);;
hom := GroupHomomorphismByImages(G, P, GeneratorsOfGroup(G), mats);;
Print("K 6 linear parts: a homomorphism: ", hom <> fail, " ; order of the image ", Size(P), " ; abelian invariants of the kernel ", NoSpace(AbelianInvariants(Kernel(hom))), "\n");
QUIT;
