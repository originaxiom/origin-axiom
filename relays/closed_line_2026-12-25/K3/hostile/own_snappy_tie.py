"""K3, the hostile reader: a tie between the groups Gamma(run, n) and the closed spaces themselves, by SnapPy
(a third program; exploration, not decisive; no data).

Both blind computations take from the plan and from B2064 that Gamma(run, n) is the group of the run closed along
T T with an axis of order n, and tie it to the record on two runs. Here, for each of the 11 runs with a hand:
  - SnapPy builds the two-sided cover of the open run, the bundle of once-punctured tori whose monodromy is the run
    done twice (as B2064's larger_runs.py does), finds the curve T T on its end (the curve that meets the fibre's
    edge once and stands at a right angle to it), fills along n times that curve, and gives the first homology of
    what results;
  - the kernel of the orientation sign in Gamma(run, n), <a, b, s | s a s^-1 = psi(psi(a)), s b s^-1 = psi(psi(b)),
    s^n = 1> with s = T T, is made abelian here from its exponent sums.
The two are set side by side as lists of prime powers. Floating numbers are used by SnapPy only to choose the curve;
what is printed is whole numbers.

    python3 own_snappy_tie.py > own_snappy_tie_out.txt        (needs the module snappy)
"""
import pathlib
import sys
import warnings
from math import gcd

HERE = pathlib.Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import own_affine as base      # noqa: E402

warnings.filterwarnings("ignore")


def prime_powers(orders):
    out = []
    for d in orders:
        p = 2
        while d > 1:
            q = 1
            while d % p == 0:
                d //= p
                q *= p
            if q > 1:
                out.append(q)
            p += 1
    return sorted(out)


def cover_invariants(st):
    """the two-sided cover of the closed run made abelian: Z^3 modulo the exponent sums of the three relators"""
    psi_a, psi_b = st["psi"]

    def twice(w):
        out = []
        for g in w:
            img = psi_a if abs(g) == 1 else psi_b
            out.extend(img if g > 0 else base.inverse(img))
        return base.reduce_word(out)
    rel = [base.reduce_word((3, 1, -3) + base.inverse(twice(psi_a))), base.reduce_word((3, 2, -3) + base.inverse(twice(psi_b))),
           (3,) * st["n"]]
    rows = [[sum(1 for g in r if g == k) - sum(1 for g in r if g == -k) for k in (1, 2, 3)] for r in rel]
    return base.invariants_3x3(rows)


def snappy_homology(run, n):
    import snappy
    word, flip = "", False
    for c in run.replace("F", "LP") * 2:                       # the run done twice, written in L and R
        if c == "P":
            flip = not flip
        else:
            word += "R" if flip else "L"
    M = snappy.Manifold("b++" + word)

    def fibre_edge(p, q):
        N = M.copy()
        N.dehn_fill((p, q), 0)
        return N.homology().betti_number() == 1
    tr = M.cusp_neighborhood().translations(0)
    edge = next((p, q) for p in range(-9, 10) for q in range(-9, 10) if gcd(p, q) == 1 and fibre_edge(p, q))
    a, b = complex(tr[0]), complex(tr[1])
    along = edge[0] * a + edge[1] * b
    tt = next((p, q) for p in range(-20, 21) for q in range(-20, 21)
              if gcd(p, q) == 1 and abs(p * edge[1] - q * edge[0]) == 1 and abs(((p * a + q * b) / along).real) < 1e-5)
    N = M.copy()
    N.dehn_fill((n * tt[0], n * tt[1]), 0)
    H = N.homology()
    return word, edge, tt, [int(d) for d in H.elementary_divisors()]


def main():
    try:
        import snappy      # noqa: F401
    except Exception:
        print("the module snappy is not here; nothing computed")
        return 3
    same = total = 0
    print("The two-sided cover of each closed run: first homology by SnapPy (filling) and from Gamma(run, n) (exponent sums).")
    for run in base.necklaces(base.MAX_ADDS):
        st = base.setup(run)
        if st["n"] is None:
            continue
        total += 1
        word, edge, tt, divisors = snappy_homology(run, st["n"])
        mine = cover_invariants(st)
        ok = 0 not in divisors and 0 not in mine and prime_powers(divisors) == prime_powers(mine)
        same += ok
        print("%-7s n = %d  bundle b++%-13s the fibre's edge %s, T T %s, filled along %d times T T: prime powers %s;  from the group: %s;  %s"
              % (run, st["n"], word, edge, tt, st["n"], prime_powers(divisors), prime_powers(mine), "the same" if ok else "NOT the same"))
    print("")
    print("runs: %d; the same first homology: %d" % (total, same))
    return 0 if same == total else 1


if __name__ == "__main__":
    sys.exit(main())
