"""Row-level reanalysis of the producer's published C24 numerical data."""
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path
import sys


def pair(j,k):
    return min((j%30,k%30),((-j)%30,(-k)%30))


def label(row,col):
    return tuple(round(60*v) for k,v in sorted(row[col].items()) if k!="diag")


def main():
    rows=json.loads(Path(__file__).with_name("c24_results.json").read_text())["rows"]
    marks={pair(int(30*Fraction(r["a"])),int(30*Fraction(r["b"]))):r for r in rows}
    chosen={v for v in marks if v[0]%5}
    bases={v for v in chosen if (v[1]-2*v[0])%5==0}
    a=Counter(label(marks[v],"r4050") for v in bases)
    b=Counter(label(marks[v],"r4050") for v in chosen)
    if len(marks)!=288 or len(a)!=12 or b!={k:5*n for k,n in a.items()}:
        print("FAIL signed-pair census or fivefold histogram"); return 1
    if not all(label(marks[v],"r3040")==label(marks[v],"r4050") for v in chosen):
        print("FAIL two windows disagree on a nonvertical mark"); return 1
    step=5 if "--change-shear" in sys.argv else 6
    blocks=[{pair(j,k-h*step*j) for h in range(5)} for j,k in bases]
    if len(blocks)!=48 or any(len(block)!=5 for block in blocks) or set.union(*blocks)!=chosen:
        print("FAIL proposed shear does not partition chosen marks"); return 1
    lengths=Counter(len({label(marks[v],"r4050") for v in block}) for block in blocks)
    print("DECISIVE: nonvertical pairs and retained labels",len(chosen),len(b))
    print("DECISIVE: labels per five-element orbit and frequency",sorted(lengths.items()))
    return 0


if __name__=="__main__":
    sys.exit(main())
