"""Run on the three frozen NPZ files from Q0122, in m003, Dirac, Maass order."""
import sys
import numpy as np
from scipy.linalg import svdvals

def audit(path):
    with np.load(path, allow_pickle=False) as data:
        matrices = {k: svdvals(data[k]) for k in data.files if k.startswith("V_")}
        return matrices, {k: data[k].copy() for k in data.files if k.startswith(("lam_", "lamD_", "rM_"))}

def main(paths):
    (s3,t3),(s4,t4),(sm,tm) = map(audit,paths)
    separation=s3['V_YA_lam0'][-1]/s4['V_YA_lam0'][-2]
    assert separation>10**8
    assert [len(group) for group in (s3,s4,sm)]==[9,11,8]
    for group in (s3,s4,sm):
        assert max(s[-1] for k,s in group.items() if not k.endswith('lam0')) < 1e-7
    for height in ('YA','YB'):
        multiplicities=[np.count_nonzero(sm[f'V_M_{height}_{i}']<1e-7) for i in range(4)]
        assert multiplicities==[2,1,2,1],multiplicities
    def drift(group,key):
        return np.max(np.abs(group[key+'YA']-group[key+'YB']))
    drifts=[drift(group,key) for group,key in ((t3,'lam_'),(t4,'lamD_'),(tm,'rM_'))]
    gap,i,j,c=min((abs(x-np.sqrt(y*y+c)),i,j,c) for i,x in enumerate(t4['lamD_YA'])
                  for j,y in enumerate(tm['rM_YA']) for c in (0,1,1/4,-1/4,3/2,-3/2,9/4))
    assert (i,j,c)==(3,2,0) and gap>1e6*(drifts[1]+drifts[2])
    print("SVD matrices",len(s3)+len(s4)+len(sm),"kernel separation",format(separation,'.6g'))
    print("Maass threshold counts at both heights",list(map(int,multiplicities)))
    print("Stored two-height frequency drifts",*[format(x,'.4g') for x in drifts])
    print("Least of 140 printed-input gaps",format(gap,'.10g'),"row",i+1,"column",j+1,"shift",c)

if __name__=='__main__':
    main(sys.argv[1:])
