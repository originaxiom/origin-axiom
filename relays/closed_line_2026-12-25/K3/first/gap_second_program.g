# K3, first computation: a second program, in GAP.  Exploration; the decisive script is decisive.py.
# Run as:  gap -q --quitonbreak gap_second_program.g > gap_second_program_out.txt
#
# Nothing here is taken from the python scripts: the runs, psi, the lift U, the turn C, the axis n and the groups are built again.
# No Fox calculus is used.  Each bundle W here is a representation by signed permutation matrices, so W is a sum, over the
# orbits of its coordinate lines, of the representation induced from the sign with which the line's stabiliser acts on the line.
# By the lemma on induced modules (from memory, not read here), with b1 the rank of the first homology:
#     h1(Gamma; W) = sum over the orbits of lines of   b1(stabiliser of e) - b1(stabiliser of the line)   if something sends e to -e,
#                                                      b1(stabiliser of e)                                 if nothing does;
#     h0(Gamma; W) = the number of orbits of lines in which nothing sends e to -e.
# The subgroups are found by GAP (coset tables) and made abelian by GAP.

SizeScreen([4000, 24]);;
F2 := FreeGroup("a", "b");; a := F2.1;; b := F2.2;;
subL := GroupHomomorphismByImages(F2, F2, [a, b], [a, b * a]);;
subP := GroupHomomorphismByImages(F2, F2, [a, b], [b, a]);;
qi := [[E(4), 0], [0, -E(4)]];; qj := [[0, 1], [-1, 0]];; qk := qi * qj;; one := IdentityMat(2);;
uL := one - qi;; uP := qi + qj;;
basis := [qi, qj, qk];;

Letters := function(run)      # run: a list of 0 (L) and 1 (F); the result: a list of "L" and "P"
  local out, c;
  out := [];
  for c in run do Add(out, "L"); if c = 1 then Add(out, "P"); fi; od;
  return out;
end;;

Psi := function(run)
  local x, y, c, s;
  x := a; y := b;
  for c in Letters(run) do
    if c = "L" then s := subL; else s := subP; fi;
    x := Image(s, x); y := Image(s, y);
  od;
  return [x, y];
end;;

Lift := function(run)         # the last letter on the left
  local u, c;
  u := one;
  for c in Letters(run) do
    if c = "L" then u := uL * u; else u := uP * u; fi;
  od;
  return u;
end;;

Turn := function(u)
  return List([1 .. 3], r -> List([1 .. 3], s -> -Trace(basis[r] * u * basis[s] * u^-1) / 2));
end;;

IsLeastRotation := function(w)
  local n, i;
  n := Length(w);
  for i in [1 .. n - 1] do
    if Concatenation(w{[i + 1 .. n]}, w{[1 .. i]}) < w then return false; fi;
  od;
  return true;
end;;

Runs := function(maxadds)
  local out, n, w;
  out := [];
  for n in [1 .. maxadds] do
    for w in Tuples([0, 1], n) do
      if Sum(w) mod 2 = 1 and IsLeastRotation(w) then Add(out, w); fi;
    od;
  od;
  return out;
end;;

RunName := function(w) return List(w, function(c) if c = 0 then return 'L'; else return 'F'; fi; end); end;;

B1 := function(H) return Number(AbelianInvariants(H), x -> x = 0); end;;

SignedPerm := function(m)     # the points 1 .. d are e_1 .. e_d, the points d+1 .. 2d are -e_1 .. -e_d
  # GAP multiplies permutations from left to right and matrices act on columns from right to left, so the inverse is returned:
  # then m -> SignedPerm(m) is a homomorphism, and the stabilisers of points are the same subgroups.
  local d, img, s, r;
  d := Length(m);
  img := [];
  for s in [1 .. d] do
    r := First([1 .. d], t -> m[t][s] <> 0);
    if m[r][s] = 1 then img[s] := r; img[d + s] := d + r; else img[s] := d + r; img[d + s] := r; fi;
  od;
  return PermList(img)^-1;
end;;

H01 := function(G, mats)      # [h0, h1] of the bundle, or fail if it is not a representation of G
  local d, perms, P, hom, seen, s, orb, t, flips, hv, hl, h0, h1;
  d := Length(mats[1]);
  perms := List(mats, SignedPerm);
  P := Group(perms, ());
  hom := GroupHomomorphismByImages(G, P, GeneratorsOfGroup(G), perms);
  if hom = fail then return fail; fi;
  seen := []; h0 := 0; h1 := 0;
  for s in [1 .. d] do
    if not s in seen then
      orb := Orbit(P, s);
      for t in orb do AddSet(seen, ((t - 1) mod d) + 1); od;
      flips := (d + s) in orb;
      hv := PreImage(hom, Stabilizer(P, s));
      if flips then
        hl := PreImage(hom, Stabilizer(P, Set([s, d + s]), OnSets));
        h1 := h1 + B1(hv) - B1(hl);
      else
        h1 := h1 + B1(hv); h0 := h0 + 1;
      fi;
    fi;
  od;
  return [h0, h1];
end;;

Study := function(run, closed)
  local ps, u, c, t, n, F3, A, Bg, T, rels, G, da, db, kept, pq, val, bund, nm, res, str, x, ev;
  ps := Psi(run); u := Lift(run);
  if not (u * qi = MappedWord(ps[1], [a, b], [qi, qj]) * u and u * qj = MappedWord(ps[2], [a, b], [qi, qj]) * u) then
    Print("FAULT: the lift does not carry the common point along psi on ", RunName(run), "\n");
  fi;
  c := Turn(u); t := Trace(c);
  if t = -1 then return; fi;
  if t = 3 then n := 1; elif t = 1 then n := 2; else n := 3; fi;
  F3 := FreeGroup("a", "b", "T"); A := F3.1; Bg := F3.2; T := F3.3;
  rels := [T * A * T^-1 * MappedWord(ps[1], [a, b], [A, Bg])^-1, T * Bg * T^-1 * MappedWord(ps[2], [a, b], [A, Bg])^-1];
  if closed then Add(rels, T^(2 * n)); fi;
  G := F3 / rels;
  da := DiagonalMat([1, -1, -1]); db := DiagonalMat([-1, 1, -1]);
  kept := [];
  for pq in [[0, 1], [1, 0], [1, 1]] do
    val := function(w) return (-1)^(pq[1] * ExponentSumWord(w, a) + pq[2] * ExponentSumWord(w, b)); end;
    if val(ps[1]) = (-1)^pq[1] and val(ps[2]) = (-1)^pq[2] then Add(kept, pq); fi;
  od;
  bund := [["W0", [[[1]], [[1]], [[1]]]], ["We", [[[1]], [[1]], [[-1]]]]];
  for pq in kept do
    nm := Concatenation("chi", String(pq[1]), String(pq[2]));
    Add(bund, [Concatenation(nm, "+"), [[[(-1)^pq[1]]], [[(-1)^pq[2]]], [[1]]]]);
    Add(bund, [Concatenation(nm, "-"), [[[(-1)^pq[1]]], [[(-1)^pq[2]]], [[-1]]]]);
  od;
  Add(bund, ["V", [da, db, -c]]); Add(bund, ["S", [da, db, c]]);
  for pq in kept do
    Add(bund, [Concatenation("V*chi", String(pq[1]), String(pq[2])), [(-1)^pq[1] * da, (-1)^pq[2] * db, -c]]);
  od;
  for pq in kept do
    Add(bund, [Concatenation("S*chi", String(pq[1]), String(pq[2])), [(-1)^pq[1] * da, (-1)^pq[2] * db, c]]);
  od;
  if closed then str := "closed"; else str := "open  "; fi;
  Print(str, " run ", RunName(run), "  n = ", n, "  ab = ", AbelianInvariants(G), "  h0/h1:");
  for x in bund do
    res := H01(G, x[2]);
    if res = fail then Print("  ", x[1], " = not a representation");
    else Print("  ", x[1], " = ", res[1], "/", res[2]); fi;
  od;
  Print("\n");
  # the two-sided cover: the kernel of We
  if closed then
    ev := GroupHomomorphismByImages(G, Group((1, 2)), GeneratorsOfGroup(G), [(), (), (1, 2)]);
    Print("       run ", RunName(run), "  the two-sided cover made abelian: ", AbelianInvariants(Kernel(ev)), "\n");
  fi;
end;;

for run in Runs(6) do Study(run, true); od;
for run in [[1], [0, 0, 1], [1, 1, 1]] do Study(run, false); od;
# one run of seven adds, for the record's number (B2064, larger_runs_out.txt: the closing of L L L L F F F has homology Z/12 + Z/12)
Study([0, 0, 0, 0, 1, 1, 1], true);
QUIT;
