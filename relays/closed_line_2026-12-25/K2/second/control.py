"""K2, second computation: the control (standard library only).

One error is planted: the axis of the run LF is taken to be 3 in the place of its least axis 2, that is, the relator
T^4 = 1 of Gamma(LF, 2) is replaced by T^6 = 1.  The certificate that a a and b b generate a free abelian group of
rank 2 is then checked exactly as decisive.py checks it.  With the planted error the certificate must not hold: the
product of the listed conjugates of relators no longer reduces to the commutator, and the matrix of T no longer has
the order the relator asks for.

Exit status 1, with no traceback, when the planted error is caught (the expected outcome).  Exit status 0 if the
check passes in spite of the planted error, or if the check fails already with nothing planted; then the control has
not done its work.
"""
import pathlib
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decisive                                                                               # noqa: E402

if __name__ == "__main__":
    certificates = decisive.read_certificates()
    clean, _ = decisive.rank_two("LF", certificates)
    planted, _ = decisive.rank_two("LF", certificates, axis=3)
    print("CONTROL: nothing planted: the certificate for Gamma(LF, 2) %s" % ("holds" if clean else "FAILS"))
    print("CONTROL: planted, the axis of LF set to 3 in the place of 2: the certificate %s" % ("holds" if planted else "fails"))
    if clean and not planted:
        print("CONTROL: the planted error is caught; exit status 1")
        sys.exit(1)
    print("CONTROL: the planted error is NOT caught; exit status 0")
    sys.exit(0)
