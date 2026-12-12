"""Independent small checks of the heavy-word rule against full enumeration."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import prod
def test(p,n):
    words=list(product(range(len(p)),repeat=n))
    m={x:prod(p[i] for i in x) for x in words}
    z={x:prod(v**v for v in Counter(x).values())/m[x] for x in words}
    assert sum(m.values())==1
    byweight=sorted(words,key=m.get,reverse=True)
    hist=Counter()
    for x in words: hist[z[x]]+=m[x]
    q=F(0)
    shortened=0
    for t in sorted(hist,reverse=True):
        q+=hist[t]
        left,ret=F(1),F(1)
        for x in byweight:
            if left<=1/t: break
            left-=m[x]
            if z[x]<t: ret-=m[x]
        assert q==ret
        shortened+=left>0
    assert q==1
    return (len(words),len(hist),shortened)
sets=[[F(1,2),F(1,4),F(1,8),F(1,8)],[F(i,100) for i in (67,21,8,3,1)],[F(1,3)]*3]
r=[test(p,n) for p in sets for n in range(1,5)]
print('words, distinct thresholds, early terminations',tuple(map(sum,zip(*r))))
