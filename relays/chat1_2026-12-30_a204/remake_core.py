"""Taken unchanged from remake.py: Einstein's law for the empty closed room, in logs."""
import numpy as np
def rhs(T, y):
    X = np.exp(2*y[:3]); return np.concatenate([y[3:], [((X[1]-X[2])**2-X[0]**2)/2, ((X[2]-X[0])**2-X[1]**2)/2, ((X[0]-X[1])**2-X[2]**2)/2]])
def start(u, lam=1.0, pos=(-6., -8., -11.)):
    den = 1+u+u*u; p = np.array([u/den, -(1+u)/den, -u*(1+u)/den])*lam   # toward the beginning
    y = np.array(pos); X = np.exp(2*y)
    pot = (X@X-2*(X[0]*X[1]+X[1]*X[2]+X[2]*X[0]))/4
    # p1p2+p2p3+p3p1 = pot : mend the third speed
    p[2] = (pot-p[0]*p[1])/(p[0]+p[1]); return np.concatenate([y, p])
