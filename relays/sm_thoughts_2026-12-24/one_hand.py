"""WHAT_GIVES_MASS_ON_ONE_PAGE.md, C: are the light waves that were used all of the one hand that the turn keeps? In frames carried out from the special point the turn leaves such a wave as it is, so a step comes from an odd number-wave and a bending from an even one. No data. python3 one_hand.py [RUN ...]"""
import sys
import numpy as np
import one_alone as O
for run in sys.argv[1:] or ["LFLFFFF", "LLFLLFLF", "LLFFLFFF"]:
    X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); D = O.cell(run, X, sg); L = 13
    odd = lambda c, l0: sum(np.sum(c[(l * l - l0 * l0):((l + 1) ** 2 - l0 * l0)] ** 2) for l in range(l0, L + 1) if l % 2) / np.sum(c ** 2)
    out = ["bendings without a sign, odd part: " + " ".join("%.0e" % odd(O.solve(D, (0, 0), 3, L)[0][:, j], 2) for j in range(2))]
    for c in ((0, 1), (1, 0), (1, 1)):
        if O.after(run, c) == c: s, f = O.solve(D, c, 0, L)[0], O.solve(D, c, 3, L)[0]; out.append("sign %s: step, even part %.0e; bendings, odd part %s" % (c, 1 - odd(s[:, 0], 1), " ".join("%.0e" % odd(f[:, j], 2) for j in range(2))))
    print(run, "|", " | ".join(out))
