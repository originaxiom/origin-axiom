"""P-979, the SM seat's M151, made again by main: one field that holds the products of an even number of five letters (16); a letter i added (e_i ^) or taken away (its inverse).
How does the term that joins two such fields behave when the two change places? Pairing: the coefficient of e1 e2 e3 e4 e5 in (reversed A) ^ (X B). Whole numbers."""
from itertools import combinations
import numpy as np
W = [w for k in range(6) for w in combinations(range(5), k)]; at = {w: i for i, w in enumerate(W)}; N = len(W); size = np.array([len(w) for w in W])


def add(i):
    M = np.zeros((N, N), int)
    for w in W:
        if i not in w: M[at[tuple(sorted(w + (i,)))], at[w]] = (-1) ** sum(x < i for x in w)
    return M


def pairing():
    B = np.zeros((N, N), int)
    for w in W:
        v = tuple(x for x in range(5) if x not in w); s = (-1) ** (len(w) * (len(w) - 1) // 2)                     # reversed
        B[at[w], at[v]] = s * (-1) ** sum(x > y for x in w for y in v)
    return B


def law(part):
    """the tables between even products, for each letter: 'plain' asks nothing, 'counts' asks how many letters are there"""
    B = pairing(); out = []; even = size % 2 == 0
    for i in range(5):
        for X in (add(i), add(i).T):
            Y = X if part == 'plain' else X @ np.diag(size) - np.diag(size) @ X * 0
            out.append((B @ Y)[np.ix_(even, even)])
    return out


def alike(T): return np.array_equal(T, T.T)


def split(part, a, b):
    """the piece between products of a and of b letters, and whether it is alike when the two change places"""
    s = size[size % 2 == 0]; got = []
    for T in law(part):
        P = T[np.ix_(s == a, s == b)]; Q = T[np.ix_(s == b, s == a)]
        if P.any(): got.append(np.array_equal(P, Q.T))
    return got


if __name__ == '__main__':
    print('asks nothing: alike under a change of places, all ten:', all(map(alike, law('plain'))), '| ten with ten', split('plain', 2, 2), '| ten with five-bar', split('plain', 2, 4), '| neutral with five-bar', split('plain', 0, 4))
    print('asks how many (control): alike:', [alike(T) for T in law('counts')])
