"""Compare four scalar readings with circular substrings, using letter shifts."""
from itertools import product
from sys import argv
from check import I, fixed, matrix

mode = argv[1:]
if mode not in ([], ['--no-parity'], ['--directed'], ['--no-guards']):
    raise SystemExit('unknown control')


def equal(x, y, where):
    if x != y:
        raise SystemExit(f'FAIL {where} actual {x} expected {y}')


def count(c, u):
    return sum(all(c[(i+j) % len(c)] == a for j,a in enumerate(u))
               for i in range(len(c)))


def kind(v):
    M = matrix(v)
    return fixed(M, 2), fixed(M, 3)


def quartet(u, h, pad=()):
    for i,j in ((1,1), (1,h), (h,1), (h,h)):
        if mode == ['--no-guards']:
            yield (i,)+u+(j,)
        else:
            yield pad+(h+1,i)+u+(j,h+2)


def test(c, u, h=4, pad=(), target=None):
    probes = list(quartet(u, h, pad))
    if target is not None:
        for p in probes:
            equal((len(p)%2, p.count(h+2), kind(p)), (1,1,target), ('class', p))
    a,b,f,g = [I(c,p) for p in probes]
    diff = (a-b-f+g)*(1 if mode == ['--no-parity'] else (-1)**len(u))
    equal(diff, count(c,u)+(0 if mode == ['--directed'] else count(c,u[::-1])),
          ('counts',c,u,h,pad))
    return (a,b,f,g),diff


def words(k,n):
    return [w for m in range(1,n+1) for w in product(range(1,k+1),repeat=m)]


def run():
    A,B = (1,1,1,2,2,2), (1,1,2,1,2,2)
    sources = words(3,3)+[A,B,(1,2)*2,(1,2,3)*2,(1,2,3,1,2)]
    blocks = words(2,4)+[(1,2,3),(3,2,1),(3,1,2,3),(1,2,3,1,2,3,1)]
    for c,u in product(sources,blocks):
        test(c,u)
    print('base quartets',len(sources)*len(blocks))
    for a in range(1,9):
        equal(I(A,(a,)),I(B,(a,)),('single',a))
    for c, expected in [(A,4),(B,2)]:
        row, value = test(c,(1,1),3)
        equal(value,expected,'pair')
        print(c, 'costs', *row, 'signed contrast',value)
    classes = set(product((0,1,3),(0,2)))
    checks = 0
    for u in [(1,2,3),(1,1),(1,2,3,1,2,3,1)]:
        extra = (1,) if len(u)%2 == 0 else ()
        pads = {}
        for prefix in product(range(1,7),repeat=4):
            p = prefix+extra
            pads.setdefault(kind(next(quartet(u,7,p))),p)
        equal(set(pads),classes,'coverage')
        for target,pad in pads.items():
            for c in [A,B,(1,2,3),(2,1,3),(1,2,3)*2]:
                test(c,u,7,pad,target)
                checks += 1
    print('one-class quartets',checks)
    for x,expected in [(101,[4,2]),(102,[4,4])]:
        diffs = [I((3,x),(2,b))-I((2,x),(2,b)) for b in [100,101]]
        equal(diffs,expected,'long pair')
        print('long pair',x,*diffs)


if __name__ == '__main__':
    run()
