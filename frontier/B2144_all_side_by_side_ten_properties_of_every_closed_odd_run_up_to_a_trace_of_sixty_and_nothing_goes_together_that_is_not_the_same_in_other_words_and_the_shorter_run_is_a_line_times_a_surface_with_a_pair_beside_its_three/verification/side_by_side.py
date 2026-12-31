"""P-1002: every closed odd run up to a trace, each with the same list of properties.  No measured number.   python3 side_by_side.py TRACE PROCESSES > table.json"""
import warnings; warnings.filterwarnings("ignore")
import sys, json, math, time
from neighbours import runs, about
from fractions import Fraction as F
def word(ms):
    """the run done twice in L and R; ms are the adds before each exchange"""
    w, flip = '', False
    for m in ms * 2: w += ('R' if flip else 'L') * m; flip = not flip
    return w
def rule(ms): return len(ms) >= 5 or (len(ms) == 3 and min(ms) > 1)                       # B2080
def contact(c, d):
    """how often two runs meet, both readings of the second, lifted when odd (the physical seat's REGISTER, section 1; written again here)"""
    def ph(x): u = tuple(j % 2 for j, m in enumerate(x * (1 + len(x) % 2)) for _ in range(m)); return [u] if len(x) % 2 else [u, tuple(1 - t for t in u)]
    s = 0
    for u in ph(c):
        for v in ph(d) + ph(d[::-1]):
            p, q = len(u), len(v); g = math.gcd(p, q)
            for j in range(g): nz = [z for z in (u[i % p] - v[(i + j) % q] for i in range(p * q // g)) if z]; s += sum(z != nz[t - 1] for t, z in enumerate(nz))
    return s / 4
FEW = [k for k in runs(8)]                                                                 # the fixed company: every run, odd or even, with a trace up to 8
def shape(ms):
    import snappy; T0 = time.time()
    out = {}; M = snappy.Manifold('b++' + word(ms))
    try: out['open'] = float(M.volume()) / 2; C = M.cusp_neighborhood(); C.set_displacement(C.stopping_displacement(0), 0); out['way'] = abs(complex(C.translations(0)[1]) if False else complex(M.cusp_info()[0]['holonomies'][1]) if 'holonomies' in M.cusp_info()[0] else 0)
    except Exception as e: out['err'] = str(e)[:60]
    try:
        t = [complex(x) for x in C.translations(0)]; out['way'] = abs(t[1]); out['end'] = abs((t[0].conjugate() * t[1]).imag)      # the closing slope (0, 1) and the size of the end, on the largest end
    except Exception as e: out['err2'] = str(e)[:60]
    N = snappy.Manifold('b++' + word(ms)); N.dehn_fill((0, 1)); v = 0.0; turned = None
    for _ in range(40 if rule(ms) or sum(ms) <= 15 else 6):
        s = N.solution_type()
        if s == 'all tetrahedra positively oriented': v = float(N.volume()); break
        if s == 'contains negatively oriented tetrahedra' and N.volume() > .9 and turned is None: turned = N.copy()
        N.randomize()
    if not v and turned is not None:
        for _ in range(8):
            try: v = float(snappy.ManifoldHP(turned).dirichlet_domain().volume()); N = turned; break
            except Exception: turned.randomize()
    out['closed'] = v / 2
    out['seconds'] = round(time.time() - T0, 1)
    return out
def one(a):
    ms, A = a; d = about(ms, A); n = sum(ms); pal = any(ms[i:] + ms[:i] == (ms[i:] + ms[:i])[::-1] for i in range(len(ms))) 
    ell = 2 * math.asinh(d['trace'] / 2) if d['odd'] else 2 * math.acosh(d['trace'] / 2)
    d.update(run=list(ms), adds=n, exchanges=len(ms), back=pal, rule=rule(ms), plain_field=len(set(ms)) == 1 and ms[0] in (1, 2), ring_length=ell, itself=contact(ms, ms), company=sum(contact(ms, k) for k in FEW)); d.update(shape(ms) if ms != (1,) else {'open': 1.0149416064096537, 'closed': 0.0}); return d
if __name__ == "__main__":
    from multiprocessing import Pool
    T, P = int(sys.argv[1]), int(sys.argv[2]); R = sorted((k, A) for k, A in runs(T).items() if len(k) % 2 == 1); t0 = time.time()
    with Pool(P) as p: out = p.map(one, R, chunksize=2)
    json.dump(out, open('table_%d.json' % T, 'w')); print('slowest', sorted(((d.get('seconds', 0), d['run']) for d in out), reverse=True)[:4]); print(len(out), 'runs', '%.0f s' % (time.time() - t0), '| against the rule of B2080:', [d['run'] for d in out if d.get('closed') is not None and (d['closed'] > 0) != d['rule']])
