# K1, the hostile reading: what was computed with GAP before the folders of the two computations were opened.
# GAP is a second program here; nothing in own_checks.py uses it.  Exact.
# Run in this folder:   gap -q own_gap_blind.g > own_gap_blind_out.txt      (about one minute)
SizeScreen([4096, 24]);;
F := FreeGroup("A", "B", "T");; A := F.1;; B := F.2;; T := F.3;;
NoSpace := function(l) return ReplacedString(String(l), " ", ""); end;;
G := 0;; P := 0;; iso := 0;; t := 0;; o := 0;; L := 0;; H := 0;; ai := 0;; FF := 0;; Fk := 0;; x := 0;; k := 0;;
Print("1. the finite ones\n");
for k in [1, 2, 3, 4, 5, 7] do
  G := F / [T*A*T^-1*(B*A)^-1, T*B*T^-1*A^-1, T^k];
  o := Size(G);
  iso := IsomorphismPermGroup(G);
  P := Image(iso);
  t := Image(iso, G.3);
  Print("   k = ", k, ": order ", o, ", ", StructureDescription(P), "; T of order ", Order(t), "; cosets of <T>: ", o / Order(t),
        "; conjugates of T: ", Size(ConjugacyClass(P, t)), "; conjugates of the group T generates: ",
        Size(ConjugacyClassSubgroups(P, Subgroup(P, [t]))), "\n");
od;
Print("2. abelian invariants of G_k and of the Fibonacci group F(2, k) by its own presentation\n");
for k in [1 .. 12] do
  G := F / [T*A*T^-1*(B*A)^-1, T*B*T^-1*A^-1, T^k];
  FF := FreeGroup(k);
  x := GeneratorsOfGroup(FF);
  Fk := FF / List([1 .. k], i -> x[i] * x[(i mod k) + 1] * x[((i + 1) mod k) + 1]^-1);
  Print("   k = ", k, ": G_k ", NoSpace(AbelianInvariants(G)), "; F(2, k) ", NoSpace(AbelianInvariants(Fk)), "\n");
od;
Print("3. k = 6, 8 .. 12: classes of subgroups of index at most 12, and those with a 0 among the abelian invariants\n");
for k in [6, 8, 9, 10, 11, 12] do
  G := F / [T*A*T^-1*(B*A)^-1, T*B*T^-1*A^-1, T^k];
  L := LowIndexSubgroupsFpGroup(G, 12);
  Print("   k = ", k, ": ", Length(L), " classes; with a 0: ",
        NoSpace(List(Filtered(L, h -> 0 in AbelianInvariants(h)), h -> [Index(G, h), AbelianInvariants(h)])), "\n");
od;
QUIT;
