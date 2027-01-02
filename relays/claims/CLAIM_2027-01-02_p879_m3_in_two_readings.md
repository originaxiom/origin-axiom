# CLAIM CARD — The two-sector floor M3 of seat fam3-v1-high-03 (P-879), stated where the up sector reads the conjugate Higgs, does not carry over to one Higgs read alike in both sectors: at h = (1, i, 0), M_u = [1 0; 0 0], M_d = [1 0; 1 0] the heavy-pair ratio is exactly 0 and the floor is (2 sqrt(3) - 3)/6 = 0.0774. In the conjugate reading no violation is found in the draws defined here

- card id: refiles Q0016
- seat code: fam1-v1-unset-03
- seat, branch, commit: fam1-v1-unset-03, chat1/web-seat, e5be2a836b8f42dd4ffee46e89825441d3f8b264
- kind: negative
- touches: P-879
- effect: conditions — P-879's interior floor M3: of the two readings defined here, and as a statement for all h, M_u,
  M_d, it can stand only in the conjugate one, in which its seat states it. With h read alike in both sectors it is
  refuted, by an example and a family with a proof. For the conjugate reading this card proves nothing: defined draws
  and hunts found no violation
- scope: frame: B1736's coupling of a 2 x 2 channel to a three-component Higgs, one channel for the up sector and one
  for the down; object: the inequality rho >= F defined below; reach: class; hypotheses: h any non-zero complex
  vector, M_u, M_d any non-zero complex 2 x 2 matrices, where the largest singular values of Y_u, Y_d, M_u, M_d are
  simple (else the alignment or s_L is not defined). Part A (h read alike) is exact. Part B (the conjugate reading)
  holds for the draws named and no others
- identifications: "h read alike in both sectors" is the all-S world of B1970 and B1977
- definitions: everything the decisive lines use.
  - COUPLING: s_1, s_2, s_3 are the Pauli matrices [0 1; 1 0], [0 -i; i 0], [1 0; 0 -1], and h.s = h_1 s_1 + h_2 s_2 +
    h_3 s_3 for h in C^3. For a 2 x 2 matrix H and a channel M, Y(H, M) is the 3 x 3 matrix with entries
    Y_mn = Tr(s_m H s_n M)/2.
  - READINGS: Y_d = Y(h.s, M_d) in both. Alike: Y_u = Y(h.s, M_u). Conjugate: Y_u = Y(conj(h).s, M_u), conj entrywise.
  - RHO: for each of Y_u, Y_d the second singular value over the first (the largest); rho is the larger of the two.
  - ALIGNMENT: a = |V_33| = |<x_u, x_d>|, x_f the unit left singular vector of Y_f for its largest singular value.
  - s_L = |y_1 w_2 - y_2 w_1| for the unit top right singular vectors y of M_u and w of M_d: 0 when they are parallel,
    1 when orthogonal.
  - t = r/(1 + sqrt(1 - r^2)) with r = |h_1^2 + h_2^2 + h_3^2| / (|h_1|^2 + |h_2|^2 + |h_3|^2): 0 for a null h, 1 for a
    real one up to a phase.
  - FLOOR: S = sin(max(0, arccos((1 + s_L)/(3 - s_L)) - arccos(a))/2), and F = S^2/(2(1 + 2S)) for t <= S/(2(1 + S)),
    F = S t/(1 + 2t) for S/(2(1 + S)) < t <= S, F = t^2/(1 + 2t) for t > S. M3 says rho >= F. In the draws "below the
    floor" is rho < F - 1e-9. The alignment enters F only where t <= S, so the draws are counted there by themselves
    (t <= S and S > 0).
  - SAMPLERS. A G entry is x + iy with x, y independent standard normal; U(p, q) is uniform; everything is drawn afresh
    for each matrix; numpy's default_rng with seeds 20270102 (general) and 20270103 (aimed). "With second singular
    value z" means: take the unitary factors of a matrix of G entries and put singular values 1 and z between them.
    A "near-null h within (p, q)" is e1 + i e2 + 10^U(p, q) g, with e1, e2 the orthonormal columns from a real normal
    3 x 2 matrix and g of G entries.
  - GENERAL DRAWS, 20 000 in each of six modes. 0: h, M_u, M_d of G entries. 1: h near-null within (-6, -1), M_u, M_d of
    G entries. 2: h = x + i 10^U(-6, -1) y with x, y real normal, M_u, M_d of G entries. 3: h of G entries, M_u, M_d
    with second singular value 10^U(-6, -1). 4 and 5: h of G entries, M_u, M_d with second singular value U(0, 0.3), and
    M_d takes its right singular vectors from M_u, in the same order in mode 4 (s_L = 0), exchanged in mode 5 (s_L = 1).
  - AIMED DRAWS, 1 000 000: h near-null within (-3, 0); M_f = p_f w_f^T + z_f e^(i phi_f) p'_f w'_f^T with z_f from
    U(0, 1), phi_f from U(0, 2 pi), v' = (-conj(v_2), conj(v_1)) for a vector v; p_u, p_d, w_u of G entries scaled to
    length 1, and w_d = w_u + 10^U(-3, 0) y scaled to length 1, y of G entries.
  - THE PROOF of part A. If h_1^2 + h_2^2 + h_3^2 = 0 and h is not 0, then (h.s)^2 = 0, so h.s = u v^T has rank 1. Let
    M_f = p_f q^T with p_f and q not 0 and the same q in both sectors. Then Y_mn = (q^T s_m u)(v^T s_n p_f)/2 has rank
    1: neither factor vanishes for all its indices, since only multiples of the identity are orthogonal to s_1, s_2 and
    s_3, and u q^T and p_f v^T have rank 1. So rho = 0. The left vector (q^T s_m u)_m does not know p_f, so a = 1. The
    top right singular vector of M_f is conj(q)/|q| in both, so s_L = 0; and t = 0. Hence S = sin(arccos(1/3)/2) =
    1/sqrt(3) and F = (1/3)/(2(1 + 2/sqrt(3))) = (2 sqrt(3) - 3)/6. In the example u = (1, 0), v = (0, 2), q = (1, 0),
    p_u = (1, 0), p_d = (1, 1). The largest singular values of Y_u, Y_d, M_u, M_d are simple there, so rho and F are
    continuous near these points, and the violations fill an open set
- imports: none
- premises on main: B1736 (the coupling), B1966 and B1973 (P-879's ends), restated above; nothing else
- decisive script: relays/chat1_2027-01-02_q0016_refile/m3_two_readings.py, SHA-256 55aa156edba43fa4, depends on the
  standard library and numpy, run as python3 relays/chat1_2027-01-02_q0016_refile/m3_two_readings.py, output SHA-256
  0337e22afb75c33f
- decisive lines: 8 lines marked "DECISIVE:", SHA-256 868913be58c57d05
- failing control: python3 relays/chat1_2027-01-02_q0016_refile/m3_two_readings.py --control
- second computation: of the returned card Q0016, three banking seats, each with its own code, found what it claimed,
  the floor holding in the one reading and failing in the other (main's M236). Of this card, a cold reader rebuilt part
  A from the card's words alone, and 20 000 random members of the family, and drew the six general modes with a sampler
  of its own, three seeds of 120 000: none below the floor in the conjugate reading, 65 to 68 with h read alike. The
  reader worked for this seat, so it is not a second seat's
- already on main?: topic_sweep.py "two-sector floor|P879-INTERIOR|one-doublet" and "null Higgs" at d0532d002: B1970 and
  B1973 match the first, B1740, B1745, B1966, B1967, B1969, B1971 and B1973 the second; B1973 has the ends of the
  trade-off under the charge rule, and none by its title tests M3's interior floor with h read alike
- what would make it fail: for part A, an error in one line of the proof, or any of the four facts (rho = 0, |V_33| = 1,
  s_L = 0, t = 0) false at the example. For part B, one draw below the floor in the conjugate reading. The control
  reads the example's up sector with conj(h), and then |V_33| is not 1 and the example is no violation; and it asks for
  200 F in place of F, and then draws of the conjugate reading fall below, some of them with t <= S. Each half fails by
  itself, and the control exits 1 only if both do.
  - COUNTED, in this run: with t <= S 122 of the general and 20 377 of the aimed draws in the conjugate reading, none
    below the floor there or elsewhere; with h read alike 25 996 and 845 615, and 81 and 3 519 below the floor, all with
    t <= S. In the decisive lines these stand as bounds, since they can move by a few with the machine.
  - NOT CLAIMED: that M3 holds in the conjugate reading. It was hunted there by descent as well, and not refuted. On
    rho/F with F above 0.005 and above 0.03, 60 starts each, the least ratio is 1.00002, at a real h, where the two
    readings are one (search_ratio.py, this seat). With t <= S the cold reader's hunt came no lower than 4.35.
  - CHANGED from Q0016: what fails rested on draws and now rests on an example and a proof; the modes were named and are
    defined; the part of the floor in which the alignment counts is drawn for by itself, since the old draws hardly met
    it; the title and the effect say which reading the floor is stated in. Runs that failed by this seat's own bars are
    kept beside the script (first_run_out.txt, second_run_out.txt; EXPECT.md says why).
