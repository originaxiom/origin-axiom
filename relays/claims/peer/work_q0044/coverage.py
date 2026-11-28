"""Coverage and defined-value audit of the published sixteen-row comparison."""
from fractions import Fraction
from math import gcd, isfinite
from pathlib import Path
import json
import sys


def main():
    marks=sorted((j,k) for j in range(30) for k in range(30)
                 if gcd(gcd(j,k),30)==1 and (k-2*j)%5==0)
    slow={(8,1),(8,11),(8,21),(22,9),(22,19)}
    chosen=set(marks[::8]) | slow
    rows=json.loads(Path(__file__).with_name("rates30_run.json").read_text())
    table={(int(30*Fraction(r["a"])),int(30*Fraction(r["b"]))):r for r in rows}
    keys=[f"{sec}_{ratio}" for sec in ("up","down","lep") for ratio in ("m1m3","m2m3")]+["V12","V13","V23"]
    if "--missing-entry" in sys.argv:
        table[min(chosen)]["V12"]=None
    if len(chosen)!=16 or set(table)!=set(marks) or any(
        not isinstance(table[m][k],(int,float)) or not isfinite(table[m][k])
        for m in chosen for k in keys+["diag"]):
        print("FAIL selected reference rows or defined masks"); return 1
    def label(m):
        return tuple(round(60*table[m][k]) for k in keys)
    unsigned={min((j,k),((-j)%30,(-k)%30)) for j,k in chosen}
    print("DECISIVE: signed sample, distinct unsigned marks, total signed marks",len(chosen),len(unsigned),len(marks))
    print("DECISIVE: finite selected reference rates and diagonals",len(chosen)*len(keys),len(chosen))
    print("DECISIVE: rounded labels in sample and full reference at these heights",len({label(m) for m in chosen}),len({label(m) for m in marks}))
    return 0


if __name__=="__main__":
    sys.exit(main())
