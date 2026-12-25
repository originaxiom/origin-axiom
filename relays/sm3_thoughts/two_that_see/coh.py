import sys; sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../../sm3_bank/M35'))
from spaces import *
B=[np.eye(2,dtype=complex),np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
def O31(M,anti=False):
    M=M/np.sqrt(np.linalg.det(M)+0j); R=np.zeros((4,4))
    for j,b in enumerate(B):
        X=M@(b.conj() if anti else b)@M.conj().T
        for i,c in enumerate(B): R[i,j]=(np.trace(c@X)/2).real
    return R
eta=np.diag([1.,-1,-1,-1])
def h1(G,h,n,s):
    mats=dict(G); mats[3]=s*G[3]; 
    for k in (1,2,3): mats[-k]=np.linalg.inv(mats[k])
    rows=[]; res=0
    for w in [(3,k,-3)+inv(h[k]) for k in (1,2)]+[(3,)*(2*n)]:
        J={1:np.zeros((4,4)),2:np.zeros((4,4)),3:np.zeros((4,4))}; S=np.eye(4)
        for x in w:
            if x<0: S=S@mats[x]
            J[abs(x)]=J[abs(x)]+(1 if x>0 else -1)*S
            if x>0: S=S@mats[x]
        res=max(res,abs(S-np.eye(4)).max()); rows.append(np.hstack([J[1],J[2],J[3]]))
    M=np.vstack(rows); M=M/np.linalg.norm(M,axis=1)[:,None]; sv=np.linalg.svd(M,compute_uv=False)
    ker=(sv<1e-6*sv[0]).sum(); return ker-4, res, sv[-8:]
