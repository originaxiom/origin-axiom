from fractions import Fraction as Fr; import solve
def ph(k,b): return [int(24*(2*b*(Fr(m)-Fr(k,2))+e*b))%24 for m in range(k+1) for e in (1,-1)]
for nm,b in (("none",Fr(0)),("quarter",Fr(1,8)),("third",Fr(1,6)),("half",Fr(1,4))):
    for k in (0,2,4,6,8):
        st=[(a,c,-Fr(S,2)) for a,c,S in solve.steps(ph(k,b)) if a!=c]; out=[]
        for a,c,s in st:
            if out and out[-1][2]==s: out[-1][1]=c
            else: out.append([a,c,s])
        print("%-8s k=%d "%(nm,k)+"  ".join("(%s, %s): %s"%(a,c,s) for a,c,s in out))
