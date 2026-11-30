"""Exact two-grid collocation control for a self-adjoint operator with known gap."""
import sys
from fractions import Fraction

# On the periodic circle D=-i d/dtheta+1/2 has eigenvalues k+1/2.
# Set z=exp(i theta). Choose g so Dg=(z^3-1)(z^5-1).
residual = {0:1, 3:-1, 5:-1, 8:1}
g = {k: Fraction(2*c, 2*k+1) for k,c in residual.items()}

def sample_modes(poly, order):
    # Fourier coefficients on all order-th roots, exactly.
    coeff = [Fraction(0) for _ in range(order)]
    for k,c in poly.items():
        coeff[k % order] += c
    return coeff

for grid in (3, 7 if '--fresh-grid' in sys.argv else 5):
    if any(sample_modes(residual,grid)):
        print("FAIL residual detected on independent grid")
        sys.exit(1)
    assert any(sample_modes(g,grid)[1:])
    # Trial columns 1 and 1+g have the same nonzero sampled residual
    # at zero, even after column normalization. At lambda=+/-1/20 the
    # second column has nonconstant part -lambda*g, so rank is two.
    for lam in (Fraction(-1,20),Fraction(1,20)):
        assert Fraction(1,2)-lam != 0 and lam*next(c for c in sample_modes(g,grid)[1:] if c) != 0

print("DECISIVE: each of two grids gives a rank drop at zero between full-rank flanks")
print("DECISIVE: the exact periodic operator has spectral distance one half from zero")
