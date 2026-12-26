import json
def rot(w):
    # the turn of the three axes (x,y,z) at the quaternions: linear part of h there
    T={'l':((1,0,0),(0,0,1),(0,-1,0)),'r':((0,0,1),(0,1,0),(-1,0,0)),'p':((0,1,0),(1,0,0),(0,0,1))}
    M=((1,0,0),(0,1,0),(0,0,1))
    for c in w: M=tuple(tuple(sum(T[c][i][k]*M[k][j] for k in range(3)) for j in range(3)) for i in range(3))
    return M
def order(M):
    I=((1,0,0),(0,1,0),(0,0,1)); P=M; n=1
    while P!=I: P=tuple(tuple(sum(M[i][k]*P[k][j] for k in range(3)) for j in range(3)) for i in range(3)); n+=1
    return n
for s in open('run2_full.txt'):
    r=json.loads(s); q=r['weight']-r['others']; M=rot(r['ring']); tr=sum(M[i][i] for i in range(3))
    print(r['ring'].ljust(10),'t',r['t'],'f',r['f'],'all',r['weight'],'quaternions',q,'others',r['others'],'turn of order',order(M),'trace',tr,'families',r.get('families_up_to_signs'))
