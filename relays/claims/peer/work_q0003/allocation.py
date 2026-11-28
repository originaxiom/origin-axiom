"""Audit allocation from the disclosed historical Review 87 manifest."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import sys


def main():
    data=Path(__file__).with_name("review87_plants.txt").read_bytes()
    if sha256(data).hexdigest()!="85455f2cc650a0638d9b086119f663d54083e37c2d8a72e50ff9ddfe421c4018":
        print("FAIL historical manifest hash");return 1
    arcs=[line.split("|")[1].strip() for line in data.decode().splitlines() if line.startswith("PLANT ")]
    if "--relocate-sixth" in sys.argv:
        arcs[5]="B2012"
    sample=set("B1980 B1983 B1993 B1995 B1996 B2004 B2008 B2009 B2011 B2012".split())
    untouched=sorted(sample-set(arcs))
    if len(arcs)!=8 or untouched!=["B1980","B1995","B2012"]:
        print("FAIL allocation of historical edits",untouched);return 1
    print("DECISIVE: eight edits affect",len(set(arcs)),"distinct arcs")
    print("DECISIVE: untouched arcs",*untouched)
    print("DECISIVE: arc with multiple edits",*[a for a,n in Counter(arcs).items() if n>1])
    return 0


if __name__=="__main__":
    sys.exit(main())
