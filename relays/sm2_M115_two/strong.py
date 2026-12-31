#!/usr/bin/env python3
"""M115 (2): the strength of a force in 4 + d directions, counted for the WHOLE force of five letters. No measured number. python3 strong.py
One loop from a field with c real components and spin: the force's own D parts less two ghosts give (D - 2)/6 for moving and - 4 for their spin, together (D - 26)/6 for each C; a spinor of four components gives 4/3 for each T.
a = g g/(16 pi pi); N waves of one kind below the height m, N as m^d; 1/a = 1/a0 - (2/d) b N; pull = C a N/(1 + d/2), C half the pull of the table (three letters, no colour: 4/3; five letters, ten with ten to a five: 12/5; ten with ten-bar to nothing: 18/5)."""
import math, itertools
D, d = 7, 3
def b(C, T, kinds): return C*(D - 26)/6 + 4/3*T*kinds
need = ((D-2)/(8*(D-1)), D*(D-2)/(32*(D-1)))
print(f"needed (main's two): {need[0]:.3f}, {need[1]:.3f}")
print("\nhow the strength goes by itself (below nothing: it finds a place of rest; above: it runs away)")
for n, spin, what in ((1,1,"one family, no own spin"), (3,1,"three, no own spin"), (1,2,"one, own spin beside"), (2,2,"two, own spin beside"), (3,2,"three, own spin beside (the page)")):
    c, f = b(3, 2, 2*spin*n), b(5, 2, 2*spin*n)                  # four quark fields a family are T = 2 for colour; ten and five-bar are T = 3/2 + 1/2 = 2
    lim = lambda B, C: f"most {C/(-(1+2/d)*B):.3f}" if B < 0 else "no most"
    print(f"   {what:36s} colour alone {c:+6.2f} ({lim(c,4/3)})   all 24 {f:+6.2f} (ten-ten: {lim(f,12/5)}; ten-tenbar: {lim(f,18/5)})")
B = b(5, 2, 12); print("\nthree families with own spin, all 24: where does the pull pass, and how far is that from where the reckoning ends by itself?")
for C, what in ((18/5, "ten with ten-bar (neutral)"), (12/5, "ten with ten (what gives weight)")):
    for k in need:
        x = k*(1 + d/2)/C                                         # a N where it passes; 1/x = 1/(a0 N) - (2/d) B
        inv = 1/x + 2/d*B; frac = 2/d*B/inv                       # N over the N at which the strength is without end
        print(f"   {what:34s} needed {k:.3f}: at {frac**(1/d):.2f} of that height; the running has made the force {1/(1-frac):.1f} times what it would be without")
print("\nwaves of one kind below the passing, by the strength at the beginning")
for a0 in (1e-3, 1/300, 1e-2): print(f"   a0 = {a0:.4f}: neutral {1/(a0*(1/(need[1]*2.5/3.6)+2/3*B)):.1f},  ten with ten {1/(a0*(1/(need[1]*2.5/2.4)+2/3*B)):.1f};  height in the first wave's measure goes as the third root")
# may a ten pair with itself to a five by a plain term in seven directions?  C with C G C^-1 = +- G^T; the five in ten x ten is even under change of places
def kron(A, B): return [[x*y for x in r for y in s] for r in A for s in B]
def mul(A, B): return [[sum(a*b for a, b in zip(r, c)) for c in zip(*B)] for r in A]
I=[[1,0],[0,1]]; X=[[0,1],[1,0]]; Y=[[0,-1j],[1j,0]]; Z=[[1,0],[0,-1]]
k3 = lambda a,b_,c: kron(kron(a,b_),c); G = [k3(X,I,I),k3(Y,I,I),k3(Z,X,I),k3(Z,Y,I),k3(Z,Z,X),k3(Z,Z,Y),k3(Z,Z,Z)]
T = lambda M: [list(r) for r in zip(*M)]; print("\na plain pair of one field with itself in seven directions:")
for ps in itertools.product((I,X,Y,Z), repeat=3):
    C = k3(*ps)
    for s in (1,-1):
        if all(max(abs(x - s*y) for r, q in zip(mul(C, g), mul(T(g), C)) for x, y in zip(r, q)) < 1e-9 for g in G):
            sym = all(abs(x-y) < 1e-9 for r, q in zip(C, T(C)) for x, y in zip(r, q)); print("   the one that all seven turnings leave alone is", "even" if sym else "odd", "under change of places; own spin's is odd")
