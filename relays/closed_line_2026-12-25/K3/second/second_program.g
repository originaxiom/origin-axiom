# K3, the second computation, a SECOND PROGRAM (GAP; exploration and cross-check, not the decisive script).
# It builds everything by itself: the runs, psi, the lift at the common point, the closed group, its finite image,
# the preimage of every subgroup class with its abelian invariants (GAP's own Reidemeister-Schreier), and from the
# cyclic ones the dimension of H^1 with each bundle as coefficients, by Artin induction. No Fox calculus.
# It reads nothing and is run by second_program.py, which compares its lines with the python numbers:   gap -q second_program.g

SizeScreen([8000, 24]);;
F2 := FreeGroup("a", "b");; a := F2.1;; b := F2.2;;
substitute := function(c, w)
  if c = 'L' then return MappedWord(w, [a, b], [a, b * a]); fi;
  return MappedWord(w, [a, b], [b, a]);
end;;
letters := function(run)
  local out, c;
  out := "";
  for c in run do
    if c = 'F' then Append(out, "LP"); else Add(out, c); fi;
  od;
  return out;
end;;
psi := function(run)
  local x, y, c;
  x := a; y := b;
  for c in letters(run) do x := substitute(c, x); y := substitute(c, y); od;
  return [x, y];
end;;

# the common point, as 2 x 2 matrices over the cyclotomic numbers
qi := [[E(4), 0], [0, -E(4)]];; qj := [[0, 1], [-1, 0]];; qk := qi * qj;; one2 := IdentityMat(2);;
root2 := E(8) + E(8)^7;;
uL := (one2 - qi) / root2;; uP := (qi + qj) / root2;;
if not (uL * qi * uL^-1 = qi and uL * qj * uL^-1 = qj * qi and uP * qi * uP^-1 = qj and uP * qj * uP^-1 = qi) then
  Print("ERROR the lifts of the moves\n");
fi;
lift := function(run)
  local U, c, p;
  U := one2;
  for c in letters(run) do
    if c = 'L' then U := uL * U; else U := uP * U; fi;
  od;
  p := psi(run);
  if not (U * qi * U^-1 = MappedWord(p[1], [a, b], [qi, qj]) and U * qj * U^-1 = MappedWord(p[2], [a, b], [qi, qj])) then
    return fail;
  fi;
  return U;
end;;
coords := function(M)
  return [M[1][1] / E(4), (M[1][2] - M[2][1]) / 2, (M[1][2] + M[2][1]) / (2 * E(4))];
end;;
cube := function(U)
  return TransposedMat(List([qi, qj, qk], e -> coords(U * e * U^-1)));
end;;

rotations := function(w)
  local n;
  n := Length(w);
  return List([0 .. n - 1], i -> Concatenation(w{[i + 1 .. n]}, w{[1 .. i]}));
end;;
allruns := function(maxadds)
  local out, size, t, w, c;
  out := [];
  for size in [1 .. maxadds] do
    for t in Tuples("LF", size) do
      w := t;
      if Number(w, x -> x = 'F') mod 2 = 1 then
        # the first rotation in the order L < F (GAP's order on characters has F < L, so the letters are renamed)
        c := Minimum(List(rotations(w), r -> List(r, function(x) if x = 'L' then return 'A'; fi; return 'B'; end)));
        c := List(c, function(x) if x = 'A' then return 'L'; fi; return 'F'; end);
        if not c in out then Add(out, c); fi;
      fi;
    od;
  od;
  return out;
end;;

F3 := FreeGroup("a", "b", "T");; A := F3.1;; B := F3.2;; T := F3.3;;
Da := DiagonalMat([1, -1, -1]);; Db := DiagonalMat([-1, 1, -1]);;
block := function(M, e)
  local R;
  R := NullMat(4, 4);
  R{[1 .. 3]}{[1 .. 3]} := M;
  R[4][4] := e;
  return R;
end;;

study := function(run)
  local U, t2, n, C, p, rels, G, gens, mats, Gm, iso, P, hom, imgs, classes, reps, pre, ai, b1, perm, cyc, kept, pq,
        val, bundles, name, W, wh, chi, sol, h1, k, line, ccl, cosets, H, x, y, parts, ok, g, e;
  U := lift(run);
  if U = fail then Print("GAP ", run, " ERROR the lift\n"); return; fi;
  t2 := Trace(U) * ComplexConjugate(Trace(U));
  if t2 = 0 then Print("GAP ", run, " half\n"); return; fi;
  if t2 = 4 then n := 1; elif t2 = 2 then n := 2; else n := 3; fi;
  C := cube(U);
  p := psi(run);
  rels := [T * A * T^-1 * MappedWord(p[1], [a, b], [A, B])^-1, T * B * T^-1 * MappedWord(p[2], [a, b], [A, B])^-1, T^(2 * n)];
  G := F3 / rels;
  gens := GeneratorsOfGroup(G);
  mats := [block(Da, 1), block(Db, 1), block(C, -1)];
  Gm := Group(mats);
  iso := IsomorphismPermGroup(Gm);
  P := Image(iso);
  imgs := List(mats, m -> Image(iso, m));
  hom := GroupHomomorphismByImages(G, P, gens, imgs);
  if hom = fail then Print("GAP ", run, " ERROR the image is not a quotient\n"); return; fi;
  ccl := ConjugacyClasses(P);
  classes := ConjugacyClassesSubgroups(P);
  reps := List(classes, Representative);
  b1 := [];
  perm := [];
  parts := [];
  for k in [1 .. Length(reps)] do
    H := reps[k];
    pre := PreImage(hom, H);
    ai := ShallowCopy(AbelianInvariants(pre));
    Sort(ai);
    Add(b1, Number(ai, x -> x = 0));
    cosets := RightCosets(P, H);
    Add(perm, List(ccl, c -> Number(cosets, y -> y * Representative(c) = y)));
    Add(parts, Concatenation(String(Size(H)), ":", String(Size(classes[k])), ":",
        JoinStringsWithSeparator(List(ai, String), ",")));
  od;
  Print("GAP ", run, " n ", n, " order ", String(Size(P)), " ab ", JoinStringsWithSeparator(List(AbelianInvariants(G), String), ","),
        " subgroups ", JoinStringsWithSeparator(parts, " "), "\n");
  cyc := Filtered([1 .. Length(reps)], k -> IsCyclic(reps[k]));
  # the bundles: matrices of a, b, T
  kept := [];
  for pq in [[0, 1], [1, 0], [1, 1]] do
    val := [(-1)^pq[1], (-1)^pq[2]];
    if MappedWord(p[1], [a, b], val) = val[1] and MappedWord(p[2], [a, b], val) = val[2] then Add(kept, pq); fi;
  od;
  bundles := [["W0", [[[1]], [[1]], [[1]]]], ["We", [[[1]], [[1]], [[-1]]]]];
  for pq in kept do
    name := Concatenation("chi(", String(pq[1]), ",", String(pq[2]), ")");
    Add(bundles, [Concatenation(name, "+"), [[[(-1)^pq[1]]], [[(-1)^pq[2]]], [[1]]]]);
    Add(bundles, [Concatenation(name, "-"), [[[(-1)^pq[1]]], [[(-1)^pq[2]]], [[-1]]]]);
  od;
  Add(bundles, ["V", [Da, Db, -C]]);
  Add(bundles, ["S", [Da, Db, C]]);
  for pq in kept do
    name := Concatenation("chi(", String(pq[1]), ",", String(pq[2]), ")");
    Add(bundles, [Concatenation("Vx", name), [(-1)^pq[1] * Da, (-1)^pq[2] * Db, -C]]);
    Add(bundles, [Concatenation("Sx", name), [(-1)^pq[1] * Da, (-1)^pq[2] * Db, C]]);
  od;
  line := "";
  for W in bundles do
    ok := ForAll(rels, r -> MappedWord(r, [A, B, T], W[2]) = W[2][1]^0);
    if not ok then
      Append(line, Concatenation(" ", W[1], "=notarep"));
    else
      wh := GroupHomomorphismByImages(P, Group(W[2]), imgs, W[2]);
      if wh = fail then
        Append(line, Concatenation(" ", W[1], "=notthroughG"));
      else
        chi := List(ccl, c -> Trace(Image(wh, Representative(c))));
        sol := SolutionMat(perm{cyc}, chi);
        h1 := sol * b1{cyc};
        Append(line, Concatenation(" ", W[1], "=", String(h1)));
      fi;
    fi;
  od;
  Print("GAP ", run, " h1", line, "\n");
end;;

for run in allruns(6) do study(run); od;
QUIT;
