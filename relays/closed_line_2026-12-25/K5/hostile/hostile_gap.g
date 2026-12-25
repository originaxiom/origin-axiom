# K5, the hostile reader: a second program (GAP). Exploration, clearly not the decisive script.
# It starts from the three relators of each run ALONE (the first computation's GAP file adds ten relators).
#   1. Reidemeister-Schreier on the kernel of the map to the point group, then Tietze moves: what is left.
#      If three generators and their three commutators are left, the kernel is three commuting shifts, and the
#      group given by the three relators is the group of motions.
#   2. Subgroups up to conjugacy to index 16 (the tick) and 14 (three ticks), GAP's own enumeration, and the special
#      points of each from fixed cosets: for s the generator of the group of a special point of the whole group and
#      t its power that is x -> -x, the special points above it are ( fix(t) + 2 fix(s) ) / 3 when s has order 6
#      and fix(t) when s = t has order 2. The words: T keeps (0,0,0); b b T keeps (-1/2,-1/2,-1/2) for the tick and
#      (0,0,-1/2) for three ticks (b b is the shift by (0,0,-1)).
#      Reversing: the action on the cosets taken twice, T exchanging the two copies, is transitive.
# Run:  gap -q hostile_gap.g < /dev/null > hostile_gap_out.txt      (about half a minute)
SizeScreen([4096, 24]);;
F := FreeGroup("a", "b", "T");; a := F.1;; b := F.2;; T := F.3;;
ma := [[-1,0,0],[0,1,0],[0,0,-1]];; mb := [[-1,0,0],[0,-1,0],[0,0,1]];; mT := [[0,0,1],[1,0,0],[0,-1,0]];;
rel1 := [ T*a*T^-1*b^-1, T*b*T^-1*(a*b)^-1, T^6 ];;
rel3 := [ T*a*T^-1*(b*a*b)^-1, T*b*T^-1*(a*b*b*a*b)^-1, T^2 ];;

Kernel3 := function(name, rels, mats)
  local G, P, hom, K, pres, Kfp, gens, r, comms, i, j, ok;
  G := F / rels;; P := Group(mats);;
  hom := GroupHomomorphismByImages(G, P, GeneratorsOfGroup(G), mats);;
  if hom = fail then Print(name, ": the linear parts do not obey the relators\n"); return; fi;
  K := Kernel(hom);;
  pres := PresentationSubgroup(G, K);; TzOptions(pres).printLevel := 0;; TzGoGo(pres);;
  Kfp := FpGroupPresentation(pres);; gens := GeneratorsOfGroup(FreeGroupOfFpGroup(Kfp));; r := RelatorsOfFpGroup(Kfp);;
  comms := [];;
  for i in [1 .. Length(gens)] do for j in [1 .. i - 1] do Add(comms, Comm(gens[i], gens[j])); od; od;
  # each relator is a commutator of two generators, up to rotation and inverse, and every pair occurs
  ok := Length(gens) = 3 and Length(r) = 3 and
        ForAll(comms, c -> ForAny(r, w -> ForAny([0 .. 3], k -> ForAny([w, w^-1], v ->
               Subword(v * v, k + 1, k + 4) = c or Subword(v * v, k + 1, k + 4) = c^-1))));;
  Print(name, ": point group of order ", Size(P), "; kernel of index ", Index(G, K), "; left after the moves: ", Length(gens),
        " generators, ", Length(r), " relators of lengths ", List(r, Length), "; they are the three commutators: ", ok, "\n");
end;;

Survey := function(name, rels, s1, s2, six, bound)
  local G, gens, L, H, hom, im, n, p1, p2, t1, t2, fix, pts, rev, dbl, rows, row, key, tot, i;
  G := F / rels;; gens := GeneratorsOfGroup(G);;
  L := LowIndexSubgroupsFpGroup(G, bound);;
  rows := List([1 .. bound], i -> [0, 0, 0, 0, 0, 0, 0]);;
  for H in L do
    hom := FactorCosetAction(G, H);; im := List(gens, x -> Image(hom, x));; n := Index(G, H);;
    fix := function(p) return n - NrMovedPoints(p); end;;
    p1 := MappedWord(s1, [a, b, T], im);; p2 := MappedWord(s2, [a, b, T], im);;
    if six then
      t1 := p1^3;; t2 := p2^3;; pts := (fix(t1) + 2 * fix(p1)) / 3 + (fix(t2) + 2 * fix(p2)) / 3;;
    else
      pts := fix(p1) + fix(p2);;
    fi;
    dbl := Group(Concatenation(List([1, 2], k -> PermList(Concatenation(ListPerm(im[k], n), ListPerm(im[k], n) + n))),
                 [ PermList(Concatenation(ListPerm(im[3], n) + n, ListPerm(im[3], n))) ]));;
    rev := IsTransitive(dbl, [1 .. 2 * n]);;
    row := rows[n];; row[1] := row[1] + 1;;
    if rev then
      row[2] := row[2] + 1;; key := Position([0, 2, 4, 8, 6], pts);;
      if key = fail then Print("UNEXPECTED number of special points: ", pts, " at index ", n, "\n");; else row[2 + key] := row[2 + key] + 1;; fi;
    elif pts <> 0 then Print("UNEXPECTED: special points on a cover that does not reverse, index ", n, "\n");;
    fi;
  od;
  Print(name, ": from its three relators alone, subgroups of index at most ", bound, " up to conjugacy: ", Length(L), "\n");
  Print("  index   all  reversing     0     2     4     8   six\n");
  tot := [0, 0, 0, 0, 0, 0, 0];;
  for i in [1 .. bound] do
    if rows[i][1] > 0 then
      Print("  ", String(i, 5), " ", String(rows[i][1], 5), " ", String(rows[i][2], 10), " ", String(rows[i][3], 5), " ",
            String(rows[i][4], 5), " ", String(rows[i][5], 5), " ", String(rows[i][6], 5), " ", String(rows[i][7], 5), "\n");
      tot := tot + rows[i];;
    fi;
  od;
  Print("  total ", String(tot[1], 5), " ", String(tot[2], 10), " ", String(tot[3], 5), " ", String(tot[4], 5), " ",
        String(tot[5], 5), " ", String(tot[6], 5), " ", String(tot[7], 5), "\n");
end;;

Kernel3("the tick", rel1, [ma, mb, mT]);
Kernel3("three ticks", rel3, [ma, mb, -IdentityMat(3)]);
Survey("the tick", rel1, T, b*b*T, true, 16);
Survey("three ticks", rel3, T, b*b*T, false, 14);
QUIT;
