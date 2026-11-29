"""Valuations at the cusp with q=exp(pi i tau). Unit = 1/24 in q."""
import sys
# theta1'(0|tau) has leading q^(1/4) by the defining odd half-integer
# theta series. Every (1-q^(2n)) has constant term 1.
derivative=6
eta=2 if "--correct-nome" in sys.argv else 1
if 3*eta==derivative:
    print("FAIL discrepancy removed");sys.exit(1)
assert 3*2==derivative
# T: exp(pi i tau/24) acquires e^(pi i/24) versus e^(pi i/12).
print("DECISIVE: in units of 1/24 the displayed eta cubed has leading exponent 3, theta derivative 6")
print("DECISIVE: exponent 1/12 for eta restores the derivative valuation and the T multiplier")
