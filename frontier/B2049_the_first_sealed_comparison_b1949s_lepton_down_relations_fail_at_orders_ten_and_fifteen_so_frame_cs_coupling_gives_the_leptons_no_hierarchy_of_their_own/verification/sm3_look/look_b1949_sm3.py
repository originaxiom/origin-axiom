"""sm3 (fam1-v1-unset-06): the look at B1949's relations (M23), by relays/THE_COMPARISON_RULE_B1949_2026-12-23.md as
written. Standard library only; run as python3 relays/look_b1949_sm3.py.

X = (m_e / m_mu) / (m_d / m_s). Data: the Particle Data Group's Review, 2026 edition, lepton and quark summary tables."""
from math import exp, log, sqrt

ME, DME = 0.51099895069, 0.00000000016          # MeV, lepton summary table
MMU, DMMU = 105.6583755, 0.0000023              # MeV, lepton summary table
LO, HI = 17.0, 22.0                             # m_s / m_d = 17-22, quark summary table: a range, no central value

lep = ME / MMU
dlep = sqrt((DME / ME) ** 2 + (DMMU / MMU) ** 2)
xlo, xhi = lep * LO, lep * HI
mid, gmid = lep * (LO + HI) / 2, lep * sqrt(LO * HI)
s = sqrt((log(HI / LO) / 2) ** 2 + dlep ** 2)    # half the printed range, on a logarithmic scale
w = exp(sqrt(log(2) ** 2 + s ** 2))              # the band's factor 2 with the data's uncertainty in quadrature
print("m_e/m_mu = %.9f (relative uncertainty %.1e)" % (lep, dlep))
print("X = %.4f to %.4f; arithmetic middle %.4f, geometric middle %.4f; half range in ln X %.3f" % (xlo, xhi, mid, gmid, s))
print("the band's factor: 2, and with the data's uncertainty in quadrature %.4f" % w)

# the most lenient reading: the widened band against the whole range of X (the uncertainty then counts twice)
def band(p, name):
    lo, hi = p / w, p * w
    ok = xhi >= lo and xlo <= hi
    print("%-32s X = %.4f, band %.4f to %.4f: %s (X's upper end is below the band by a factor %.2f; passing needs "
          "m_s/m_d >= %.1f)" % (name, p, lo, hi, "PASSES" if ok else "FAILS", lo / xhi, lo / lep))
    return ok

s10 = [band(1.5757, "order 10, reading S"), band(0.6346, "order 10, reading S-tilde")]
b = 8.1 / w                                      # the rule's threshold is 8.1 / 2 = 4.05; widened here, to be lenient
o15 = xhi >= b
print("order 15: X >= 8.1, threshold 4.05 (widened %.4f): %s (X's upper end is below it by a factor %.1f)"
      % (b, "PASSES" if o15 else "FAILS", b / xhi))
c5 = band(1.0, "order 5 (control, not counted)")
print("verdict: order 10 %s, order 15 %s; control order 5 %s"
      % ("PASSES" if any(s10) else "FAILS", "PASSES" if o15 else "FAILS", "PASSES" if c5 else "FAILS"))
