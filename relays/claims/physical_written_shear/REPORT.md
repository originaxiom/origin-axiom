# A history on the shared records can set what a later fixed move reads

Producer proof for the owner's December 5 question. This is a statement about
the declared integer grammar. Main accc41a68, GENESIS §§2–3, supplies the two
unit shears, the legality of inverse moves (GM5b) and the based/unbased
distinction. B1600 supplies the earlier shared-register parity example.
The present readout works on the full integer records.

## Check that a difference of frame conventions cannot manufacture the result

In the marked pair of occurrences use X at the first and Y at the second, and
let T map the second frame into the first. The composite in the first frame
is X T Y T^-1. Under independent passive frame changes g,h the data become
gXg^-1, hYh^-1, gTh^-1, so the composite becomes its conjugate by g. Its
trace is unchanged. If one merely starts the second copy of LR at a different
letter, turning it into RL, and transports the connector with it, no contrast
is earned. The earlier traces 7 and 6 compare different *relative histories*,
or an inconsistent convention if the rebasing alone was intended.

An actual connector can be written by a word T=L^n. For X=Y=(a,b;c,d) in
SL(2,Z) and t=a+d,
    tr(X L^n X L^-n) = t² - 2 - n² c².
Indeed put N=L-I, N²=0. The linear terms cancel by cyclicity of trace; the
quadratic term is -n² tr((XN)²)=-n² c² since XN has rank one. Cayley-Hamilton
gives tr(X²)=t²-2. Thus the relative history can change a common-frame
invariant while both separately considered occurrences stay conjugate to X.
For X=LR the earlier LR/RL comparison takes T=L^-1, and gives 6 instead of
7 at the identity connector. The trace alone forgets the sign of n.

## A common reader that does not know the writer depth

A connector and its inverse in a trace formula might prompt an apparatus to
remember n. Here the actual updates after the writer are identical for all n:

1. Prepare any nonzero integer record fixed by L. This is v=m e1, m nonzero;
   there is no distinguished sign or primitive normalization.
2. Apply a declared common word X. Let the writer apply the inverse shear n
   times (for negative n use the opposite direction). The stored state is
   s=L^-n Xv. No additional coordinate stores n.
3. Apply the same X to s, giving r, then apply L. Read whether Lr=r.
   Equivalently ask whether r belongs to the original fixed sublattice.
   The strengthened integer-valued signal is the displacement Lr-r.

In components s=m(a-nc,c) and r= Xs. Hence
    Lr-r = c(t-nc) v.
The formula, with both sides carried by the same basis change, is intrinsic
to the marked protocol. For c nonzero the displacement distinguishes every
two distinct writer depths at fixed X and v. The yes/no output singles out
one depth if t/c is a legal integer depth; otherwise it never fires. If
nc=t then s=m(-d,c)=-X^-1 v, and r=-v. The c=0 case leaves every reading
fixed. The zero initial state also stays fixed and was explicitly excluded.
Geometrically the test finds when the sheared prepared line L^-n X Fix(L)
lands on the reader's line X^-1 Fix(L). This presentation exhibits the
joint placement that is measured. The input after the write has two
integer coordinates and the final reader uses only grammar moves.

For X=LR, v=(1,0), the writer's state is (2-n,1); the reader's state before
the final shear is (5-2n,3-n). At n=3 it is (-1,0), and at every other
integer n the last shear changes it. For the entire infinite family
X=L^k R (k>=1), c=1 and t=k+2, so the return occurs at k+2. LR and L²R
therefore give different thresholds. For a missed return even with positive
letters, X=LR³ has c=3, t=5. No integer n solves the condition.
These are returns of a record, with no family multiplicity interpretation.

## What is supplied

The fixed line is intrinsic once L is specified. The zero test needs neither
a prime, an absolute unit nor a chosen basis. Replacing the words, input
and output by common conjugates gives exactly the transported displacement.
The protocol still chooses a preparation, a shear role, a word X, and a
write/read ordering. The grammar permits histories of all the chosen lengths
and determines the response for each. It supplies no physical clock in this
argument and no mechanism that starts the reader at a particular depth.
No independent spatial subsystems or dynamical detector have been constructed.

## Checks and custody

The expectations, source and hashes were committed at 33f927f8f before
execution. The producer computed 32,130 integer cases on all 510 positive
words of lengths 1–8, writer depths -10 through 10, and three signed
input multiples. Each case also checked two explicit frame transports.
Omitting the writer exited 1 with no traceback. The finite check supports
the calculation; the claim over all SL(2,Z) follows from the algebra above.
No data or new physical input reduction. Independent review outstanding.
