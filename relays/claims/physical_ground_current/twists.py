"""Two analytic inequalities for the full twist torus. Integers and rationals only."""
from fractions import Fraction as Q
import sys


def require(ok, msg):
    if not ok:
        sys.exit("FAIL: " + msg)


def errors(omit_rotation):
    # m positive, n both signs. Upper bound absolute geometric error
    # away from (1,0), and spectator error away from the entire axis.
    size, scale = 1024, 10**12
    g = j = 0
    require((Q(2)+Q(237, 1000))**2 > 5, "tangent upper bound")
    for m in range(1, size+1):
        factor = (0, 1000, 237, 237, 1000)[m % 5]
        for n in range(size+1):
            norm = (m*m-8*n*n) % 5
            weight = (64, 1, 4, 4, 1)[norm]
            den = (m*m+12*n*n)**2
            num = scale*(2 if n else 1)*m*weight
            if (m, n) != (1, 0):
                g += (num*factor+1000*den-1)//(1000*den)
            if n:
                j += (num+den-1)//den
    # Unweighted tail <1/N for N>=2. The geometric character vanishes
    # on the identity classes after the direction derivative.
    eg = Q(g, scale)+Q(4, size)
    ej = Q(j, scale)+Q(4, size)+Q(60, 125*(size//5))
    print(f"DECISIVE: geometric error <= {eg}, spectator off-axis error <= {ej}")
    require(eg < (0 if omit_rotation else Q(1, 2)), "geometric first harmonic unavailable")
    return ej


def cubic_bound(omit_axis):
    # Bernstein convex hull on entire intervals, not samples.
    def p(x):
        return x*(1-x)*(2-x)/12
    def dp(x):
        return (2-6*x+3*x*x)/12
    intervals = [(Q(1, 3), Q(2, 5), 0)]
    intervals.extend((Q(i, 50), Q(i+1, 50), 1) for i in range(20, 30))
    intervals.append((Q(3, 5), Q(2, 3), 1))
    prev = Q(1, 3)
    controls = []
    for a, b, k in intervals:
        require(a == prev and a < b and 0 <= 5*a-2*k < 5*b-2*k <= 2, "piece coverage")
        def f(x):
            return p(x)-Q(13, 25)*p(5*x-2*k)
        def df(x):
            return dp(x)-Q(13, 5)*dp(5*x-2*k)
        step = (b-a)/3
        controls.extend((f(a), f(a)+step*df(a), f(b)-step*df(b), f(b)))
        prev = b
    require(prev == Q(2, 3) and min(controls) > 0, "cubic envelope")
    lower = (0 if omit_axis else Q(223, 71)**3)*min(controls)
    print(f"DECISIVE: {len(controls)} Bernstein coefficients, whole axis lower bound {lower}")
    return lower


if __name__ == "__main__":
    require(sys.argv[1:] in ([], ["--omit-axis"], ["--omit-rotation"]), "arguments")
    error = errors(bool("--omit-rotation" in sys.argv))
    lower = cubic_bound("--omit-axis" in sys.argv)
    require(lower > error, "spectator lower bound does not clear the off-axis error")
    print("DECISIVE: if the geometric test vanishes, the spectator test cannot vanish")
