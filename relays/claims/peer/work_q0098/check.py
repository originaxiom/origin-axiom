"""Congruence vs similarity in the metric and the Jacobi operator."""
from sympy import Matrix,diag,eye
import sys
k=diag(1,4,9)
j=Matrix([[0,0,1],[1,0,0],[0,1,0]])
b=diag(1,1,1) if '--skip-whitening' in sys.argv else diag(1,2,3).inv()
kp=b.T*k*b
jp=b.inv()*j*b
if kp!=eye(3):
    print("FAIL passive change did not whiten");sys.exit(1)
defect=j.T*k*j-k
assert defect!=0*eye(3) and jp.T*kp*jp-kp==b.T*defect*b
assert kp*jp==jp*kp
print("DECISIVE: passive GL congruence makes metric condition number one and bare commutator zero")
print("DECISIVE: adjoint metric defect remains nonzero and transforms by congruence")
