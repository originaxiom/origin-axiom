import cvxpy as cp, numpy as np, math
th=math.pi/12; w=np.exp(2j*np.pi/3); P=np.array([[0,1],[1,0]],complex); DD=np.diag([np.exp(1j*math.pi/4),np.exp(-1j*math.pi/4)])
Dk=[np.diag([np.exp(1j*math.pi/6)*w**k,np.conj(np.exp(1j*math.pi/6)*w**k)]) for k in range(3)]
gs=(math.sqrt(24-6*math.sqrt(3))-math.sqrt(6))/6; print('g*',gs)
def b(g):
    K=DD@(np.eye(2)+g*P); S=cp.Variable((2,2),hermitian=True); c=cp.Variable()
    cons=[cp.bmat([[c*np.eye(2)-D.conj().T@S@D, K.conj().T],[K,S]])>>0 for D in Dk]
    # hermitian S1 for eps: S = S0 + S1 eps not used
    p=cp.Problem(cp.Minimize(c),cons); p.solve(solver='CLARABEL'); return c.value,S.value
for g in (.05,.1,.2,gs,.25,.5,1,2):
    v,S=b(g); print(round(g,5),v,v-2*math.cos(th)-2*g,np.round(S,5).tolist())
