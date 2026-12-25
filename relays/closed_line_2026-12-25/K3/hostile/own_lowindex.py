"""K3, the hostile reader: which subgroups of small index have infinite first homology (GAP, a second program;
exploration, not decisive; exact; no data).

The plan's explored note says that each of four closed-run groups has subgroups of small index with infinite first
homology. The second computation writes that this "is accounted for": the kernel K of Gamma -> G has free rank 3 or
1, G the finite image of g -> (S(g), e(g)). Every bundle of the task's list factors through G. For a subgroup H of
finite index the free rank of H made abelian is dim H^1 of Gamma with the functions on Gamma / H as coefficients
(the lemma on induced modules, from memory), and the part of it that bundles through G can give is the free rank of
H K, the subgroup with the same image in G. So

        excess(H) = free rank of H - free rank of H K

is room in bundles that do NOT factor through G, and are not on the list.

This script asks GAP for EVERY subgroup of index at most MAX_INDEX of each of the 11 groups, up to conjugacy (its own
low-index routine), and for each with infinite first homology gives the index, the free rank of H, the free rank of
H K (the preimage of the image of H), and whether H contains K.

The groups are handed to GAP as relators made by own_affine.py; the image G is handed over as the permutations that
the matrices of V give on the six vectors +-e_1, +-e_2, +-e_3 (V is faithful on G: e = det V and S = e V).

    python3 own_lowindex.py > own_lowindex_out.txt        (needs gap on the path; about five minutes)
"""
import pathlib
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import own_affine as base      # noqa: E402

MAX_INDEX = 8

GAP = r'''
SizeScreen([4000, 24]);;
F := FreeGroup("a", "b", "T");; a := F.1;; b := F.2;; T := F.3;;
FreeRank := function(H) return Number(AbelianInvariants(H), x -> x = 0); end;;
Study := function(name, rels, perms, maxindex)
  local G, P, phi, subs, H, rank, img, inside, rows, i, total, infinite, outside, excess, rk;
  G := F / rels;
  P := Group(perms);
  phi := GroupHomomorphismByImages(G, P, GeneratorsOfGroup(G), perms);
  if phi = fail then Print("RUN ", name, " FAIL the image is not a homomorphism\n"); return; fi;
  subs := LowIndexSubgroupsFpGroup(G, TrivialSubgroup(G), maxindex);
  total := Length(subs); infinite := 0; outside := 0; excess := 0; rows := [];
  for H in subs do
    rank := FreeRank(H);
    if rank > 0 then
      infinite := infinite + 1;
      i := Index(G, H);
      img := Image(phi, H);
      inside := (Size(P) / Size(img) = i);
      if inside then rk := rank; else rk := FreeRank(PreImage(phi, img)); outside := outside + 1; fi;
      if rank > rk then excess := excess + 1; fi;
      Add(rows, [i, rank, rk, inside]);
    fi;
  od;
  Sort(rows);
  Print("RUN ", name, " order of G ", Size(P), "; classes of subgroups of index at most ", maxindex, ": ", total,
        "; with infinite first homology: ", infinite, "; not containing K: ", outside, "; with an excess: ", excess, "\n");
  Print("ROWS ", name, " ", rows, "\n");
end;;
'''


def gap_word(w):
    return "*".join({1: "a", 2: "b", 3: "T", -1: "a^-1", -2: "b^-1", -3: "T^-1"}[g] for g in w)


def perm_of(M):
    """the permutation of the six vectors +e_1, +e_2, +e_3, -e_1, -e_2, -e_3 (numbered 1 to 6) that the matrix gives"""
    img = []
    for sign in (1, -1):
        for c in range(3):
            r = next(k for k in range(3) if M[k][c] != 0)
            s = sign * M[r][c]
            img.append(r + 1 if s > 0 else r + 4)
    return "PermList([%s])" % ",".join(map(str, img))


def main():
    if shutil.which("gap") is None:
        print("gap is not on the path; nothing computed")
        return 3
    prog = [GAP]
    hand = []
    for run in base.necklaces(base.MAX_ADDS):
        st = base.setup(run)
        if st["n"] is None:
            continue
        hand.append(st)
        V = next(rho for kind, name, rho in st["reps"] if name == "V")
        prog.append('Study("%s", [%s], [%s], %d);;' % (
            run, ", ".join(gap_word(r) for r in st["relators"]),
            ", ".join(perm_of(base.transpose(V[g])) for g in (1, 2, 3)), MAX_INDEX))     # GAP multiplies permutations from the left: the inverse matrix
    prog.append("QUIT;")
    res = subprocess.run(["gap", "-q"], input="\n".join(prog), capture_output=True, text=True, timeout=3000)
    lines = [ln for ln in res.stdout.splitlines() if ln.startswith(("RUN ", "ROWS "))]
    print("Subgroups of index at most %d of Gamma(run, n), up to conjugacy, by GAP's low-index routine." % MAX_INDEX)
    print("Each row: [index, free rank of H, free rank of H K, whether H contains K]. K: the kernel of Gamma -> G.")
    print("An excess (the second number larger than the third) is room in bundles that do not factor through G.")
    bad = 0
    outside_total = excess_total = 0
    least = []
    for st in hand:
        head = next((ln for ln in lines if ln.startswith("RUN %s " % st["run"])), None)
        rows = next((ln for ln in lines if ln.startswith("ROWS %s " % st["run"])), None)
        if head is None or rows is None or "FAIL" in head:
            bad += 1
            print("%-7s no answer from GAP" % st["run"])
            continue
        outside_total += int(head.split("not containing K: ")[1].split(";")[0])
        excess_total += int(head.rsplit(": ", 1)[1])
        data = [[x.strip() for x in r.split(",")] for r in rows.split(" ", 2)[2].strip()[1:-1].replace("[", "").split("]") if r.strip(" ,")]
        data = [[x for x in r if x] for r in data]
        with_k = [int(r[0]) for r in data if r[3] == "true"]
        with_excess = [int(r[0]) for r in data if int(r[1]) > int(r[2])]
        least.append((st["run"], min(with_k) if with_k else None, min(with_excess) if with_excess else None))
        print("%-7s %-9s n = %d  %s" % (st["run"], st["cls"], st["n"], head.split(" ", 2)[2]))
        print("        %s" % rows.split(" ", 2)[2].replace("true", "yes").replace("false", "no"))
    print("")
    print("least index of a subgroup with infinite first homology that contains K, and of one with an excess (None: none up to %d):" % MAX_INDEX)
    for run, k, e in least:
        print("   %-7s contains K: %s; with an excess: %s" % (run, k, e))
    print("runs answered: %d of %d; subgroups with infinite first homology that do not contain K: %d; with an excess: %d"
          % (len(hand) - bad, len(hand), outside_total, excess_total))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
