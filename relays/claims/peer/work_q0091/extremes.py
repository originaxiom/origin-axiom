"""Fixed-vertex holonomy obstruction for the Weil-3 coupled six-move walk.

The six summands are unitary. At eigenvalue +6 or -6, equality in the
real-part norm bound forces each summand, in particular G_L and G_R,
to act on the state by the same sign. Hence G_R^* G_L fixes the state.
At a C=P_R^{-1}P_L fixed vertex its component must belong to
ker(I-rho(R)^*rho(L)). If that kernel vanishes, both generator equations
propagate vanishing from the vertex throughout its transitive orbit.
"""
import sys
from sympy import Matrix, eye, zeros


def blocks(entries):
    return Matrix.vstack(*(Matrix.hstack(*row) for row in entries))


def main():
    # Rational regular representation of Q(w), w^2+w+1=0. Conjugate
    # coefficients before embedding, since this basis is not orthonormal.
    unit = eye(2)
    w = Matrix([[0,-1],[1,-1]])
    phase = [unit, w, w*w]
    fourier = blocks([[phase[a*b%3] for b in range(3)] for a in range(3)])
    adjoint = blocks([[phase[-a*b%3] for b in range(3)] for a in range(3)])
    assert fourier*adjoint == 3*eye(6)
    shear = blocks([[phase[(2*a*a)%3] if a==b else zeros(2) for b in range(3)] for a in range(3)])
    if '--trivial-fibre' in sys.argv:
        shear = eye(6)
    # In R^* the scalar Fourier phases cancel, leaving 1/3.
    holonomy = fourier*shear*adjoint*shear/3
    delta = (eye(6)-holonomy).det()
    if delta == 0:
        print("FAIL a parallel value survives at the fixed vertex")
        return 1
    print("DECISIVE: field norm of det(I - R-star L) on the Weil-three fibre",delta)
    print("DECISIVE: neither extremal eigenvalue survives on any finite transitive Markoff orbit with a cyclic fixed vertex, coupled to this fibre")
    return 0


if __name__ == '__main__':
    sys.exit(main())
