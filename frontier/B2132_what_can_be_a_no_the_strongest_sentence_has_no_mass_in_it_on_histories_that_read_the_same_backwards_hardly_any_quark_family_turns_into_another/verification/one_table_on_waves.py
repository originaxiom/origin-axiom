"""B2132, row 2623, main on 2026-12-30: agy-002's waves (M199, M200) made again from its own programs, one history at a time, each time from another cut-out of the same space.  What belongs to the history cannot hang on where it is cut open.
Needs snappy, and the seat's folder relays/m199_m200_heavy_alone_waves @ c440fde6a, laid out below a directory from which this is started:
python3 one_table_on_waves.py WORD TRIES DIRECTIONS      (one_table_on_waves_out.txt: seven histories, 2 tries, 500 directions)
M0: two bendings and the step at one place.  M1: a difference of the step.  M2: the step twice.  "floor": |M0 p| over |M0 p across|, p the row of the heaviest; T over L is never less."""
import sys, json, math, random, numpy as np, warnings; warnings.filterwarnings("ignore")
sys.path.insert(0, "."); import snappy
import relays.m199_m200_heavy_alone_waves.m199_export_dirichlet as X, relays.m199_m200_heavy_alone_waves.m199_solve_3d_waves_dirichlet as W
word, tries, dirs = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
def record(r, k):
    for n in range(60):
        M = snappy.Manifold('b++' + X.twice_word(r)); M.dehn_fill((0, 1))
        for _ in range(1 + 3 * k + n): M.randomize()
        try: D = M.dirichlet_domain(maximize_injectivity_radius=False, include_words=True)
        except Exception: continue
        pms, pws = [X.sm4(p) for p in D.pairing_matrices()], list(D.pairing_words()); G = M.fundamental_group(simplify_presentation=False); ng = G.num_generators(); rels = list(G.relators())
        L, err = X.find_frame_alignment(pms, pws, [X.sm4(G.O31(chr(97 + i))) for i in range(ng)])
        if L is None or err > 1e-5 or float(D.out_radius()) > 2.3: continue
        Hu = X.compute_h1_ng(rels, L, [1.] * ng, "R31")
        if Hu.shape[1] != 2: continue
        bend = lambda H, Ms: [[X.eval_fox_ng(pw, Ms, [H[4 * i:4 * i + 4, k] for i in range(ng)])[0].tolist() for pw in pws] for k in range(2)]; z = []
        for chi in X.find_z2_chars_ng(ng, rels):
            Hs, Ht = X.compute_h1_ng(rels, L, chi, "R1"), X.compute_h1_ng(rels, L, chi, "R31")
            if Hs.shape[1] == 1 and Ht.shape[1] == 2: z.append(dict(chi_faces=[math.prod(chi[ord(c.lower()) - 97] for c in pw) for pw in pws], u_step_faces=[float(X.eval_fox_ng(pw, [np.array([[c]]) for c in chi], [Hs[i:i + 1, 0] for i in range(ng)])[0][0]) for pw in pws], u_bend_t_faces=bend(Ht, [chi[i] * L[i] for i in range(ng)])))
        return dict(kind="-", word=r, vol=float(D.volume()), pms=[p.tolist() for p in pms], u_bend_u_faces=bend(Hu, L), z_records=z), float(D.out_radius()), len(pms)
    return None
old = W.sample_dirichlet_faces; W.sample_dirichlet_faces = lambda pms, n_dirs, n_rad: old(pms, n_dirs=dirs, n_rad=5)
bs, bb = W.HyperbolicBasis(lam=0., ells=list(range(9)), K=65), W.HyperbolicBasis(lam=3., ells=list(range(9)), K=65)
for k in range(tries):
    got = record(word, k)
    if got is None: print(word, "no cut-out"); continue
    rec, out, faces = got
    for zi in range(len(rec["z_records"])):
        r = W.analyze_record(rec, zi, bs, bb); ah = r["a_geom"] / np.linalg.norm(r["a_geom"]); ap = np.array([-ah[1], ah[0]]); s = "%-9s sign %d | faces %d, out to %.2f, faults %.0e %.0e %.0e | row %.4f" % (word, zi, faces, out, r["err_s"], r["err_u"], r["err_t"], r["a_norm"])
        for n in ("M0", "M1", "M2"): M = r[n]; s += " | %s: size %.4f, |M p|/|M p across| %.3f, shares %.3f" % (n, np.linalg.norm(M), np.linalg.norm(M @ ah) / np.linalg.norm(M @ ap), np.linalg.svd(M, compute_uv=False)[1] / np.linalg.svd(M, compute_uv=False)[0])
        M = r["M0"]; s += " | square? %.3f" % (abs((M @ ah) @ (M @ ap)) / np.linalg.norm(M @ ah) / np.linalg.norm(M @ ap)); print(s, flush=True)
