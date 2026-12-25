# K1, second computation: what was searched at k = 9 and k = 11, where no certificate of infinity was found.
# EXPLORATION with GAP (a second program). It takes about ten minutes. Nothing in decisive.py depends on it.
# Run from this folder:   gap -q search_9_11.g > search_9_11_out.txt
# 1. every class of subgroups of G_k of index at most 18, with its abelian invariants;
# 2. the derived series of the Fibonacci group F(2,k) (the kernel of G_k -> Z/k) as far as it can be followed;
# 3. for every nonabelian finite simple group S of order at most 200000: the pairs (x, y) in S x S, x one
#    representative of each class, whose Fibonacci sequence x, y, x y, y x y, ... has a period dividing k (these are
#    the homomorphisms F(2,k) -> S up to conjugation, counted with the centraliser of x), and how many generate S.
SizeScreen([4096, 24]);;
F := FreeGroup("A", "B", "T");; A := F.1;; B := F.2;; T := F.3;;
rels := [T*A*T^-1*(B*A)^-1, T*B*T^-1*A^-1];;
NoSpace := function(l) return ReplacedString(String(l), " ", ""); end;;
G := 0;; L := 0;; hom := 0;; Fib := 0;; D := 0;; D2 := 0;; k := 0;;
bound := 18;;
for k in [9, 11] do
  G := F / Concatenation(rels, [T^k]);
  L := LowIndexSubgroupsFpGroup(G, bound);
  Print("k = ", k, ": classes of subgroups of index at most ", bound, ": ", Length(L), " ; with a 0 among the abelian invariants: ",
        Number(L, h -> 0 in AbelianInvariants(h)), "\n");
  Print("k = ", k, ": [index, abelian invariants]: ", NoSpace(List(L, h -> [Index(G, h), AbelianInvariants(h)])), "\n");
  hom := GroupHomomorphismByImages(G, CyclicGroup(IsPermGroup, k), GeneratorsOfGroup(G), [(), (), PermList(Concatenation([2 .. k], [1]))]);
  Fib := Kernel(hom);
  D := DerivedSubgroup(Fib);
  Print("k = ", k, ": F(2,k) has index ", Index(G, Fib), " in G_k, abelian invariants ", NoSpace(AbelianInvariants(Fib)),
        " ; its derived subgroup has index ", Index(G, D) / k, " in F(2,k), abelian invariants ", NoSpace(AbelianInvariants(D)), "\n");
  if Length(AbelianInvariants(D)) > 0 then
    D2 := DerivedSubgroup(D);
    Print("k = ", k, ": the second derived subgroup has index ", Index(G, D2) / k, " in F(2,k) (", Index(G, D2), " in G_k), abelian invariants ",
          NoSpace(AbelianInvariants(D2)), "\n");
  else
    Print("k = ", k, ": the derived subgroup of F(2,k) is perfect: the series stops there\n");
  fi;
od;
orderbound := 200000;;
S := 0;; P := 0;; el := 0;; reps := 0;; res := 0;; cnt := 0;; gen := 0;; x := 0;; y := 0;; u := 0;; v := 0;; w := 0;; i := 0;; n := 0;;
total := 0;; anygen := 0;;
for S in SimpleGroupsIterator(60, orderbound) do
  n := Size(S);
  P := Image(SmallerDegreePermutationRepresentation(S));
  el := AsSSortedList(P);
  reps := List(ConjugacyClasses(P), Representative);
  res := [];
  for k in [9, 11] do
    cnt := 0; gen := 0;
    for x in reps do
      for y in el do
        u := x; v := y;
        for i in [1 .. k] do w := u*v; u := v; v := w; od;
        if u = x and v = y then
          cnt := cnt + 1;
          if Size(Subgroup(P, [x, y])) = n then gen := gen + 1; fi;
        fi;
      od;
    od;
    Add(res, [k, cnt, gen]);
    anygen := anygen + gen;
  od;
  total := total + 1;
  Print(Name(S), " order ", n, " [k, pairs with period dividing k, of which generating]: ", NoSpace(res), "\n");
od;
Print("nonabelian simple groups of order at most ", orderbound, ": ", total, " ; generating pairs found for k = 9 or 11: ", anygen, "\n");
QUIT;
