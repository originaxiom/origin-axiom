# fluxmat with adjustable quadrature; bundles from B2041's level-4 irreps and B2038's 2T families.
import os, sys, math, json, time, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fluxlib as FX
FL, D = FX.FL, FX.D
def run(Rr, cut, nw, label, ngl=24, nx=16, ny=56, ngt=24):
    GLc, WLc = np.polynomial.legendre.leggauss(ngl); GLt, WLt = np.polynomial.legendre.leggauss(ngt)
    t0 = time.time(); s, ks, V, coefs, Y = FX.solve(Rr, cut, nw=nw); ws = [FX.Wave(ks, V, c, Y) for c in coefs]; nwv = len(ws)
    def corner_mat(z0, z1, side):
        e = z1-z0; n = 1j*e; n = n if ((side-z0)*np.conj(n)).real > 0 else -n; M = np.zeros((nwv, nwv), complex)
        for lo in (0., .5):
            sp = lo+(GLc+1)/4
            zs = np.repeat(z0 + sp*e, len(GLc)); ts = np.concatenate([math.sqrt(1-min(si, 1-si)**2)+(GLc+1)*7 for si in sp])
            wts = np.repeat(WLc/4, len(GLc))*np.tile(WLc*7, len(sp)); E = [w.at(zs, ts) for w in ws]
            for a in range(nwv):
                for b in range(nwv):
                    jx = np.sum(E[a][0].conj()*E[b][1] + E[a][1].conj()*E[b][0], 1); jy = np.sum(-1j*E[a][0].conj()*E[b][1] + 1j*E[a][1].conj()*E[b][0], 1)
                    M[a, b] += np.sum(wts*(jx*n.real + jy*n.imag))
        return M
    G, F = FL.faces(); Ms = [FL.num(g) for g in G]; Fm = np.zeros((nwv, nwv), complex); box = {1: 0., 2: 0.}
    for k, tri, apex, jump in F:
        f = np.zeros((nwv, nwv), complex)
        for i, p in enumerate(tri):
            for M in Ms:
                if FL.ideal(M, p) is None and FL.ideal(M, apex) is not None: break
            q0, q1 = [FL.ideal(M, r) for j, r in enumerate(tri) if j != i]; f += corner_mat(q0, q1, FL.ideal(M, apex))
        box[k] = box[k] + f; Fm += jump*f/2
    cons = max(np.abs(v).max() for v in box.values())
    near = np.array([a+b*np.exp(1j*math.pi/3) for a in range(-6, 8) for b in range(-2, 7)]); xs, ys = (np.arange(nx)+.5)/nx, (np.arange(ny)+.5)/ny*2*FX.S3; N = np.zeros((nwv, nwv), complex)
    for y in ys:
        z = xs+1j*y; tz = np.sqrt(1-np.min(np.abs(z[:, None]-near[None])**2, 1))
        zz = np.repeat(z, len(GLt)); tt = (tz[:, None] + (GLt[None]+1)*6).ravel(); wt = np.tile(WLt*6, nx)/tt; E = [w.at(zz, tt) for w in ws]
        for a in range(nwv):
            for b in range(nwv): N[a, b] += np.sum(wt*np.sum(E[a][0].conj()*E[b][0] + E[a][1].conj()*E[b][1], 1))
    N *= FL.AREA/(nx*ny); ev, U = np.linalg.eig(np.linalg.solve(N, Fm)); o = np.argsort(ev.real); ev, U = ev[o], U[:, o]
    print('%-30s s = %s | flows %s | conservation %.1e | %.0f s' % (label, ' '.join('%.1e' % v for v in s[:nwv+1]), ' '.join('%+.6f' % x.real for x in ev), cons, time.time()-t0), flush=True)
    return {'label': label, 'singular': [float(v) for v in s], 'flows': [float(x.real) for x in ev], 'flows_imag': [float(x.imag) for x in ev],
            'F': [[[float(v.real), float(v.imag)] for v in r] for r in Fm], 'N': [[[float(v.real), float(v.imag)] for v in r] for r in N], 'conservation': float(cons),
            'eigvecs': [[[float(v.real), float(v.imag)] for v in r] for r in U]}
def bundle(f, i):
    import glob; sys.path.insert(0, glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'B2041_*', 'verification'))[0]); sys.path.insert(0, glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'B2038_*', 'verification'))[0])
    import level4 as L4, table as T
    n, irr = L4.irreps(); Fm, Em = T.FAM[f], irr[i][0]; Rr = {k: np.kron(Fm[k], Em[k]) for k in ('a', 'b')}; d = len(Rr['a'])
    return Rr, {1: 16., 2: 15., 3: 14., 4: 13., 5: 13., 6: 12.}.get(d, 11.)
if __name__ == '__main__':
    which = sys.argv[1]
    out = []
    if which == 'test':
        out.append(run(D.ONE, 16., 2, 'trivial (coarse quadrature)'))
    else:
        for item in which.split(','):
            f, i, nw = item.split(':'); Rr, cut = bundle(f, int(i)); out.append(run(Rr, cut, int(nw), "%s x level-4 no. %s" % (f, i)))
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flows_%s.json' % which).replace(',', '_').replace("'", 'p').replace(':', '-'), 'w'), indent=1)
