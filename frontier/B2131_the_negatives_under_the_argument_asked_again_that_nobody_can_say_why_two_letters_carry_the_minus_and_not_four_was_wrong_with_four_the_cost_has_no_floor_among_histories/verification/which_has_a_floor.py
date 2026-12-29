"""B2131, section 2: along ever longer rows a history's worth at one loop is that of one ring, 12/(l^4 x^2) times a number (B2122, section 2).  Here is that number for every way to give an even number of N letters a minus, from its parts, and how much matter it bears.
Below nought: dear without end, so there is a floor.  Above: cheap without end.    python3 which_has_a_floor.py"""
FORCE, MATTER = 5, 24                                   # a very short way that turns little: the force's five ways for each member, matter's 2 x 12 for each product of letters, three families
Z7 = sum(n**-7.0 for n in range(1, 400))


def ring(N, q, matter=MATTER):
    """odd rounds hear the minus, even ones do not. The force counts s s - 1, s = letters with a plus less those with a minus; matter 2^N if no letter turns, and nothing as soon as one does"""
    s = N - 2 * q; odd = FORCE * (s * s - 1) - (matter * 2**N if q == 0 else 0); even = FORCE * (N * N - 1) - matter * 2**N
    return Z7 * (odd * (1 - 2.0**-7) + even * 2.0**-7)


def bears(N, q):
    """the matter, in families, at which the ring's worth changes its sign"""
    s = N - 2 * q; return (FORCE * (s * s - 1) * (2**7 - 1) + FORCE * (N * N - 1)) / 2**N / (MATTER / 3)


if __name__ == "__main__":
    for N in (3, 4, 5, 6, 7, 9): print("%d letters, so many with a minus: worth of the ring: %s" % (N, {q: round(ring(N, q), 1) for q in range(0, N + 1, 2)}))
    print("five letters, by families of matter: %s" % {fam: {q: round(ring(5, q, 8 * fam), 1) for q in (0, 2, 4)} for fam in (0, 1, 2, 3, 6)})
    print("five letters: with a minus on two there is a floor from %.2f families on, with a minus on four from %.1f" % (bears(5, 2), bears(5, 4)))
