# sm2 (fam1-v1-unset-05): written in from main's frontier/B1691_the_exponents_at_the_two_fixed_points/verification/the_exponents.py (lines 1 to 28 and def ev), unchanged but where marked "sm2:" (the rerun's guard refuses
# importlib, exec, compile, multiprocessing and changes to sys.path). Beside sm2_Q0118_exact_inline.py.
"""P-227, part 1 -- THE EXPONENTS AT THE TWO FIXED POINTS: for a Higgs whose direction in M is a covariant section of the
matter's representation rho_R (the tagged hypothesis H-cov; what fixes the direction is P-115), the leading exponents of
the record's mass ratios near the cusp (in |q|) and near omega (in |tau - omega|).  Mathematics only; no data.

The record's formulas (main's own arcs): the coupling Y(a) = a R^T + R a^T - (a.R) 1 with the theta triplet
R = (-th2^2, -th4^2, i th3^2)/(pi th2 th3 th4) (B1645); the massive pair's singular values s1 >= s2 with
s1 s2 = |R|^2 |a.a| and s1^2 + s2^2 = 2|R|^2|a|^2 + 2|a.conj R|^2 - |a.R|^2 (B1646 D3); the first generation's lift
L m1/m3 = |a.a||D||a.R|/(2 pi s1^2 s2) (B1654), so m1 = |D||a.R|/(2 pi L |R|^2); D's laws: D/(q_B|R|^2) -> 8 pi^2 Im tau
+ const at the cusp with q_B = e^{i pi tau} the nome (B1654's convention, its line q = exp(-pi y); here q = e^{2 pi i tau}), D vanishing linearly at omega (B1654); L of order one at both (B1667).  Here m3 = s1, m2 = s2.

Sections: rho_R's forms are a free module over M_*(SL2Z) on R (weight -1/2), DR, D^2R (Serre derivatives; checked
here by the Wronskian); at weight k = 2n - 1/2 a section is f0 R + f1 DR + f2 D^2R with f_j in M_{2n-2j}.
    python3 the_exponents.py      # writes the_exponents.json beside itself
"""
import json, math, pathlib, random
from fractions import Fraction as F
import mpmath as mp
from sm2_k_qseries import S, theta2, theta3, E2, E4, E6, serre

HERE = pathlib.Path(__file__).resolve().parent
mp.mp.dps = 40
out = {}

th2, th3, th4 = theta2(), theta3(1), theta3(-1)
di = (th2 * th3 * th4).inv()
R = [-(th2 * th2) * di, -(th4 * th4) * di, (th3 * th3) * S.c(0, 1) * di]
e2, e4, e6 = E2(), E4(), E6()
B = [R, [serre(c, F(-1, 2), e2) for c in R]]
# sm2: the rest of the file (its cells and prints) left out; ev follows


def ev(s, tau):
    x = mp.exp(2j * mp.pi * tau / 8)
    return mp.fsum(mp.mpc(mp.mpf(a.numerator) / a.denominator, mp.mpf(b.numerator) / b.denominator) * x ** kk for kk, (a, b) in s.d.items())
