"""the hyperbolic density e^phi = |u'| / Im u of the punctured torus at tau, from my uniformising solver (../Q0163/end_mine.py)"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Q0163"))
import numpy as np
import end_mine as E


class Uni:
    def __init__(self, tau, c0):
        self.T, self.c, self.MA, self.MB, self.res, self.z0 = E.solve_c(tau, c0)
        self.a = -1j / (2 * np.pi)
        self.imb = E.imb(self.MA)
        self.Y0 = E.frob(self.T, self.c, self.z0)

    def sols(self, z):
        """(y2, y1) and derivatives at z, continued along the straight path from z0"""
        Y0, Y1 = E.transport(self.T, self.c, self.z0, z)
        return Y1

    def density(self, z):
        Y = self.sols(z)
        y2, y1 = Y[0, 0], Y[0, 1]
        W = Y[0, 1] * Y[1, 0] - Y[0, 0] * Y[1, 1]           # y1 y2' - y2 y1'
        u = self.a * y2 / y1 + 1j * self.imb
        du = self.a * W / y1 ** 2
        return abs(du) / u.imag, W


def density_at(U, z, rmax=0.27):
    """e^phi at z (centred cell), the path from a base point on the small circle in z's own direction"""
    import end_mine as E2
    if abs(z) < rmax:
        Y = E2.frob(U.T, U.c, z)
    else:
        z0 = rmax * z / abs(z)
        _, Y = E2.transport(U.T, U.c, z0, z)
    y2, y1 = Y[0, 0], Y[0, 1]
    W = Y[0, 1] * Y[1, 0] - Y[0, 0] * Y[1, 1]
    # the branch of log in y2 may differ from U's base: Im u is fixed by realness only up to the deck group, so
    # recompute Im b for this base by the A-cycle from the same base point
    return y1, y2, W
