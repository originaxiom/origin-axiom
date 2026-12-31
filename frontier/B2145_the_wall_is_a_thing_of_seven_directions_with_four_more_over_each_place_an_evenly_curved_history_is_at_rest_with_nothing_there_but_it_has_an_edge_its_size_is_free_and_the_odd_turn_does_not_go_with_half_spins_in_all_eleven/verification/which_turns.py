"""P-1004, a first look by hand and number: which turns of (three of the history) + (four over a place) keep the shape, and how many directions do they take to their opposite?
A turn acts on the three by R (det +1 or -1) and on the four by y -> a y b, a and b unit quaternions, a the double of R or of -R.  It keeps the measure always.  Count the directions with the value -1, for turns that done twice are nothing on the seven."""
import itertools, numpy as np
def q(a, b): return np.array([a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3], a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2], a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1], a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0]])
E = np.eye(4); con = lambda a: a * np.array([1, -1, -1, -1]); R = lambda a: np.array([q(q(a, E[i]), con(a))[1:] for i in (1, 2, 3)]).T; F = lambda a, b: np.array([q(q(a, E[i]), b) for i in range(4)]).T
rs = np.random.default_rng(0); u = lambda: (lambda v: np.concatenate([[0], v / np.linalg.norm(v)]))(rs.normal(size=3))
seen = {}
for a, an in ((E[0], 'nothing'), (u(), 'half a round')):
    for b, bn in ((E[0], 'nothing'), (-E[0], 'all four over'), (u(), 'half a round')):
        for s in (1, -1):
            A, B = s * R(a), F(a, b); two = np.allclose(A @ A, np.eye(3)) and np.allclose(B @ B, np.eye(4)); m3, m4 = [int(round(sum(np.linalg.eigvals(X).real < -.5))) for X in (A, B)]
            print('the three: %-13s %-8s| the four: %-13s| done twice nothing on the seven: %-5s| turned over: %d of the three, %d of the four, %d in all' % (an, 'and over' if s < 0 else '', bn, two, m3, m4, m3 + m4) + (' <- alone points on the history, and one, four or five in all' if two and m3 == 3 and (m3 + m4) in (1, 4, 5) else ''))
