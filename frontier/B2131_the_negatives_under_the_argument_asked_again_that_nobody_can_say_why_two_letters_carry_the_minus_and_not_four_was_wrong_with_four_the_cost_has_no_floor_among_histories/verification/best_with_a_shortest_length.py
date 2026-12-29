"""B2131, section 3: the best worth with none, two and four letters carrying the minus, for each shortest length, from the kept list.   python3 best_with_a_shortest_length.py with_a_shortest_length_71.txt"""
import sys
CUT=(0.003,.05,.1,.15,.2,.3,.4,.5); R=[]
for l in open(sys.argv[1]):
    if 'no answer' in l: continue
    p=l.split('|'); r,s=p[0].split(); R.append((r,float(s),[tuple(map(float,x.split())) for x in p[1:]]))
print(len(R),'signs on',len({r[0] for r in R}))
row=lambda r:max(map(len,r.split('F')))
for i,c in enumerate(CUT):
    b=[max((x[2][i][j],x[0]) for x in R) for j in range(3)]
    w=[sum(max(range(3),key=lambda j:x[2][i][j])==k for x in R) for k in range(3)]
    print('shortest %.3f | best none %.0f %s | two %.0f %s | four %.0f %s | cheapest on none %d two %d four %d'%(c,*b[0],*b[1],*b[2],*w))
    print('      four, best by longest row 1..7:',[round(max(x[2][i][2] for x in R if row(x[0])==k)) for k in range(1,8)],' two:',[round(max(x[2][i][1] for x in R if row(x[0])==k)) for k in range(1,8)])
