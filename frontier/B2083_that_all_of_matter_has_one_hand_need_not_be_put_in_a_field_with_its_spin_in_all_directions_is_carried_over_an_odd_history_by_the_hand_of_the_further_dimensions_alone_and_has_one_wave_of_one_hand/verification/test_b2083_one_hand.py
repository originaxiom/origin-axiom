"""B2083: the exact program and its control; the carrier once more by the page's proof; Theorem 2 on every short odd history through the first cohomology of the records; the page, the plate and the seal."""
import hashlib, itertools, pathlib, re, subprocess, sys
import pytest
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import one_hand as oh
PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8')
def run(*a): return subprocess.run([sys.executable, '-B', str(HERE/'one_hand.py'), *a], capture_output=True, text=True, timeout=600)
def test_the_program_and_its_control():
    r = run(); assert r.returncode == 0 and r.stdout == (HERE/'one_hand_out.txt').read_text(encoding='utf-8')
    c = run('--control'); assert c.returncode == 1 and 'on three ticks (1, 1), of the one hand and of the other | False' in c.stdout         # carried by what knows no hand both hands stand
def test_the_product_of_all_is_a_number():
    """the proof of Theorem 1: with D even the D + 3 gammas multiply to a number, so nothing takes that product to minus itself; the three alone multiply to the further hand, up to a number"""
    for D in (2, 4, 6, 8):
        gam, hand = oh.whole(D); n = gam[0].n; p = oh.one(n)
        for g in gam: p = p*g
        assert oh.multiple(p, oh.one(n)); three = gam[D]*gam[D + 1]*gam[D + 2]; assert oh.multiple(three, hand)
        assert all(three*g == (g*three).by(oh.NEG) for g in gam[:D]) and all(three*g == g*three for g in gam[D:])
    q = oh.further(4)[0]; r = q[0]*q[1]*q[2]*q[3]; assert not oh.multiple(r, oh.one(4))                                                    # a control: in an even number of dimensions it is none, and there the hand is free
def test_on_every_short_odd_history_the_constant_is_alone():
    """Theorem 2 leans on this: H the count matrix of a run, det(H - 1) = -t and det(H + 1) = t for an odd one, and t is not 0, so nothing but the constant stands"""
    L, F = ((1, 1), (0, 1)), ((1, 1), (1, 0)); mul = lambda a, b: tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2)); n = 0
    for k in range(1, 11):
        for w in itertools.product((L, F), repeat=k):
            if sum(x is F for x in w) % 2 == 0: continue
            H = ((1, 0), (0, 1))
            for x in w: H = mul(H, x)
            t = H[0][0] + H[1][1]; d = lambda s: (H[0][0] + s)*(H[1][1] + s) - H[0][1]*H[1][0]; assert t > 0 and d(-1) == -t and d(1) == t; n += 1
    assert n == 1023
def test_a_mass_turns_its_sign():
    for D in (2, 4, 6):
        gam, hand = oh.whole(D); bar = gam[0]; assert hand.dag()*bar*hand == bar.by(oh.NEG)
def test_the_neutral_one_can_pair_with_itself_in_four():
    """agy-exp's: an invariant pairing of one hand with itself that is odd under exchange is there for D = 4 and not for 2, 6 and 8, where 8 has an even one; for a state with a charge no pairing with itself is neutral"""
    assert [oh.with_itself(D) for D in (2, 4, 6)] == [(0, 0), (1, 0), (0, 0)] and '**So in four dimensions, and in no other number up to eight, the neutral state can have a mass of its own,**' in PAGE
    charges = [tuple(5*(i in c) - len(c) for i in range(5)) for k in (0, 2, 4) for c in itertools.combinations(range(5), k)]; assert [c for c in charges if tuple(-v for v in c) == c] == [(0,)*5] and len(charges) == 16
def test_two_unlike_spinors_can_be_exchanged():
    """sm3, M45: Theorem 1 is about one spinor. The gammas beside their negatives are the two unlike ones; their product takes two numbers, the motion exchanges them, the law keeps its sign, and a mass is allowed"""
    gam, hand = oh.whole(4); twin = [g.x(oh.s3) for g in gam]; ex = hand.x(oh.s1); p = oh.one(16)
    for g in twin: p = p*g
    assert not oh.multiple(p, oh.one(16)) and oh.multiple(p, oh.one(8).x(oh.s3)) and all(ex*g == g*ex for g in twin[:4]) and all(ex*g == (g*ex).by(oh.NEG) for g in twin[4:]) and ex.dag()*twin[0]*ex == twin[0]
    assert 'two unlike spinors side by side it can be carried by exchanging the two' in PAGE
def test_the_page_and_the_count():
    """three lines by two; the course of the count on the plate ends with the page's number; and the same rule on both sides leaves the difference at five"""
    assert '**Three lines by two: one is saved, and nothing comes in for it.**' in PAGE and '> **fourteen choices and one whole number.**' in PAGE and '**Does the history then pay for a line of the plain list? No**' in PAGE
    import plate_course as pc
    assert pc.COURSE[-1][:2] == (14, 1) and pc.PLAIN[:2] == (9, 1) and [c for c, _, _ in pc.COURSE] == [17, 16, 14, 15, 15, 16, 16, 15, 14]
    rows = [tuple(map(int, m)) for m in re.findall(r'^\| [^|]+ \| (\d+) \| (\d+) \| (\d+) \|$', PAGE, re.M)]; assert rows == [(14, 9, 5), (15, 10, 5)] and all(a - b == c for a, b, c in rows)
    own = re.search(r'\*\*Five lines are the history\'s own now,\*\* (.*?)\. By', PAGE, re.S).group(1); assert len(re.split(r', (?:and )?that |, (?=how )', own)) == 5 and 14 == 9 + 5
def test_the_seal():
    b = (HERE/'sealed'/'THE_HAND_NEED_NOT_BE_PUT_IN.md').read_bytes(); h = hashlib.sha256(b).hexdigest(); assert h == '1da287bb64936964c5375161ea3091613253ea1bf7c5b6ced91f59469f2ab2b6' and h in PAGE and b'E05 goes out and nothing comes in' in b
