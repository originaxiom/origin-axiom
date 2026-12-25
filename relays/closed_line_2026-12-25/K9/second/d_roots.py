"""Question D: T = c P, all N-th roots c, D = 4."""
import sys
sys.dont_write_bytecode = True
from math import comb
import core


def exps_of(groups, gamma, N):
    return sorted((gamma + a * N) % (4 * N) for a in range(4) for _ in range(groups[a]))


def by_states(N):
    """Every root c, on all 2^(N-1) states."""
    r = core.roots_of_minus_one(N)[0]
    g, det = core.blocks_from_P(N, r)
    out = {}
    for y in core.all_c(N, det):
        e = exps_of(g, y, N)
        st = core.states(e, 4 * N)
        ch = core.has_charged(st, N)
        z1 = core.form_is_zero(e, 4 * N, 1, st)
        z3 = core.form_is_zero(e, 4 * N, 3, st)
        out[y] = (ch, z1, z3)
    return out


def by_counting(N):
    """Every root c, by counting states per size and block."""
    r = core.roots_of_minus_one(N)[0]
    g, det = core.blocks_from_P(N, r)
    tabs = core.block_tables(g)
    out = {}
    for y in core.all_c(N, det):
        E = core.E_values(tabs, y, 4 * N)
        z1, z3 = core.cubic_ok(E)
        # charged with a hand: some even state other than the empty one (N odd)
        full = core.table(g)
        ch = any(full[s][e] and core.hand(s * y + N * e, 4 * N)
                 for s in range(2, N, 2) for e in range(4))
        out[y] = (ch, z1, z3)
    return out


def summary(N, res):
    byq = {}
    for y, v in res.items():
        byq.setdefault(core.zeta_order(y, N), set()).add(v)
    good = [y for y, (c, a, b) in res.items() if c and a and b]
    return byq, good


def walks(n, r, q):
    """n steps +1 or -1 from 0, never at q or -q, end at 2r - n."""
    pos = {0: 1}
    for _ in range(n):
        new = {}
        for p, v in pos.items():
            for s in (p - 1, p + 1):
                if abs(s) < q:
                    new[s] = new.get(s, 0) + v
        pos = new
    return pos.get(2 * r - n, 0)


def S2(n, q):
    return sum((-1) ** j * comb(n, j) for j in range(q - 1, n + 1, q))


def window(n, q):
    """r = -1 mod q with |2r - n| <= q."""
    return [r for r in range((n - q) // 2 - 1, (n + q) // 2 + 2)
            if (r + 1) % q == 0 and abs(2 * r - n) <= q]


def link(N):
    """3 E_0 - 2 E_1 - E_2 = 4 S2 for each 1 < q < N, both sides counted apart."""
    k = (N - 1) // 4
    g, det = core.blocks_from_P(N, core.roots_of_minus_one(N)[0])
    tabs = {A: core.table([g[a] - (a == A[0]) for a in range(4)])
            for A in ((0,), (1,), (2,))}
    res = {}
    for q in core.divisors(N)[1:-1]:
        y = [v for v in core.all_c(N, det) if core.zeta_order(v, N) == q][0]
        E = core.E_values(tabs, y, 4 * N)
        res[q] = (3 * E[(0,)] - 2 * E[(1,)] - E[(2,)], 4 * S2(k - 1, q))
    return res


def nonabelian_only(N):
    """c = (-1)^k, charges kept only where each block of P has sum of x = 0.
    One point per block is tried; returns the m = 1 and m = 3 values there."""
    k = (N - 1) // 4
    y = 0 if k % 2 == 0 else 2 * N
    if N == 5:
        x = [0, 1, -1, 0, 0]
    else:
        x = [1, 1, -2] + [0] * (N - 3)
    e = [(y + a * N) % (4 * N) for a in (2, 0, 1, 3) for _ in range(k + (a == 0))]
    st = core.states(e, 4 * N)
    w = [0]
    for v in x:
        w += [a + v for a in w]
    ch = any(w[m] for m, _ in st)
    return ch, core.power_sum(st, x, 1), core.power_sum(st, x, 3)


def main(nstate=17, ncount=149, nq1=1000):
    ok = True
    lst = core.list_of_N(200)
    Ns = sorted(N for N in lst if N > 1)
    print("D. T = cP.  v = (charged hand, m=1 zero, m=3 zero), D = 4.")
    print("Blocks of P (values 1, i, -1, -i) from cycles and again from traces:")
    small = [N for N in Ns if N <= nq1]
    allr = 0
    for N in small:
        k = (N - 1) // 4
        for r in core.roots_of_minus_one(N):
            g, det = core.blocks_from_P(N, r)
            ok &= g == [k + 1, k, k, k] and det == (-1) ** k
            allr += 1
    print(f"  N up to {nq1} in the list: {len(small)} N, {allr} pairs (N, r):"
          f" always k+1, k, k, k with N = 4k+1 and det = (-1)^k: {ok}")
    print("Route 1, all states, every root c:")
    for N in [N for N in Ns if N <= nstate]:
        res = by_states(N)
        same = res == by_counting(N)
        byq, good = summary(N, res)
        ok &= same and len(good) == (1 if N >= 17 else 0)
        print(f"  N={N:2d} roots c: {len(res)}  by order q of c^2:"
              f" { {q: sorted(v) for q, v in sorted(byq.items())} }"
              f"  c that stand: {['+1' if y == 0 else '-1' if y == 2 * N else y for y in good]}"
              f"  counting route same: {same}")
    print("Route 2, counting, every root c:")
    for N in [N for N in Ns if nstate < N <= ncount]:
        res = by_counting(N)
        byq, good = summary(N, res)
        k = (N - 1) // 4
        ok &= good == [0 if k % 2 == 0 else 2 * N]
        ok &= all(len(v) == 1 for v in byq.values())
        print(f"  N={N:3d} by order q of c^2: { {q: sorted(v)[0] for q, v in sorted(byq.items())} }"
              f"  c that stand: {['+1' if y == 0 else '-1' for y in good]}")
    print("Route 2, only c = (-1)^k:")
    done, bad = 0, []
    for N in small:
        k = (N - 1) // 4
        E = core.E_values(core.block_tables([k + 1, k, k, k], 2), 0, 4)
        done += 1
        if core.cubic_ok(E) != (True, True):
            bad.append(N)
    ok &= bad == [5, 13]
    print(f"  {done} N up to {nq1}: fails only for N = {bad}")
    print("The number S2 that kills 1 < q < N (RESULT.md, D, step 4):")
    pairs, zero, sign, wk = 0, 0, True, True
    for N in [N for N in Ns if N <= 5100]:
        n = (N - 5) // 4
        for q in core.divisors(N)[1:-1]:
            v = S2(n, q)
            w = window(n, q)
            pairs += 1
            zero += v == 0
            sign &= n >= q and len(w) == 1 and (v > 0) == (w[0] % 2 == 0)
            if n <= 400:
                wk &= abs(v) == walks(n, w[0], q)
    ok &= zero == 0 and sign and wk
    print(f"  pairs (N, q) with N up to 5100: {pairs}, S2 = 0 in {zero};"
          f" sign as proved: {sign}; equals the walk count for n up to 400: {wk}")
    lk = {N: link(N) for N in (25, 65, 85, 125, 145)}
    for N, r in lk.items():
        same = all(a == b != 0 for a, b in r.values())
        ok &= same
        print(f"  N={N}: 3E_0 - 2E_1 - E_2 = 4 S2, by q:"
              f" { {q: a for q, (a, b) in r.items()} }  same both ways: {same}")
    # the leading forms for N = 5, 13 at one point
    for N, m, f in ((5, 1, -4), (13, 3, -384)):
        k = (N - 1) // 4
        y = core.all_c(N, (-1) ** k)
        y = [v for v in y if core.zeta_order(v, N) == 1][0]
        e = [(y + a * N) % (4 * N) for a in (2, 0, 1, 3)
             for _ in range(k + (a == 0))]
        x = [j * j + 1 for j in range(N - 1)]
        x.append(-sum(x))
        p = 1
        for v in x[:k]:
            p *= v
        val = core.power_sum(core.states(e, 4 * N), x, m)
        ok &= val == f * p
        print(f"  N={N} c=-1: the m={m} form is {f} times the product of the"
              f" {k} x_j in the block of -1 of P, at a point: {val == f * p}")
    print("Still weaker reading: only the parts of the commuting group with no U(1)")
    print("(sum of x = 0 in every block), c = (-1)^k, (charged hand, m=1, m=3) at a point:")
    w5, w13 = nonabelian_only(5), nonabelian_only(13)
    ok &= w5 == (True, 0, 0) and w13 == (True, 0, 768)
    print(f"  N=5: {w5} (one free charge, so one point decides)   N=13: {w13}")
    print("all as proved:", ok)
    return ok


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
