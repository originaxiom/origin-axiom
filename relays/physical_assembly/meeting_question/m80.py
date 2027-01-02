"""M80. Standalone exact implementation. No project imports, no files read."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd,lcm
from typing import NamedTuple
import sys

I=(1,0,0,1)
S=(0,-1,1,0)
K=(-1,5,0,1)
T=(2,-1,1,0)
A,B,C=range(3)
edges=((A,B),(B,C),(C,A))
digits=((3,),(1,3,2),(1,1,2))
# Points represented by Re z and |z|^2.
p=(Q(5,2),Q(17,2))
q=(Q(-1,5),Q(2,5))
marks=(p,q,q)
bases=(I,T,T)


def check(ok,msg):
    if not ok:
        raise SystemExit('FAIL '+str(msg))


def multiply(*ms):
    x,y,z,w=I
    for a,b,c,d in ms:
        x,y,z,w=x*a+y*c,x*b+y*d,z*a+w*c,z*b+w*d
    return x,y,z,w


def dual(m):
    a,b,c,d=m
    return d,-b,-c,a


def det(m):
    a,b,c,d=m
    return a*d-b*c


def trace(m):
    return m[0]+m[3]


def inverse(m):
    check(abs(det(m))==1,'unimodular')
    return tuple(det(m)*a for a in dual(m))


def project(m):
    return m if next(v for v in m if v)>0 else tuple(-v for v in m)


def conjugate(u,m):
    return multiply(u,m,inverse(u))


def apply(u,pos):
    a,b,c,d=u
    x,r=pos
    div=c*c*r+2*c*d*x+d*d
    return ((a*c*r+(a*d+b*c)*x+b*d)/div,(a*a*r+2*a*b*x+b*b)/div)


M=tuple(multiply(*[(t,1,1,0) for t in w]) for w in digits)


def signed_angle(g,h):
    return 2*trace(multiply(g,h))-trace(g)*trace(h)


def solve(g,h):
    # Each axis is a line in (x,|z|^2) coordinates.
    a,b,c,d=g
    e,f,k,l=h
    div=(d-a)*k-(l-e)*c
    if div==0:
        return None
    x,r=Q(b*k-f*c,div),Q((d-a)*f-(l-e)*b,div)
    return (x,r) if x*x<r else None


def at_mark(i,pos):
    # The positive return advances strictly along its own axis in increasing x.
    # Stop at the first point at or beyond the fixed mark. Never round.
    target=marks[i]
    step=M[i] if pos[0]<target[0] else inverse(M[i])
    turn=I
    while pos[0]!=target[0]:
        new=apply(step,pos)
        check((new[0]-pos[0])*(target[0]-pos[0])>0,'axis order')
        if (new[0]-target[0])*(pos[0]-target[0])<0:
            return None
        pos=new
        turn=multiply(step,turn)
    check(pos==target,'mark height')
    return turn


def ring(i,reverse):
    x=''.join('lr'[k%2]*t for k,t in enumerate(2*digits[i]))
    u=S if reverse else I
    if reverse:
        x=x[::-1].translate(str.maketrans('lr','rl'))
    frames=[]
    for ch in x:
        frames.append(u)
        a,b,c,d=u
        u=(a,a+b,c,c+d) if ch=='l' else (a+b,b,c+d,d)
    ret=multiply(M[i],M[i])
    check(project(multiply(u,inverse(frames[0])))==project(inverse(ret) if reverse else ret),
          'end of ring')
    return x,frames


class Entry(NamedTuple):
    left:int
    right:int
    placement:tuple
    reverse:bool
    start1:int
    start2:int
    middle:int


def census(i,j,mode):
    # Trace each shift orbit once. Compare consecutive disagreements cyclically.
    found=[]
    total=Counter()
    x,X=ring(i,False)
    for rev in (False,True):
        if mode=='--forward' and rev:
            continue
        y,Y=ring(j,rev)
        n,m=len(x),len(y)
        for shift in range(gcd(n,m)):
            length=lcm(n,m)
            mismatch=[t for t in range(length) if x[t%n]!=y[(t+shift)%m]]
            if not mismatch:
                continue
            for u,v in zip(mismatch,mismatch[1:]+[length+mismatch[0]]):
                # Anchor on the last edge of the common segment.
                r,s=v%n,(v+shift)%m
                z=multiply(X[r],inverse(Y[s]))
                check(det(z)==1,'raw frame')
                place=solve(M[i],conjugate(z,M[j]))
                check((place is not None)==(x[u%n]!=x[v%n]),'crossing test')
                if place is None:
                    continue
                total[rev]+=1
                one=at_mark(i,place)
                two=at_mark(j,apply(inverse(z),place))
                if one is None or two is None:
                    continue
                if mode=='--half' and det(one)<0:
                    continue
                t=project(multiply(one,z,inverse(two)))
                found.append(Entry(det(one),det(two),t,rev,r,s,v-u-1))
    return found,total


def frame(i,sign):
    return multiply(I if sign==1 else K,bases[i])


def chart_list(i,j):
    # At p only I,K fix it. Pick the oriented representative of each pass.
    result=[]
    for a,b in product((1,-1),repeat=2):
        u,v=frame(i,a),frame(j,b)
        check(apply(u,marks[i])==p==apply(v,marks[j]),'vertex')
        g,h=conjugate(u,M[i]),conjugate(v,M[j])
        check(solve(g,h)==p,'chart incidence')
        # Both cross x=2 and x=3 inside the upper half plane.
        for r in (g,h):
            check(all(Q(r[1]+(r[0]-r[3])*x,r[2])>x*x for x in (2,3)),'strip')
        result.append((a,b,project(multiply(inverse(u),v)),g[2]*h[2]<0))
    return Counter(result)


def loop(maps):
    return project(multiply(*maps))


def same_visit(row):
    return all(row[i].right==row[(i+1)%3].left for i in range(3))


def project_rows(rows,weight,lists):
    for i in range(3):
        marginal=Counter(r[i] for r in rows)
        check({k:n*weight for k,n in marginal.items()}=={k:Q(1,4) for k in lists[i]},
              'projection of complete raw rows')
        for key in (lambda x:x.placement,lambda x:0):
            base=Counter(key(z) for z in lists[i])
            induced=Counter(key(r[i]) for r in rows)
            check({k:n*weight for k,n in induced.items()}==
                  {k:Q(n,4) for k,n in base.items()},'projection after forgetting')


def main(mode):
    check(M==((3,1,1,0),(9,4,7,3),(5,2,3,1)),'input')
    # Bound |c|^2 Im(p)^2 <= 1 forces c=0. Recover all b from x.
    stabilizers=set()
    for a,d in product((1,-1),repeat=2):
        b=(d-a)*p[0]
        check(b.denominator==1,'integral')
        stabilizers.add(project((a,int(b),0,d)))
    check(stabilizers=={project(I),project(K)},'stabilizer')
    tables=[]
    angles=[]
    for i,j in edges:
        rows,total=census(i,j,mode)
        print('edge',i,j,'whole raw by reading',total[False],total[True],
              'weight',Q(sum(total.values()),4),'marked',len(rows),flush=True)
        check(Counter(e[:4] for e in rows)==chart_list(i,j),'chart vs letters')
        reverse,revtotal=census(j,i,mode)
        check(revtotal==total and Counter((r.right,r.left,project(inverse(r.placement)),r.reverse)
                                          for r in reverse)==chart_list(i,j),'interchange')
        if (i,j)==(A,B):
            check(sum(total.values())==40,'AB control')
        table={}
        for r in rows:
            n=abs(signed_angle(M[i],conjugate(r.placement,M[j])))
            table[r.placement]=n//((1,2,2)[i]*(1,2,2)[j])
            check(n==table[r.placement]*(1,2,2)[i]*(1,2,2)[j],'no truncation')
            print(' ',*r,'absolute numerator',n,flush=True)
        check(len(set(table.values()))==len(table)==2,'two readable placements')
        angles.append(table)
        tables.append(rows)
    allrows=list(product(*tables))
    joined=[r for r in allrows if same_visit(r)]
    check(len(allrows)==64 and len(joined)==8,'raw extensions')
    project_rows(allrows,Q(1,64),tables)
    project_rows(joined,Q(1,1 if mode=='--weight' else 8),tables)
    quotient=Counter()
    for row in allrows:
        ts=[r.placement for r in row]
        if mode=='--bad-edge':
            ts[0]=project(multiply(K,ts[0]))
        v=loop(ts)
        check(v in stabilizers,'in stabilizer')
        check(loop([inverse(t) for t in ts[::-1]])==project(inverse(v)),'reverse')
        if same_visit(row):
            check(v==I,'join closes')
        for ref in ((1,1,0,1),K,S):
            changed=[multiply(ref,ts[0]),ts[1],multiply(ts[2],inverse(ref))]
            if mode=='--forget':
                changed[2]=ts[2]
            check(loop(changed)==project(conjugate(ref,v)),'frame transport')
        u=tuple(angles[i][t] for i,t in enumerate(ts))
        quotient[u,v==I]+=1
    shared=Counter(tuple(angles[i][r.placement] for i,r in enumerate(row)) for row in joined)
    check(len(shared)==4 and set(shared.values())=={2},'joint classes')
    check(len(quotient)==8 and set(quotient.values())=={8},'independent classes')
    for (u,ok),count in sorted(quotient.items()):
        check(ok==(u in shared),'representability')
        for signs in product((-1,1),repeat=3):
            x,y,z=[a*s for a,s in zip(u,signs)]
            gram=13*37*10+2*x*y*z-13*y*y-37*z*z-10*x*x
            check(gram%16==(0 if ok else 8),'congruence')
        print('absolute',u,'closes',ok,'raw shared',shared[u],'raw product',count,flush=True)
    # Forgetting a vertex in the four classes gives two copies of each option.
    for k in range(3):
        check(sorted(Counter(u[k] for u in shared).values())==[2,2],'unit projection')
    print('raw product / closing / shared',len(allrows),
          sum(n for (_,yes),n in quotient.items() if yes),len(joined),flush=True)
    ts=[r.placement for r in joined[0]]
    for turn in (M[0],multiply(M[0],M[0])):
        v=project(multiply(turn,*ts))
        check(v==project(turn) and v!=I and apply(v,p)!=p,'connecting arc')
        print('extra arc',v,'det',det(v),flush=True)
    print('PASS M80')


if __name__=='__main__':
    check(sys.argv[1:] in ([],['--bad-edge'],['--half'],['--forward'],['--weight'],['--forget']),'argument')
    main(sys.argv[1] if len(sys.argv)>1 else '')
