"""Prints the lines the answers rest on.  Everything is computed here again."""
import sys
sys.dont_write_bytecode = True
import core
import ab_small as ab
import c_five as c5
import d_roots as dr


def checks():
    """Pairs (line, holds)."""
    good = {N: ab.run_A(N)[1] for N in range(1, 12)}
    want = {N: [D for D in range(2, 2 * N + 5, 2) if ab.rule_A(N)(D)] for N in good}
    one = [N for N in good if len(good[N]) == 1]
    yield (f"A: T = 1, N = 1..11, D up to 2N+4, all states: exactly one D only for"
           f" N = {one}, D = {good.get(5)}; no D for N = {[N for N in good if not good[N]]}; odd N"
           f" have D = 4, 8, .. up to 2N-6; even N >= 4 have every D = 4, 8, .. tested",
           good == want and one == [5] and good[5] == [4])
    b = {N: [a for a in range(0, N + 1, 2)
             if core.stands([1] * a + [0] * (N - a), 2, 4)] for N in range(1, 12)}
    want = {N: [a for a in range(0, N + 1, 2) if ab.rule_B(N, a)] for N in b}
    one = [N for N in b if len(b[N]) == 1]
    yield (f"B: D = 4, N = 1..11, a = number of entries -1: {b}; exactly one T only for N = {one}",
           b == want and one == [5])
    c = {R: c5.run(R)[3] for R in (2, 4, 6, 8, 10, 12)}
    rk = c5.triple_rank()
    yield (f"C: N = 5, D = 4: only T = 1 stands for 2n = {list(c)}; rank of triples"
           f" against pairs = {rk} of 10, so the same for T of any order",
           rk == 10 and all(v == [(0,) * 5] for v in c.values()))
    d = {N: dr.summary(N, dr.by_states(N))[1] for N in (5, 13, 17)}
    d.update({N: dr.summary(N, dr.by_counting(N))[1] for N in (25, 29, 37, 53, 65, 85)})
    s = {N: ["+1" if y == 0 else "-1" if y == 2 * N else y for y in v] for N, v in d.items()}
    yield (f"D: T = cP, D = 4, every root c tried; c that stand: {s}",
           all(v == ([] if N in (5, 13) else ["+1" if N % 8 == 1 else "-1"])
               for N, v in s.items()))
    lk = {N: dr.link(N) for N in (25, 65, 85)}
    yield (f"D: roots c with 1 < order(c^2) < N fail at m = 1 since 4 S2 is not 0:"
           f" { {N: {q: a for q, (a, _) in r.items()} for N, r in lk.items()} }",
           all(a == b != 0 for r in lk.values() for a, b in r.values()))
    e = core.list_of_N(200)
    yield (f"E: t = 1..200 give {len(e)} different N; t with N = 5: {e[5]}",
           e[5] == [1, 4, 6])


def main():
    ok = True
    for line, holds in checks():
        ok &= holds
        print("DECISIVE:", line, "| holds:", holds)
    return ok


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
