# Census correction · before second run

Initial script 5f1895561, initial failure 8607ca6e7. Keep that script
and receipt. All per-input comparisons had passed before the joint
census stopped. The first diagnostic did not print the actual total.
The following are deductions before rerun. Keep the original depths,
gain bins and hypotheses.

For fixed endpoint y, ordinary and crossed output sets are cosets.
The correct key at equal height is the set of direct members of x
outside A(y). The first count treated x's parent as the only outside
link. At depth three there are eight possible parents of x. The
one shared parent gives the ordinary set. Three others with the
same preceding vertex give one set each. Four with a different
preceding vertex give two sets each, since x may also include that
vertex directly. So 12 distinct cosets rather than 8 at each y,
each of size 16. Different y are recoverable as highest members.
Expect 64*12*16=12288 at depth three. Check the cosets against the
literal union. This is a second counting method on the same records.

Also caught by hand before getting past the census, the unreached
coverage assertion charged the branching number of the parent rather
than of each endpoint. It must count 2*4^2 + 56*8^2=3616 ordered
results. Repeating the first 32 with 8^2 options gives 2048.
No change to the challenge or negative control. Run contact_v2.py
with and without --erase, preserve the new receipt separately.
