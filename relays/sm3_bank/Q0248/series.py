"""the Frobenius pair at the puncture of y'' + (wp/4 + c) y = 0, solved from the equation, against a printed pair"""
import numpy as np
import end_mine as E


def second_coefficients(T, c):
    """(alpha, beta) in y_1 = z^(1/2) (1 + alpha z^2 + ...), y_2 = y_1 log z + z^(1/2) (beta z^2 + ...), over c, read off
    a solution transported by the equation itself from |z| = 0.02 (no use of the recursion beyond the start)"""
    out = []
    for z in (0.05, 0.1):
        z0 = 0.02 + 0j
        _, Y = E.transport(T, c, z0, z + 0j)
        y2, y1 = Y[0]
        a = (y1 / z ** 0.5 - 1) / z ** 2 / c
        b = ((y2 - y1 * np.log(z)) / z ** 0.5) / z ** 2 / c
        out.append((a.real, b.real))
    # the next term is of relative order z^2: one Richardson step
    (a1, b1), (a2, b2) = out
    return (4 * a1 - a2) / 3, (4 * b1 - b2) / 3


def residual_order(alpha, beta, c):
    """L = d^2 + 1/(4 z^2) + c on the two-term series: the z^(1/2) coefficients of L y_1 and of the log-free part of L y_2
    (wp = 1/z^2 + O(z^2), so nothing else enters at this order); both vanish for a solution"""
    return 4 * alpha + c, 4 * beta + 4 * alpha
