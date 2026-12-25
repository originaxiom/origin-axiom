# K1, first computation: a second program (GAP). Nothing here is read by decisive.py; it repeats numbers of it by
# other code and is where the three certificates of decisive.py were found.
# Run in this folder:   gap -q explore_gap.g > explore_gap_out.txt
F := FreeGroup("A", "B", "T");;
Tick := function(k)
  local A, B, T;
  A := F.1; B := F.2; T := F.3;
  return F / [T*A*T^-1*(B*A)^-1, T*B*T^-1*A^-1, T^k];
end;;
Fib := function(k)
  local f, x, rels, i;
  f := FreeGroup(k);
  x := GeneratorsOfGroup(f);
  rels := [];
  for i in [1 .. k] do
    Add(rels, x[i] * x[(i mod k) + 1] * x[((i + 1) mod k) + 1]^-1);
  od;
  return f / rels;
end;;
Finite := function()
  local k, G, t, H;
  Print("1. The finite ones\n");
  for k in [1, 2, 3, 4, 5, 7] do
    G := Tick(k);
    t := G.3;
    H := Fib(k);
    Print("   k = ", k, ": order ", Size(G), ", ", StructureDescription(G), "; cosets of < T >: ",
          Index(G, Subgroup(G, [t])), "; conjugates of T: ", Size(ConjugacyClass(G, t)),
          "; F(2, k) by its own presentation: order ", Size(H), ", ", StructureDescription(H), "\n");
  od;
end;;
Low := function(bound)
  local k, G, L, H, ai, n, hom, d, b, t;
  Print("2. k = 6 .. 12: classes of subgroups of index at most ", bound, "; those with infinite abelianisation,\n");
  Print("   with the action of B and T on the cosets (points 0 .. N-1, images listed)\n");
  for k in [6 .. 12] do
    G := Tick(k);
    L := LowIndexSubgroupsFpGroup(G, bound);
    Print("   k = ", k, ": ", Length(L), " classes, of index ", Set(List(L, H -> Index(G, H))), "\n");
    n := 0;
    for H in L do
      ai := AbelianInvariants(H);
      if 0 in ai then
        n := n + 1;
        hom := FactorCosetAction(G, H);
        d := Index(G, H);
        b := Image(hom, G.2);
        t := Image(hom, G.3);
        Print("      index ", d, ", abelian invariants ", ai, "\n");
        Print("         B: ", List([1 .. d], i -> i^b - 1), "\n");
        Print("         T: ", List([1 .. d], i -> i^t - 1), "\n");
      fi;
    od;
    if n = 0 then
      Print("      none with infinite abelianisation\n");
    fi;
  od;
end;;
Homs := function()
  local pair, j, k, G, Q, b, t, n, sizes, same, tq, iso, S, both, G3, G4, i3, i4, g;
  Print("3. Homomorphisms: pairs (B, T) in the target that obey the relators of the source (A = T B T^-1)\n");
  for pair in [[3, 4], [4, 3], [6, 3], [6, 4]] do
    j := pair[1]; k := pair[2];
    G := Tick(k);
    iso := IsomorphismPermGroup(G);
    Q := Image(iso);
    tq := Image(iso, G.3);
    n := 0; sizes := []; same := 0;
    for b in Q do
      for t in Q do
        if t^j = One(Q) and t^2*b*t^-2 = b*t*b*t^-1 then
          n := n + 1;
          AddSet(sizes, Size(Group(b, t)));
          if t = tq then same := same + 1; fi;
        fi;
      od;
    od;
    Print("   G_", j, " -> G_", k, ": ", n, " homomorphisms; images of order ", sizes, "; ", same, " send T to T\n");
  od;
  S := SymmetricGroup(5);
  n := 0; same := 0;
  for b in S do
    for t in S do
      if t^6 = One(S) and t^2*b*t^-2 = b*t*b*t^-1 then
        n := n + 1;
        if IsTransitive(Group(b, t), [1 .. 5]) then same := same + 1; fi;
      fi;
    od;
  od;
  Print("   G_6 -> the symmetric group on five things: ", n, " homomorphisms, ", same, " with one orbit\n");
  G3 := Tick(3); G4 := Tick(4);
  i3 := IsomorphismPermGroup(G3); i4 := IsomorphismPermGroup(G4);
  both := DirectProduct(Image(i3), Image(i4));
  g := List([1 .. 3], i -> Image(Embedding(both, 1), Image(i3, GeneratorsOfGroup(G3)[i]))
                          * Image(Embedding(both, 2), Image(i4, GeneratorsOfGroup(G4)[i])));
  Print("   the image of G in G_3 x G_4: ", Size(Group(g)), " elements of ", Size(both), "; T has order ", Order(g[3]), "\n");
end;;
SizeScreen([4096, 24]);;
Finite();
Low(14);
Homs();
QUIT;
