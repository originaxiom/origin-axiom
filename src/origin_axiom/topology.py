"""
Mapping-torus torsion and the figure-eight selection sieve.

Locks claims P8 and P10 of ``CLAIMS.md``; provides verified data for P9.
"""

import sympy as sp

from .algebra import A


def torsion_order(n):
    """
    ``|det(A**n - I)|`` — the torsion order of ``H_1`` of the mapping torus of
    ``A**n`` (the finite part of ``coker(A**n - I)``).
    """
    return abs((A**n - sp.eye(2)).det())


def torsion_growth_rate(n):
    """``(1/n) * log|det(A**n - I)|`` — converges to ``log(phi**2)``."""
    return sp.log(torsion_order(n)) / n


def is_torsion_free_hyperbolic(trace):
    """
    Trace-3 sieve (claim C3 scope: once-punctured-torus bundles with SL(2,Z)
    monodromy ``B``). The mapping torus is hyperbolic and has torsion-free
    ``H_1`` iff::

        |2 - trace| == 1     (torsion-free: |det(B - I)| == 1)
        |trace|     >  2     (hyperbolic)

    Among integer traces only ``trace == 3`` satisfies both.
    """
    torsion_free = abs(2 - trace) == 1
    hyperbolic = abs(trace) > 2
    return torsion_free and hyperbolic


def unique_trace_three(trace_range=range(-20, 21)):
    """Return every integer trace in ``trace_range`` passing the sieve."""
    return [tr for tr in trace_range if is_torsion_free_hyperbolic(tr)]


# --- The five independent selection filters (claim P10) --------------------
# Documented here; only the trace-3 sieve is computational in this module.
# The others are literature results carried as named facts. "Independent" says too much (2026-12-27, P-757):
# the sister m003 has the same volume, is its own mirror image too and is made of the same two regular
# tetrahedra, so three of the four do not part the two. What does is m003's homology, with its Z/5.
SELECTION_FILTERS = (
    "trace-3 algebraic sieve (torsion-free + hyperbolic)",
    "minimum hyperbolic volume (Cao-Meyerhoff)",
    "amphichirality (mirror-symmetric)",
    "rank-2 categorifiability (Ostrik classification)",
    "Eisenstein triangulation (regular ideal tetrahedra)",
)


def gluing_equation_factorization():
    """The figure-eight gluing equation, factored exactly  (claim P12).

    The figure-eight's ideal-triangulation gluing equation ``z**2 (z-1)**2 = 1``
    factors exactly as ``(z**2 - z + 1)(z**2 - z - 1)`` -- an Eisenstein quadratic
    (discriminant -3) times a golden quadratic (discriminant 5). Pure polynomial
    algebra; no numerical approximation.

    Shape-parameter note (self-audit 2026-06-15, verify-don't-trust): this is the SAME
    edge equation SnapPy returns, written in a different ideal-tetrahedron shape. SnapPy's
    edge equation in the ``z`` shape (at w=z) is ``z**4 - z**2 + 2z - 1 =
    (z**2 - z + 1)(z**2 + z - 1)``; under the cross-ratio shape change ``z -> 1/z`` (equiv.
    ``(z-1)/z``) it maps exactly onto ``z**2 (z-1)**2 - 1`` here. The Eisenstein factor
    ``z**2 - z + 1`` (the complete structure ``z = e^{i pi/3}``) is identical in both; the
    golden disc-5 factor is ``z**2 - z - 1`` here / ``z**2 + z - 1`` in the ``z`` shape (the
    same variety). So both the equation AND its Eisenstein x golden factorization are genuine;
    an audit pass that flagged the golden factor as an "artifact" missed this shape ambiguity.

    Returns ``(z, lhs, eisenstein, golden)`` where ``lhs = z**2 (z-1)**2 - 1``.
    """
    z = sp.symbols("z")
    lhs = z**2 * (z - 1) ** 2 - 1
    eisenstein = z**2 - z + 1
    golden = z**2 - z - 1
    return z, lhs, eisenstein, golden
