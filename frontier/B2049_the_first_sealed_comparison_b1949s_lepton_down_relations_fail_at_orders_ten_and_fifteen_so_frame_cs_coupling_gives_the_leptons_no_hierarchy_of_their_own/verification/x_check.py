# B2049's second computation (main): X = (m_e/m_mu)/(m_d/m_s) and each relation's verdict, by the rule sealed in S307q
# (relays/THE_COMPARISON_RULE_B1949_2026-12-23.md), from the numbers as the Particle Data Group's 2026 Review prints them
# (Int. J. Mod. Phys. A 41, 2630011 (2026); the lepton and quark summary tables, read by sm3 and quoted in its look).
import math
M_E, M_MU = 0.51099895069, 105.6583755           # MeV, the lepton summary table
MS_MD_LO, MS_MD_HI = 17.0, 22.0                   # m_s/m_d, the quark summary table: printed as a range, no central value
r = M_E / M_MU
x_lo, x_hi = r * MS_MD_LO, r * MS_MD_HI             # X = (m_e/m_mu) * (m_s/m_d)
sigma = 0.5 * math.log(MS_MD_HI / MS_MD_LO)         # half the range's width on a logarithmic scale
band = math.exp(math.sqrt(math.log(2.0) ** 2 + sigma ** 2))   # the rule's factor 2, the data's uncertainty in quadrature
print('m_e/m_mu = %.9f' % r)
print('X from %.4f to %.4f (geometric middle %.4f); band factor %.4f (sigma %.4f)' % (x_lo, x_hi, math.sqrt(x_lo * x_hi), band, sigma))
PRED = [('order 10, reading S', 1.575687, False), ('order 10, reading S-tilde', 0.634644, False), ('order 15', 8.1, True), ('order 5 (control, not counted)', 1.0, False)]
for name, p, bound in PRED:
    lo = p / band; hi = math.inf if bound else p * band
    passes = (x_hi >= lo) and (x_lo <= hi)
    gap = lo / x_hi if x_hi < lo else (x_lo / hi if x_lo > hi else 1.0)
    print('%-32s prediction %s%-8.4f band %.3f to %s  %s%s' % (name, '>= ' if bound else '', p, lo, 'inf' if bound else '%.3f' % hi,
          'PASSES' if passes else 'FAILS', '' if passes else ' (by a factor %.1f beyond the band)' % gap))
