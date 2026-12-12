"""Exact digitized-line slope interval in O(n log n) integer operations for digital lines."""
from fractions import Fraction as F
from random import Random

def upper(v):
    n=len(v)
    if n<2: raise ValueError('at least two pixels')
    def violation(num,den):
        best=den*v[0]
        i=0
        for j in range(1,n):
            cur=den*v[j]-num*j
            if best-cur>den: return F(v[j]-v[i]+1,j-i)
            if cur>best: best,i=cur,j
        return None
    # For digitized lines the adjacent increments are one or two consecutive integers.
    a=min(y-x for x,y in zip(v,v[1:]))
    lo,hi,den=a,a+2,1
    while (hi-lo)*n*n>=den:
        den*=2
        mid=lo+hi
        if violation(mid,den) is None: lo,hi=mid,2*hi
        else: lo,hi=2*lo,mid
    return violation(hi,den)
def interval(v): return -upper([-x for x in v]),upper(v)

def brute(v):
    pairs=[(v[j]-v[i],j-i) for j in range(1,len(v)) for i in range(j)]
    return max(F(m-1,d) for m,d in pairs),min(F(m+1,d) for m,d in pairs)

if __name__=='__main__':
    rng=Random(55535)
    for _ in range(700):
        a=F(rng.randrange(-3000,3000),rng.randrange(1,300))
        b=F(rng.randrange(-100,100),rng.randrange(1,40))
        v=[(a*i+b+F(1,2))//1 for i in range(1,rng.randrange(3,70))]
        assert interval(v)==brute(v)
    print('700 comparisons with all-pairs enumeration passed')
    for q,p,k in [(7,3,100),(43,-93,75),(123,44,120)]:
        n=q*k
        a=F(p,q)+F(1,2*n*q)
        for b in (F(0),F(1,2),F(-17,19)):
            v=[(a*i+b+F(1,2))//1 for i in range(1,n+1)]
            l,u=interval(v)
            assert l<a<u and l<=F(p,q)<=u and n*q*(u-l)>=1
        print(n,k,float(n*n*(u-l)))
