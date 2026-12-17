# Bound repair by hand before running

The three-edge breadth check at 6e84b0d12 is too short for the
distinct siblings p={u}, q={e,u}, where u={e}. Indeed height
two can first be reached at step two. Step two then yields heights
(1,2) or (2,1). The third step either increases the top height
to three or leaves an entry of height one. Keep the depth-three
test and require absence there. Extend by one layer and require the
first appearance at four, via (e,e),(e,u),(u,p),(p,{p,e}),(q,p).
The fourth step uses inverse traversal with the optional link u.
This correction precedes the first run. All other bounds unchanged.
