"""Questions A and B on the states themselves, all exact whole numbers."""
import sys
sys.dont_write_bytecode = True
from math import factorial
import core

NA, NB = 12, 12


def rule_A(N):
    """The pattern proved in RESULT.md, as a test on D."""
    if N <= 3:
        return lambda D: False
    if N % 2 == 0:
        return lambda D: D % 4 == 0
    return lambda D: D % 4 == 0 and D <= 2 * N - 6


def rule_B(N, a):
    if N <= 3:
        return False
    return N % 2 == 0 or a <= N - 5


def run_A(N):
    """List of standing D among 2, 4, .., 2N+4 (powers up to N+3)."""
    exps, st = [0] * N, core.states([0] * N, 2)
    zero = [core.form_is_zero(exps, 2, m, st) for m in range(N + 4)]
    ch = core.has_charged(st, N)
    Ds = list(range(2, 2 * N + 5, 2))
    return Ds, [D for D in Ds if ch and all(zero[m] for m in core.degrees(D))], zero


def main():
    print("A. T = 1.  Every even state, every power m = 0..N+3, whole numbers.")
    ok = True
    for N in range(1, NA + 1):
        Ds, good, zero = run_A(N)
        rule = [D for D in Ds if rule_A(N)(D)]
        ok &= good == rule
        print(f"  N={N:2d} D tested 2..{Ds[-1]:2d}  stands: {good}"
              f"  powers m that are not zero: {[m for m, z in enumerate(zero) if not z]}"
              f"  same as rule: {good == rule}")
    print("  First odd power for odd N: value at one point against -(N!/2) x_1..x_N")
    for N in (3, 5, 7, 9, 11):
        x = list(range(1, N)) + [-N * (N - 1) // 2]
        p = 1
        for v in x:
            p *= v
        val = core.power_sum(core.states([0] * N, 2), x, N)
        same = val == -factorial(N) // 2 * p
        ok &= same
        print(f"  N={N:2d} equal: {same}")
    print("B. D = 4, T T = 1, a = number of entries -1 (even).")
    for N in range(1, NB + 1):
        aa = list(range(0, N + 1, 2))
        good = [a for a in aa if core.stands([1] * a + [0] * (N - a), 2, 4)]
        rule = [a for a in aa if rule_B(N, a)]
        ok &= good == rule
        print(f"  N={N:2d} a tested {aa}  stands: {good}  count: {len(good)}"
              f"  same as rule: {good == rule}")
    print("all rows same as the rules:", ok)
    return ok


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
