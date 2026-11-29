"""Substitution, its word mirror and the exchanged-coordinate tick on H_1."""
import sys
def abelianization(images):
    return tuple(word.count(letter) for letter in 'ab' for word in images)
def mul(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
l=(1,1,0,1);r=(1,0,1,1);c=(0,-1,1,-1);ci=mul(c,c)
word=('ab','a')
mirror=tuple(w[::-1] for w in word)
double=lambda w: mul(abelianization(w),abelianization(w))
alternate=mul(r,l)
if '--fix-name' in sys.argv:
    alternate=mul(l,r)
if double(mirror)==alternate:
    print("FAIL alleged mirror label now agrees");sys.exit(1)
assert double(word)==double(mirror)==mul(l,r)
for tick,expected in ((mul(l,r),c),(mul(r,l),ci)):
    picked=[]
    for k in (c,ci):
        p=mul(tick,k)
        if p[0]+p[3]==-1 and p[2]*k[2]>0:
            picked.append(k)
    assert picked==[expected]
print("DECISIVE: ab to ba keeps the abelianized double tick LR and its choice C")
print("DECISIVE: RL picks inverse C, arising from exchanging the coordinate labels of LR")
