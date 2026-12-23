"""K_L, the Szego-kernel couplings and the Bargmann quartet B(s) of card Q0147, from my own density nodes"""
import numpy as np

TAU = 2j * np.sqrt(3)
Q0 = np.exp(1j * np.pi * TAU)
PC = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], complex)
NN = np.arange(-10, 11)


def psi(j, z):
    return np.sum(np.exp(3j * np.pi * TAU * (NN + j / 3) ** 2 + 2j * np.pi * (3 * NN + j) * z))


def J1(z):
    n = np.arange(22)
    return np.sum(2 * (-1.0) ** n * Q0 ** ((n + 0.5) ** 2) * np.sin((2 * n + 1) * np.pi * z))


J1p0 = np.sum(2 * (-1.0) ** np.arange(22) * Q0 ** ((np.arange(22) + 0.5) ** 2) * (2 * np.arange(22) + 1) * np.pi)


def szego(z, p):
    return J1p0 * J1(z + p) / (2 * np.pi * J1(z) * J1(p))


def KL(z, d, w):
    P = np.array([[psi(j, zz) for zz in z] for j in range(3)])
    g = d * w * np.exp(-6 * np.pi * z.imag ** 2 / TAU.imag)
    return (np.conj(P) * g) @ P.T


def msqrt_inv(K):
    e, V = np.linalg.eigh(K)
    return V @ np.diag(e ** -0.5) @ V.conj().T


def couplings(s, ephi):
    """ephi: e^phi at z_k^(s), k = 0, 1, 2"""
    zk = [(s * k + (k + 1) * TAU) / 6 for k in range(3)]
    Psi = np.array([[psi(j, zz) for zz in zk] for j in range(3)])
    if s == 0:
        p, J3, sh = (1 + TAU) / 2, PC, ([-z for z in zk], [z + 0.5 for z in zk], list(zk))
    else:
        p = (s + TAU) / 6
        J3 = np.diag([1, np.exp(2j * np.pi * s / 3), np.exp(4j * np.pi * s / 3)]) @ PC
        sh = ([-z - s / 12 for z in zk], [z + 0.5 for z in zk], [z + s / 6 for z in zk])
    A1 = Psi @ np.diag([szego(z, p) for z in sh[0]])
    A2 = J3 @ Psi @ np.diag([szego(z, p) for z in sh[1]])
    A3 = J3 @ Psi @ np.diag([szego(z, p) for z in sh[2]])
    KRm = np.diag(np.sqrt(ephi))               # K_R^(-1/2) = diag(e^(phi/2))
    return [A1, A2, A3], KRm


def B_of(H1, H2):
    e1, U1 = np.linalg.eigh(H1)
    e2, U2 = np.linalg.eigh(H2)
    V = U1.conj().T @ U2
    return (V[0, 0] * V[1, 1] * np.conj(V[0, 1]) * np.conj(V[1, 0])).imag


def Hs(K, A, KRm):
    Ki = msqrt_inv(K)
    out = []
    for a in A:
        W = Ki @ a @ KRm
        out.append(W @ W.conj().T)
    return out
