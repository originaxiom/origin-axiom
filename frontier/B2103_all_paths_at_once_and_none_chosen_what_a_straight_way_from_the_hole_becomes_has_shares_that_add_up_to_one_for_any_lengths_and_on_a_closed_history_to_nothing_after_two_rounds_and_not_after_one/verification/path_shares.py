"""All paths together, none chosen.  Give the two records any lengths, the loop round both closed to a point, the hole.  Set out from the hole, straight ahead, no direction preferred.
Nearly always the path crosses its own track, and the loop that it has then drawn is one that histories write. How large is the share of the directions that end in each, and what do the shares add up to?
Known: McShane 1991, for every such surface.  Made again here from the geometry.   python3 path_shares.py"""
import math
import numpy as np
def torus(x, y):
    """two motions of the half plane with traces x and y and a loop round both that is a shift: x^2 + y^2 + z^2 = xyz, z the smaller root (Jorgensen's form)"""
    z = (x*y - math.sqrt(x*x*y*y - 4*(x*x + y*y)))/2; return np.array([[x - y/z, x/z**2], [x, y/z]]), np.array([[y - x/z, -y/z**2], [-y, x/z]]), z
def inv(M): return np.array([[M[1, 1], -M[0, 1]], [-M[1, 0], M[0, 0]]])/(M[0, 0]*M[1, 1] - M[0, 1]*M[1, 0])
def length(M): return 2*math.acosh(abs(M[0, 0] + M[1, 1])/2)
def share(M): return 2/(1 + math.exp(length(M)))
def ends(M):
    """the two ends of the line along which M moves"""
    a, b, c, d = M.flatten(); s = math.sqrt((a + d)**2 - 4); return sorted(((a - d - s)/(2*c), (a - d + s)/(2*c)))
def all_paths(A, B, longest=22.0):
    """every path once, as (steps along a, steps along b): u, with a partner v so that the loop round u and v is the loop round a and b"""
    out = {}
    for u0, v0, h0, k0 in ((A, B, (1, 0), (0, 1)), (A @ B @ inv(A), inv(A), (0, 1), (-1, 0))):
        todo = [(u0, v0, h0, k0)]
        while todo:
            u, v, h, k = todo.pop(); out.setdefault(max(h, (-h[0], -h[1])), (u, v)); m = (h[0] + k[0], h[1] + k[1])
            for nu, nv, nh, nk in ((u @ v, v, m, k), (u, v @ u, h, m)):
                if length(nu) <= longest and length(nv) <= longest: todo.append((nu, nv, nh, nk))
    return out
def gaps(u, v, W):
    """the directions that are caught before they cross the path u: between the ends of the two lines of u that are nearest to the hole"""
    (lo1, hi1), (lo2, hi2) = ends(u), ends(v @ inv(u) @ inv(v)); k = math.floor((lo2 - hi1)/W); return (hi1, lo2 - k*W), (hi2 - k*W, lo1 + W)
def surface(x, y):
    A, B, z = torus(x, y); P = A @ B @ inv(A) @ inv(B); assert abs(abs(P[0, 0] + P[1, 1]) - 2) < 1e-9 and abs(P[1, 0]) < 1e-9; return A, B, z, abs(P[0, 1]/P[0, 0])
def main():
    for x, y in ((3.0, 3.0), (3.2, 4.1), (2.7, 6.0)):
        A, B, z, W = surface(x, y); H = all_paths(A, B); worst = max(abs(sum(b - a for a, b in gaps(u, v, W))/W - share(u)) for u, v in H.values()); S = sorted(((share(u), h) for h, (u, v) in H.items()), reverse=True)
        print('lengths of a, b and both: %s ; paths %d ; their shares add up to %.7f ; share and part of the directions agree to 1e-6: %s ; the largest: %s' % (', '.join('%.3f' % (2*math.acosh(t/2)) for t in (x, y, z)), len(H), sum(s for s, _ in S), worst < 1e-6, ', '.join('%s %.4f' % (h, s) for s, h in S[:4])))
    A, B, z, W = surface(3.0, 3.0); three = sum(share(all_paths(A, B)[h][0]) for h in ((1, 0), (0, 1), (1, 1))); print('all three alike: the three have %.10f together, 3 - sqrt 5 = %.10f' % (three, 3 - math.sqrt(5)))
if __name__ == '__main__': main()
